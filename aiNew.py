import psycopg2
import json
import logging
import asyncio
import aiohttp
import os
from openai import OpenAI
from datetime import datetime
from tqdm import tqdm
from typing import List, Tuple

# 配置日志格式，添加时间戳和日志级别
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# 数据库连接信息
db_config = {
    "host": "localhost",
    "port": "5432",
    "dbname": "beidou",
    "user": "postgres",
    "password": "123456"
}

# 声明全局变量
global markdown_doc
markdown_doc = "# 数据库字段文档\n\n"

# 字段注释缓存
field_comment_cache = {}

# 批处理大小
BATCH_SIZE = 15

# 字段注释缓存
field_comment_cache = {}

# 连接数据库
try:
    conn = psycopg2.connect(
        host=db_config["host"],
        port=db_config["port"],
        dbname=db_config["dbname"],
        user=db_config["user"],
        password=db_config["password"]
    )
    cursor = conn.cursor()
    logging.info("数据库连接成功")
except Exception as e:
    logging.error(f"数据库连接失败: {e}")
    exit(1)

# 查询 public 模式下所有表及其注释
try:
    cursor.execute("""
        SELECT t.tablename AS tablename,
               COALESCE(d.description, '需要补充表注释') AS table_comment,
               (SELECT COUNT(*) FROM pg_attribute a 
                LEFT JOIN pg_description d ON d.objoid = c.oid AND d.objsubid = a.attnum
                WHERE a.attrelid = c.oid AND a.attnum > 0 
                AND NOT a.attisdropped AND COALESCE(d.description, '') = '') as empty_comment_count
        FROM pg_catalog.pg_tables t
        LEFT JOIN pg_class c ON c.relname = t.tablename
        LEFT JOIN pg_description d ON d.objoid = c.oid AND d.objsubid = 0
        WHERE t.schemaname NOT IN ('pg_catalog', 'information_schema')
        AND t.tablename NOT IN ('spatial_ref_sys', 'geography_columns', 'geometry_columns')
        HAVING empty_comment_count > 0
        ORDER BY empty_comment_count DESC
    """)
    tables = cursor.fetchall()
    logging.info(f"共发现 {len(tables)} 个需要处理的数据表")
except Exception as e:
    logging.error(f"查询表信息失败: {e}")
    exit(1)

# 初始化 OpenAI 客户端
client = OpenAI(
    base_url='https://api-inference.modelscope.cn/v1/',
    api_key='6978932f-dcc4-4ccb-ab72-0ba3288d305d',
)

# 缓存已生成的字段注释
cache_comments = {}

# 请求队列信号量，限制并发请求数
request_semaphore = asyncio.Semaphore(3)

async def fetch_comment_batch(columns: List[Tuple[str, str, str, str]], pbar) -> List[str]:
    """批量请求 AI 生成字段注释"""
    try:
        # 构建批量提示
        prompt = "请为以下数据库字段生成专业、准确的注释说明，要求：\n1. 注释必须简洁明了，每个字段注释不超过30个字符\n2. 注释应直接描述字段用途，不要重复字段名\n3. 对于id、time、status等通用字段，使用以下标准化描述：\n   - id类字段：'唯一标识'\n   - time类字段：'创建时间'/'更新时间'/'操作时间'\n   - status类字段：'状态：0-无效，1-有效'\n   - is_xxx类字段：'是否xxx：0-否，1-是'\n   - type类字段：'类型：1-A，2-B'\n4. 注释要反映字段实际业务含义\n5. 对于NOT NULL字段，在注释前加*表示必填\n\n字段列表（格式：字段名 [数据类型] [约束]）：\n"
        
        # 过滤需要处理的字段
        fields_to_process = []
        for col in columns:
            col_name, dtype, const, _ = col
            if col_name not in field_comment_cache:
                prompt += f"- {col_name} [{dtype}] [{const}]\n"
                fields_to_process.append(col)

        # 如果所有字段都在缓存中，直接返回缓存的注释
        if not fields_to_process:
            logging.info("所有字段都在缓存中，跳过AI生成")
            return [field_comment_cache.get(col[0], "无") for col in columns]

        logging.info(f"\n开始处理批次，包含 {len(fields_to_process)} 个字段：")
        for field in fields_to_process:
            logging.info(f"  - {field[0]} [{field[1]}]")

        response = client.chat.completions.create(
            model='deepseek-ai/DeepSeek-R1',
            messages=[{'role': 'user', 'content': prompt}],
            stream=True
        )

        current_comment = ""
        done_reasoning = False

        for chunk in response:
            if hasattr(chunk.choices[0].delta, 'content'):
                content = chunk.choices[0].delta.content
                if content:
                    if not done_reasoning:
                        pbar.set_description(f"生成中: {len(fields_to_process)}个字段")
                        done_reasoning = True
                    current_comment += content

        if current_comment:
            comments = [c.strip() for c in current_comment.split('\n') if c.strip()]
            result = []
            processed_count = 0
            
            logging.info("\nAI生成注释结果：")
            for col_name, dtype, _, _ in columns:
                if col_name in field_comment_cache:
                    comment = field_comment_cache[col_name]
                    result.append(comment)
                    logging.info(f"  - {col_name} [{dtype}] (缓存):\n    {comment}")
                else:
                    if processed_count < len(comments):
                        comment = comments[processed_count]
                        field_comment_cache[col_name] = comment
                        result.append(comment)
                        logging.info(f"  - {col_name} [{dtype}] (新生成):\n    {comment}")
                        processed_count += 1
                    else:
                        result.append("无")
                        logging.info(f"  - {col_name} [{dtype}]: 生成失败，使用默认值'无'")
            return result

        logging.warning("AI未返回有效注释内容")
        return ["无"] * len(columns)

    except Exception as e:
        logging.error(f"批量生成注释失败: {str(e)}")
        return ["AI 生成失败"] * len(columns)

async def process_tables():
    """处理所有表"""
    global markdown_doc
    total_tables = len(tables)
    
    # 创建总进度条
    with tqdm(total=total_tables, desc="处理表", unit="表") as pbar:
        for table_name, table_comment in tables:
            pbar.set_description(f"处理表: {table_name}")
            
            # 获取表字段信息
            try:
                cursor.execute(f"""
                    SELECT a.attname AS column_name, 
                           pg_catalog.format_type(a.atttypid, a.atttypmod) AS data_type,
                           (CASE 
                               WHEN a.attnotnull THEN 'NOT NULL' 
                               ELSE '' 
                           END) AS constraints,
                           COALESCE(d.description, '') AS column_comment
                    FROM pg_attribute a
                    LEFT JOIN pg_description d ON d.objoid = a.attrelid AND d.objsubid = a.attnum
                    WHERE a.attrelid = '{table_name}'::regclass
                      AND a.attnum > 0
                      AND NOT a.attisdropped
                    ORDER BY a.attnum;
                """)
                columns = cursor.fetchall()
                
                # 生成表注释
                if table_comment == '需要补充表注释':
                    table_prompt = f"请为数据库表 {table_name} 生成专业的表注释，要求：\n1. 注释长度控制在50字以内\n2. 第一句话说明表的主要用途\n3. 第二句话说明表在系统中的作用\n4. 使用简洁专业的语言，避免重复表名\n\n表名：{table_name}\n主要字段：\n"
                    
                    # 添加字段信息到提示中
                    for name, dtype, const, _ in columns:
                        table_prompt += f"- {name} [{dtype}] [{const}]\n"
                    
                    response = client.chat.completions.create(
                        model='deepseek-ai/DeepSeek-R1',
                        messages=[{'role': 'user', 'content': table_prompt}],
                        stream=True
                    )
                    
                    for chunk in response:
                        if hasattr(chunk.choices[0].delta, 'content'):
                            if hasattr(chunk.choices[0].delta, 'content'):
                                content = chunk.choices[0].delta.content
                                if content:
                                    table_comment += content
                        
                        table_comment = table_comment.strip()
                        if not table_comment:
                            table_comment = '需要补充表注释'
            except Exception as e:
                logging.error(f"生成表注释失败: {e}")
                table_comment = '需要补充表注释'
                
                logging.info(f"表 {table_name} 生成注释：{table_comment}")
            
            markdown_doc += f"## {table_name} - {table_comment}\n\n"
            markdown_doc += "| 字段名 | 数据类型 | 约束 | 注释 |\n"
            markdown_doc += "|--------|----------|------|------|\n"

            try:
                cursor.execute(f"""
                    SELECT a.attname AS column_name, 
                           pg_catalog.format_type(a.atttypid, a.atttypmod) AS data_type,
                           (CASE 
                               WHEN a.attnotnull THEN 'NOT NULL' 
                               ELSE '' 
                           END) AS constraints,
                           COALESCE(d.description, '') AS column_comment
                    FROM pg_attribute a
                    LEFT JOIN pg_description d ON d.objoid = a.attrelid AND d.objsubid = a.attnum
                    WHERE a.attrelid = '{table_name}'::regclass
                      AND a.attnum > 0
                      AND NOT a.attisdropped
                      AND COALESCE(d.description, '') = ''
                    ORDER BY a.attnum;
                """)
                columns_without_comment = cursor.fetchall()
                
                # 获取所有字段信息用于生成文档
                cursor.execute(f"""
                    SELECT a.attname AS column_name, 
                           pg_catalog.format_type(a.atttypid, a.atttypmod) AS data_type,
                           (CASE 
                               WHEN a.attnotnull THEN 'NOT NULL' 
                               ELSE '' 
                           END) AS constraints,
                           COALESCE(d.description, '') AS column_comment
                    FROM pg_attribute a
                    LEFT JOIN pg_description d ON d.objoid = a.attrelid AND d.objsubid = a.attnum
                    WHERE a.attrelid = '{table_name}'::regclass
                      AND a.attnum > 0
                      AND NOT a.attisdropped
                    ORDER BY a.attnum;
                """)
                all_columns = cursor.fetchall()
                
                if columns_without_comment:
                    # 创建字段处理进度条
                    with tqdm(total=len(columns_without_comment), desc=f"处理字段", unit="字段", leave=False) as field_pbar:
                        # 批量处理字段
                        for i in range(0, len(columns_without_comment), BATCH_SIZE):
                            batch = columns_without_comment[i:i + BATCH_SIZE]
                            comments = await fetch_comment_batch(batch, field_pbar)
                            
                            # 更新字段注释
                            for j, (name, _, _, _) in enumerate(batch):
                                field_comment_cache[name] = comments[j]
                            
                            field_pbar.update(len(batch))
                
                # 生成文档
                for name, dtype, const, comm in all_columns:
                    # 优先使用缓存中的注释
                    if not comm.strip() and name in field_comment_cache:
                        comm = field_comment_cache[name]
                    markdown_doc += f"| {name} | {dtype} | {const} | {comm} |\n"

            except Exception as e:
                logging.error(f"查询表 '{table_name}' 字段信息失败: {e}")
                continue

            markdown_doc += "\n"
            pbar.update(1)

# 运行异步任务
start_time = datetime.now()
logging.info("开始处理数据库表...")
asyncio.run(process_tables())
end_time = datetime.now()
duration = end_time - start_time
logging.info(f"所有表处理完成，耗时: {duration}")

# 关闭数据库连接
cursor.close()
conn.close()
logging.info("数据库连接已关闭")

# 输出 Markdown 文件到项目根目录
output_file = os.path.join(os.getcwd(), "database_schema.md")
with open(output_file, "w", encoding="utf-8") as f:
    f.write(markdown_doc)

logging.info(f"文档已生成: {output_file}")