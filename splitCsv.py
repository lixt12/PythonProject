import csv
import os

def split_csv(input_file, chunk_size=200000):
    """
    将 CSV 文件按指定行数拆分为多个文件，去除第一列。
    :param input_file: 原始 CSV 文件路径
    :param chunk_size: 每个拆分文件的行数（包括表头）
    """
    with open(input_file, 'r', encoding='utf-8') as infile:
        reader = csv.reader(infile)
        header = next(reader)  # 读取表头
        header = header[1:]  # 去掉第一列标题
        file_count = 1
        output_dir = os.path.dirname(input_file)
        base_name = os.path.splitext(os.path.basename(input_file))[0]

        while True:
            output_file = os.path.join(output_dir, f"{base_name}_part{file_count}.csv")
            with open(output_file, 'w', newline='', encoding='utf-8') as outfile:
                writer = csv.writer(outfile)
                writer.writerow(header)  # 写入去掉第一列后的表头
                row_count = 0

                for row in reader:
                    writer.writerow(row[1:])  # 去掉每一行的第一列
                    row_count += 1
                    if row_count >= chunk_size - 1:  # 减去表头占的一行
                        break

            print(f"Created: {output_file} with {row_count + 1} rows")
            file_count += 1

            # 如果没有更多数据，则结束循环
            if row_count < chunk_size - 1:
                break


def split_csv_20M(input_file, max_size_mb=5):
    """
    将 CSV 文件按大小拆分为多个文件，确保每个文件大小不超过指定的大小。
    :param input_file: 原始 CSV 文件路径
    :param max_size_mb: 每个拆分文件的最大大小（MB）
    """
    max_size_bytes = max_size_mb * 1024 * 1024  # 将 MB 转换为字节

    with open(input_file, 'r', encoding='utf-8') as infile:
        reader = csv.reader(infile)
        header = next(reader)  # 读取表头
        header = header[1:]  # 去掉第一列标题
        file_count = 1
        output_dir = os.path.dirname(input_file)
        base_name = os.path.splitext(os.path.basename(input_file))[0]

        # 创建第一个文件
        output_file = os.path.join(output_dir, f"{base_name}_part{file_count}.csv")
        outfile = open(output_file, 'w', newline='', encoding='utf-8')
        writer = csv.writer(outfile)
        writer.writerow(header)  # 写入去掉第一列后的表头

        row_count = 0
        total_size = outfile.tell()  # 获取文件当前大小

        for row in reader:
            writer.writerow(row[1:])  # 写入去掉第一列的行
            row_count += 1
            total_size = outfile.tell()  # 更新文件大小

            # 检查文件大小是否超过限制
            if total_size >= max_size_bytes:
                print(f"Created: {output_file} with {row_count} rows, size {total_size / 1024 / 1024:.2f} MB")
                file_count += 1
                outfile.close()  # 关闭当前文件

                # 创建新文件并继续写入
                output_file = os.path.join(output_dir, f"{base_name}_part{file_count}.csv")
                outfile = open(output_file, 'w', newline='', encoding='utf-8')
                writer = csv.writer(outfile)
                writer.writerow(header)  # 写入表头
                total_size = outfile.tell()  # 获取新文件的初始大小
                row_count = 0  # 从新文件的第一行开始计数

        # 最后一个文件的输出
        print(f"Created: {output_file} with {row_count} rows, size {total_size / 1024 / 1024:.2f} MB")
        outfile.close()  # 关闭最后一个文件


if __name__ == "__main__":
    input_csv_file = r"C:\Users\lixt\Desktop\10-6.csv"  # 替换为你的 CSV 文件路径
    # 使用按大小切分的方法
    split_csv_20M(input_csv_file)
    # 使用按行数切分的方法
    # split_csv(input_csv_file)