# 数据库文档

*生成时间*: 2025-03-24 11:12

## 统计概览
- 总表数: `649`
- 已注释表: `328` (50.5%)
- 总字段数: `9526`
- 已注释字段: `5788` (60.8%)

## 表结构详情
### `act_evt_log`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `log_nr_` | `integer` |   |
| `type_` | `character varying(64)` |   |
| `proc_def_id_` | `character varying(64)` |   |
| `proc_inst_id_` | `character varying(64)` |   |
| `execution_id_` | `character varying(64)` |   |
| `task_id_` | `character varying(64)` |   |
| `time_stamp_` | `timestamp(6) without time zone` |   |
| `user_id_` | `character varying(255)` |   |
| `data_` | `bytea` |   |
| `lock_owner_` | `character varying(255)` |   |
| `lock_time_` | `timestamp(6) without time zone` |   |
| `is_processed_` | `smallint` |   |

### `act_ge_bytearray`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `rev_` | `integer` |   |
| `name_` | `character varying(255)` |   |
| `deployment_id_` | `character varying(64)` |   |
| `bytes_` | `bytea` |   |
| `generated_` | `boolean` |   |

### `act_ge_property`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `name_` | `character varying(64)` |   |
| `value_` | `character varying(300)` |   |
| `rev_` | `integer` |   |

### `act_hi_actinst`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `proc_def_id_` | `character varying(64)` |   |
| `proc_inst_id_` | `character varying(64)` |   |
| `execution_id_` | `character varying(64)` |   |
| `act_id_` | `character varying(255)` |   |
| `task_id_` | `character varying(64)` |   |
| `call_proc_inst_id_` | `character varying(64)` |   |
| `act_name_` | `character varying(255)` |   |
| `act_type_` | `character varying(255)` |   |
| `assignee_` | `character varying(255)` |   |
| `start_time_` | `timestamp(6) without time zone` |   |
| `end_time_` | `timestamp(6) without time zone` |   |
| `duration_` | `bigint` |   |
| `delete_reason_` | `character varying(4000)` |   |
| `tenant_id_` | `character varying(255)` |   |

### `act_hi_attachment`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `rev_` | `integer` |   |
| `user_id_` | `character varying(255)` |   |
| `name_` | `character varying(255)` |   |
| `description_` | `character varying(4000)` |   |
| `type_` | `character varying(255)` |   |
| `task_id_` | `character varying(64)` |   |
| `proc_inst_id_` | `character varying(64)` |   |
| `url_` | `character varying(4000)` |   |
| `content_id_` | `character varying(64)` |   |
| `time_` | `timestamp(6) without time zone` |   |

### `act_hi_comment`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `type_` | `character varying(255)` |   |
| `time_` | `timestamp(6) without time zone` |   |
| `user_id_` | `character varying(255)` |   |
| `task_id_` | `character varying(64)` |   |
| `proc_inst_id_` | `character varying(64)` |   |
| `action_` | `character varying(255)` |   |
| `message_` | `character varying(4000)` |   |
| `full_msg_` | `bytea` |   |

### `act_hi_detail`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `type_` | `character varying(255)` |   |
| `proc_inst_id_` | `character varying(64)` |   |
| `execution_id_` | `character varying(64)` |   |
| `task_id_` | `character varying(64)` |   |
| `act_inst_id_` | `character varying(64)` |   |
| `name_` | `character varying(255)` |   |
| `var_type_` | `character varying(64)` |   |
| `rev_` | `integer` |   |
| `time_` | `timestamp(6) without time zone` |   |
| `bytearray_id_` | `character varying(64)` |   |
| `double_` | `double precision` |   |
| `long_` | `bigint` |   |
| `text_` | `character varying(4000)` |   |
| `text2_` | `character varying(4000)` |   |

### `act_hi_identitylink`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `group_id_` | `character varying(255)` |   |
| `type_` | `character varying(255)` |   |
| `user_id_` | `character varying(255)` |   |
| `task_id_` | `character varying(64)` |   |
| `proc_inst_id_` | `character varying(64)` |   |

### `act_hi_procinst`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `proc_inst_id_` | `character varying(64)` |   |
| `business_key_` | `character varying(255)` |   |
| `proc_def_id_` | `character varying(64)` |   |
| `start_time_` | `timestamp(6) without time zone` |   |
| `end_time_` | `timestamp(6) without time zone` |   |
| `duration_` | `bigint` |   |
| `start_user_id_` | `character varying(255)` |   |
| `start_act_id_` | `character varying(255)` |   |
| `end_act_id_` | `character varying(255)` |   |
| `super_process_instance_id_` | `character varying(64)` |   |
| `delete_reason_` | `character varying(4000)` |   |
| `tenant_id_` | `character varying(255)` |   |
| `name_` | `character varying(255)` |   |

### `act_hi_taskinst`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `proc_def_id_` | `character varying(64)` |   |
| `task_def_key_` | `character varying(255)` |   |
| `proc_inst_id_` | `character varying(64)` |   |
| `execution_id_` | `character varying(64)` |   |
| `name_` | `character varying(255)` |   |
| `parent_task_id_` | `character varying(64)` |   |
| `description_` | `character varying(4000)` |   |
| `owner_` | `character varying(255)` |   |
| `assignee_` | `character varying(255)` |   |
| `start_time_` | `timestamp(6) without time zone` |   |
| `claim_time_` | `timestamp(6) without time zone` |   |
| `end_time_` | `timestamp(6) without time zone` |   |
| `duration_` | `bigint` |   |
| `delete_reason_` | `character varying(4000)` |   |
| `priority_` | `integer` |   |
| `due_date_` | `timestamp(6) without time zone` |   |
| `form_key_` | `character varying(255)` |   |
| `category_` | `character varying(255)` |   |
| `tenant_id_` | `character varying(255)` |   |

### `act_hi_varinst`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `proc_inst_id_` | `character varying(64)` |   |
| `execution_id_` | `character varying(64)` |   |
| `task_id_` | `character varying(64)` |   |
| `name_` | `character varying(255)` |   |
| `var_type_` | `character varying(100)` |   |
| `rev_` | `integer` |   |
| `bytearray_id_` | `character varying(64)` |   |
| `double_` | `double precision` |   |
| `long_` | `bigint` |   |
| `text_` | `character varying(4000)` |   |
| `text2_` | `character varying(4000)` |   |
| `create_time_` | `timestamp(6) without time zone` |   |
| `last_updated_time_` | `timestamp(6) without time zone` |   |

### `act_id_group`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `rev_` | `integer` |   |
| `name_` | `character varying(255)` |   |
| `type_` | `character varying(255)` |   |

### `act_id_info`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `rev_` | `integer` |   |
| `user_id_` | `character varying(64)` |   |
| `type_` | `character varying(64)` |   |
| `key_` | `character varying(255)` |   |
| `value_` | `character varying(255)` |   |
| `password_` | `bytea` |   |
| `parent_id_` | `character varying(255)` |   |

### `act_id_membership`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `user_id_` | `character varying(64)` |   |
| `group_id_` | `character varying(64)` |   |

### `act_id_user`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `rev_` | `integer` |   |
| `first_` | `character varying(255)` |   |
| `last_` | `character varying(255)` |   |
| `email_` | `character varying(255)` |   |
| `pwd_` | `character varying(255)` |   |
| `picture_id_` | `character varying(64)` |   |

### `act_procdef_info`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `proc_def_id_` | `character varying(64)` |   |
| `rev_` | `integer` |   |
| `info_json_id_` | `character varying(64)` |   |

### `act_re_deployment`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `name_` | `character varying(255)` |   |
| `category_` | `character varying(255)` |   |
| `key_` | `character varying(255)` |   |
| `tenant_id_` | `character varying(255)` |   |
| `deploy_time_` | `timestamp(6) without time zone` |   |
| `engine_version_` | `character varying(255)` |   |

### `act_re_model`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `rev_` | `integer` |   |
| `name_` | `character varying(255)` |   |
| `key_` | `character varying(255)` |   |
| `category_` | `character varying(255)` |   |
| `create_time_` | `timestamp(6) without time zone` |   |
| `last_update_time_` | `timestamp(6) without time zone` |   |
| `version_` | `integer` |   |
| `meta_info_` | `character varying(4000)` |   |
| `deployment_id_` | `character varying(64)` |   |
| `editor_source_value_id_` | `character varying(64)` |   |
| `editor_source_extra_value_id_` | `character varying(64)` |   |
| `tenant_id_` | `character varying(255)` |   |

### `act_re_procdef`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `rev_` | `integer` |   |
| `category_` | `character varying(255)` |   |
| `name_` | `character varying(255)` |   |
| `key_` | `character varying(255)` |   |
| `version_` | `integer` |   |
| `deployment_id_` | `character varying(64)` |   |
| `resource_name_` | `character varying(4000)` |   |
| `dgrm_resource_name_` | `character varying(4000)` |   |
| `description_` | `character varying(4000)` |   |
| `has_start_form_key_` | `boolean` |   |
| `has_graphical_notation_` | `boolean` |   |
| `suspension_state_` | `integer` |   |
| `tenant_id_` | `character varying(255)` |   |
| `engine_version_` | `character varying(255)` |   |

### `act_ru_deadletter_job`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `rev_` | `integer` |   |
| `type_` | `character varying(255)` |   |
| `exclusive_` | `boolean` |   |
| `execution_id_` | `character varying(64)` |   |
| `process_instance_id_` | `character varying(64)` |   |
| `proc_def_id_` | `character varying(64)` |   |
| `exception_stack_id_` | `character varying(64)` |   |
| `exception_msg_` | `character varying(4000)` |   |
| `duedate_` | `timestamp(6) without time zone` |   |
| `repeat_` | `character varying(255)` |   |
| `handler_type_` | `character varying(255)` |   |
| `handler_cfg_` | `character varying(4000)` |   |
| `tenant_id_` | `character varying(255)` |   |

### `act_ru_event_subscr`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `rev_` | `integer` |   |
| `event_type_` | `character varying(255)` |   |
| `event_name_` | `character varying(255)` |   |
| `execution_id_` | `character varying(64)` |   |
| `proc_inst_id_` | `character varying(64)` |   |
| `activity_id_` | `character varying(64)` |   |
| `configuration_` | `character varying(255)` |   |
| `created_` | `timestamp(6) without time zone` |   |
| `proc_def_id_` | `character varying(64)` |   |
| `tenant_id_` | `character varying(255)` |   |

### `act_ru_execution`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `rev_` | `integer` |   |
| `proc_inst_id_` | `character varying(64)` |   |
| `business_key_` | `character varying(255)` |   |
| `parent_id_` | `character varying(64)` |   |
| `proc_def_id_` | `character varying(64)` |   |
| `super_exec_` | `character varying(64)` |   |
| `root_proc_inst_id_` | `character varying(64)` |   |
| `act_id_` | `character varying(255)` |   |
| `is_active_` | `boolean` |   |
| `is_concurrent_` | `boolean` |   |
| `is_scope_` | `boolean` |   |
| `is_event_scope_` | `boolean` |   |
| `is_mi_root_` | `boolean` |   |
| `suspension_state_` | `integer` |   |
| `cached_ent_state_` | `integer` |   |
| `tenant_id_` | `character varying(255)` |   |
| `name_` | `character varying(255)` |   |
| `start_time_` | `timestamp(6) without time zone` |   |
| `start_user_id_` | `character varying(255)` |   |
| `lock_time_` | `timestamp(6) without time zone` |   |
| `is_count_enabled_` | `boolean` |   |
| `evt_subscr_count_` | `integer` |   |
| `task_count_` | `integer` |   |
| `job_count_` | `integer` |   |
| `timer_job_count_` | `integer` |   |
| `susp_job_count_` | `integer` |   |
| `deadletter_job_count_` | `integer` |   |
| `var_count_` | `integer` |   |
| `id_link_count_` | `integer` |   |

### `act_ru_identitylink`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `rev_` | `integer` |   |
| `group_id_` | `character varying(255)` |   |
| `type_` | `character varying(255)` |   |
| `user_id_` | `character varying(255)` |   |
| `task_id_` | `character varying(64)` |   |
| `proc_inst_id_` | `character varying(64)` |   |
| `proc_def_id_` | `character varying(64)` |   |

### `act_ru_job`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `rev_` | `integer` |   |
| `type_` | `character varying(255)` |   |
| `lock_exp_time_` | `timestamp(6) without time zone` |   |
| `lock_owner_` | `character varying(255)` |   |
| `exclusive_` | `boolean` |   |
| `execution_id_` | `character varying(64)` |   |
| `process_instance_id_` | `character varying(64)` |   |
| `proc_def_id_` | `character varying(64)` |   |
| `retries_` | `integer` |   |
| `exception_stack_id_` | `character varying(64)` |   |
| `exception_msg_` | `character varying(4000)` |   |
| `duedate_` | `timestamp(6) without time zone` |   |
| `repeat_` | `character varying(255)` |   |
| `handler_type_` | `character varying(255)` |   |
| `handler_cfg_` | `character varying(4000)` |   |
| `tenant_id_` | `character varying(255)` |   |

### `act_ru_suspended_job`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `rev_` | `integer` |   |
| `type_` | `character varying(255)` |   |
| `exclusive_` | `boolean` |   |
| `execution_id_` | `character varying(64)` |   |
| `process_instance_id_` | `character varying(64)` |   |
| `proc_def_id_` | `character varying(64)` |   |
| `retries_` | `integer` |   |
| `exception_stack_id_` | `character varying(64)` |   |
| `exception_msg_` | `character varying(4000)` |   |
| `duedate_` | `timestamp(6) without time zone` |   |
| `repeat_` | `character varying(255)` |   |
| `handler_type_` | `character varying(255)` |   |
| `handler_cfg_` | `character varying(4000)` |   |
| `tenant_id_` | `character varying(255)` |   |

### `act_ru_task`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `rev_` | `integer` |   |
| `execution_id_` | `character varying(64)` |   |
| `proc_inst_id_` | `character varying(64)` |   |
| `proc_def_id_` | `character varying(64)` |   |
| `name_` | `character varying(255)` |   |
| `parent_task_id_` | `character varying(64)` |   |
| `description_` | `character varying(4000)` |   |
| `task_def_key_` | `character varying(255)` |   |
| `owner_` | `character varying(255)` |   |
| `assignee_` | `character varying(255)` |   |
| `delegation_` | `character varying(64)` |   |
| `priority_` | `integer` |   |
| `create_time_` | `timestamp(6) without time zone` |   |
| `due_date_` | `timestamp(6) without time zone` |   |
| `category_` | `character varying(255)` |   |
| `suspension_state_` | `integer` |   |
| `tenant_id_` | `character varying(255)` |   |
| `form_key_` | `character varying(255)` |   |
| `claim_time_` | `timestamp(6) without time zone` |   |

### `act_ru_timer_job`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `rev_` | `integer` |   |
| `type_` | `character varying(255)` |   |
| `lock_exp_time_` | `timestamp(6) without time zone` |   |
| `lock_owner_` | `character varying(255)` |   |
| `exclusive_` | `boolean` |   |
| `execution_id_` | `character varying(64)` |   |
| `process_instance_id_` | `character varying(64)` |   |
| `proc_def_id_` | `character varying(64)` |   |
| `retries_` | `integer` |   |
| `exception_stack_id_` | `character varying(64)` |   |
| `exception_msg_` | `character varying(4000)` |   |
| `duedate_` | `timestamp(6) without time zone` |   |
| `repeat_` | `character varying(255)` |   |
| `handler_type_` | `character varying(255)` |   |
| `handler_cfg_` | `character varying(4000)` |   |
| `tenant_id_` | `character varying(255)` |   |

### `act_ru_variable`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id_` | `character varying(64)` |   |
| `rev_` | `integer` |   |
| `type_` | `character varying(255)` |   |
| `name_` | `character varying(255)` |   |
| `execution_id_` | `character varying(64)` |   |
| `proc_inst_id_` | `character varying(64)` |   |
| `task_id_` | `character varying(64)` |   |
| `bytearray_id_` | `character varying(64)` |   |
| `double_` | `double precision` |   |
| `long_` | `bigint` |   |
| `text_` | `character varying(4000)` |   |
| `text2_` | `character varying(4000)` |   |

### `em_base_field`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `name` | `character varying(50)` | 中文名 |
| `css_type` | `character varying(50)` | 单选o/多选m |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |

### `em_dictionary`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `name` | `character varying(50)` | 名 |
| `sort` | `integer` | 排序 |
| `description` | `character varying(200)` | 描述 |
| `p_id` | `bigint` | 父ID |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `field_id` | `bigint` | 字段ID |

### `em_knowledge`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `name` | `character varying(100)` |   |
| `kind_value` | `character varying(50)` | 类别 |
| `type_value` | `character varying(50)` | 类型 |
| `source_unit_id` | `character varying(50)` |   |
| `source_unit_name` | `character varying(50)` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `content` | `text` | 内容 |
| `create_user_name` | `character varying(255)` | 创建人 |
| `kind_id` | `bigint` |   |
| `type_id` | `bigint` |   |

### `em_model`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `name` | `character varying(100)` | 模板名 |
| `source_unit_id` | `character varying(64)` | 来源单位ID |
| `source_unit_name` | `character varying(70)` | 来源单位名 |
| `create_time` | `bigint` | 创建时间 |
| `update_time` | `bigint` | 更新时间 |
| `create_user_id` | `character varying(50)` | 创建人 |
| `update_user_id` | `character varying(50)` | 更新人 |
| `available` | `boolean` | 是否可用 |
| `create_user_name` | `character varying(50)` | 创建人用户名 |
| `alterable_content` | `json` | 可变字段json |
| `plan_type` | `json` | 预案类型 |

### `em_plan`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `name` | `character varying(100)` | 名称 |
| `kind_value` | `character varying(50)` | 预案类别value |
| `level` | `character varying(50)` | 预案等级 |
| `source_unit_id` | `character varying(70)` | 来源部门ID |
| `source_unit_name` | `character varying(70)` | 来源部门名 |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `type_value` | `character varying(50)` | 预案类型value |
| `create_user_name` | `character varying(50)` | 创建人用户名 |
| `alterable_content` | `json` | 内容字段值 |
| `follow_person` | `json` | 设为加密的关注人员 |
| `secret` | `boolean` | 是否加密 |
| `model_name` | `character varying(255)` | 模板名 |
| `kind_id` | `bigint` |   |
| `type_id` | `bigint` |   |
| `level_id` | `bigint` |   |

### `ods_rt_yjyd_ipc_device`
**描述**: 一机一档设备信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `approvalstatus` | `character varying` | APPROVALSTATUS |
| `businesscode` | `character varying` | BUSINESSCODE |
| `civilcode` | `character varying` | CIVILCODE |
| `departmentcode` | `character varying` | DEPARTMENTCODE |
| `gbid` | `character varying` | GBID |
| `ipv4` | `character varying` | IPV4 |
| `ipv6` | `character varying` | IPV6 |
| `latitude` | `character varying` | LATITUDE |
| `lifestatus` | `character varying` | LIFESTATUS |
| `longitude` | `character varying` | LONGITUDE |
| `mac` | `character varying` | MAC |
| `manufactorcode` | `character varying` | MANUFACTORCODE |
| `model` | `character varying` | MODEL |
| `name` | `character varying` | NAME |
| `networkflg` | `character varying` | NETWORKFLG |
| `status` | `character varying` | STATUS |
| `typecode` | `character varying` | TYPECODE |
| `updatetime` | `bigint` | UPDATETIME |
| `ipc_adminunit` | `character varying` | IPC_ADMINUNIT |
| `ipc_adminunitcontact` | `character varying` | IPC_ADMINUNITCONTACT |
| `ipc_alarmsend` | `character varying` | IPC_ALARMSEND |
| `ipc_applicationtype` | `character varying` | IPC_APPLICATIONTYPE |
| `ipc_assemblyline` | `character varying` | IPC_ASSEMBLYLINE |
| `ipc_belongtotype` | `character varying` | IPC_BELONGTOTYPE |
| `ipc_cameraability` | `character varying` | IPC_CAMERAABILITY |
| `ipc_channelnumber` | `character varying` | IPC_CHANNELNUMBER |
| `ipc_childgbid` | `character varying` | IPC_CHILDGBID |
| `ipc_deptbusiness` | `character varying` | IPC_DEPTBUSINESS |
| `ipc_devicefunctiontype` | `character varying` | IPC_DEVICEFUNCTIONTYPE |
| `ipc_deviceport` | `character varying` | IPC_DEVICEPORT |
| `ipc_deviceptztype` | `character varying` | IPC_DEVICEPTZTYPE |
| `ipc_devicesupplylighttype` | `character varying` | IPC_DEVICESUPPLYLIGHTTYPE |
| `ipc_dirtype` | `character varying` | IPC_DIRTYPE |
| `ipc_doorplateaddr` | `character varying` | IPC_DOORPLATEADDR |
| `ipc_doorplatenum` | `character varying` | IPC_DOORPLATENUM |
| `ipc_doorplatesuffix` | `character varying` | IPC_DOORPLATESUFFIX |
| `ipc_encodingformat` | `character varying` | IPC_ENCODINGFORMAT |
| `ipc_erectionheight` | `character varying` | IPC_ERECTIONHEIGHT |
| `ipc_installtime` | `character varying` | IPC_INSTALLTIME |
| `ipc_keeptime` | `character varying` | IPC_KEEPTIME |
| `ipc_monitortype` | `character varying` | IPC_MONITORTYPE |
| `ipc_networkattr` | `character varying` | IPC_NETWORKATTR |
| `ipc_organcode` | `character varying` | IPC_ORGANCODE |
| `ipc_pointalias` | `character varying` | IPC_POINTALIAS |
| `ipc_positiontypes` | `character varying` | IPC_POSITIONTYPES |
| `ipc_projectname` | `character varying` | IPC_PROJECTNAME |
| `ipc_relateddevice` | `character varying` | IPC_RELATEDDEVICE |
| `ipc_repaireunit` | `character varying` | IPC_REPAIREUNIT |
| `ipc_resolution` | `character varying` | IPC_RESOLUTION |
| `ipc_storagedeviceip` | `character varying` | IPC_STORAGEDEVICEIP |
| `ipc_street` | `character varying` | IPC_STREET |
| `current_ts` | `character varying` | CURRENT_TS |

### `ods_rt_yjyd_ipc_device_distinct`
**描述**: 一机一档设备信息(去重)

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `approvalstatus` | `character varying(10485760)` |   |
| `businesscode` | `character varying(10485760)` |   |
| `civilcode` | `character varying(10485760)` |   |
| `departmentcode` | `character varying(10485760)` |   |
| `gbid` | `character varying(10485760)` |   |
| `ipv4` | `character varying(10485760)` |   |
| `ipv6` | `character varying(10485760)` |   |
| `latitude` | `character varying(10485760)` |   |
| `lifestatus` | `character varying(10485760)` |   |
| `longitude` | `character varying(10485760)` |   |
| `mac` | `character varying(10485760)` |   |
| `manufactorcode` | `character varying(10485760)` |   |
| `model` | `character varying(10485760)` |   |
| `name` | `character varying(10485760)` |   |
| `networkflg` | `character varying(10485760)` |   |
| `status` | `character varying(10485760)` |   |
| `typecode` | `character varying(10485760)` |   |
| `updatetime` | `bigint` |   |
| `ipc_adminunit` | `character varying(10485760)` |   |
| `ipc_adminunitcontact` | `character varying(10485760)` |   |
| `ipc_alarmsend` | `character varying(10485760)` |   |
| `ipc_applicationtype` | `character varying(10485760)` |   |
| `ipc_assemblyline` | `character varying(10485760)` |   |
| `ipc_belongtotype` | `character varying(10485760)` |   |
| `ipc_cameraability` | `character varying(10485760)` |   |
| `ipc_channelnumber` | `character varying(10485760)` |   |
| `ipc_childgbid` | `character varying(10485760)` |   |
| `ipc_deptbusiness` | `character varying(10485760)` |   |
| `ipc_devicefunctiontype` | `character varying(10485760)` |   |
| `ipc_deviceport` | `character varying(10485760)` |   |
| `ipc_deviceptztype` | `character varying(10485760)` |   |
| `ipc_devicesupplylighttype` | `character varying(10485760)` |   |
| `ipc_dirtype` | `character varying(10485760)` |   |
| `ipc_doorplateaddr` | `character varying(10485760)` |   |
| `ipc_doorplatenum` | `character varying(10485760)` |   |
| `ipc_doorplatesuffix` | `character varying(10485760)` |   |
| `ipc_encodingformat` | `character varying(10485760)` |   |
| `ipc_erectionheight` | `character varying(10485760)` |   |
| `ipc_installtime` | `character varying(10485760)` |   |
| `ipc_keeptime` | `character varying(10485760)` |   |
| `ipc_monitortype` | `character varying(10485760)` |   |
| `ipc_networkattr` | `character varying(10485760)` |   |
| `ipc_organcode` | `character varying(10485760)` |   |
| `ipc_pointalias` | `character varying(10485760)` |   |
| `ipc_positiontypes` | `character varying(10485760)` |   |
| `ipc_projectname` | `character varying(10485760)` |   |
| `ipc_relateddevice` | `character varying(10485760)` |   |
| `ipc_repaireunit` | `character varying(10485760)` |   |
| `ipc_resolution` | `character varying(10485760)` |   |
| `ipc_storagedeviceip` | `character varying(10485760)` |   |
| `ipc_street` | `character varying(10485760)` |   |
| `current_ts` | `character varying(10485760)` |   |

### `spatial_ref_sys`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `srid` | `integer` |   |
| `auth_name` | `character varying(256)` |   |
| `auth_srid` | `integer` |   |
| `srtext` | `character varying(2048)` |   |
| `proj4text` | `character varying(2048)` |   |

### `std_evt_dpt_aj_clcs`
**描述**: 大平台案件处理措施

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `csbh` | `character varying(23)` | 措施编号 |
| `ajbh` | `character varying(20)` | 案件编号 |
| `flyj` | `character varying(1000)` | 法律依据 |
| `bgqczcs` | `character varying(2)` | 变更前处置措施 |
| `cqclcsdm` | `character varying(4)` | 呈请处理措施代码 |
| `qssj` | `timestamp(6) without time zone` | 起始时间 |
| `zzsj` | `timestamp(6) without time zone` | 终止时间 |
| `cqsx` | `character varying(400)` | 呈请事项 |
| `cbrbh` | `character varying(60)` | 承办人编号 |
| `cbrq` | `date` | 承办日期 |
| `cbryj` | `character varying(400)` | 承办人意见 |
| `cbdwshrbh` | `character varying(6)` | 承办单位审核人编号 |
| `cbdwshrq` | `date` | 承办单位审核日期 |
| `cbdwshjgdm` | `character varying(1)` | 承办单位审核结果代码 |
| `cbdwshyj` | `character varying(1000)` | 承办单位审核意见 |
| `shbmbh` | `character varying(12)` | 审核部门编号 |
| `shrbh` | `character varying(6)` | 审核人编号 |
| `shrq` | `date` | 审核日期 |
| `shjgdm` | `character varying(1)` | 审核结果代码 |
| `shyj` | `character varying(1000)` | 审核意见 |
| `spbmbh` | `character varying(12)` | 审批部门编号 |
| `sprbh` | `character varying(6)` | 审批人编号 |
| `sprq` | `date` | 审批日期 |
| `spyj` | `character varying(1000)` | 审批意见 |
| `spjgdm` | `character varying(1)` | 审批结果代码 |
| `rsrq` | `date` | 入所日期 |
| `chusuorq` | `character varying(16)` | 出所日期 |
| `qbfsdm` | `character varying(1)` | 取保方式代码 |
| `csbz` | `character varying(800)` | 措施备注 |
| `dbfsdm` | `character varying(1)` | 逮捕方式代码 |
| `jcjgyjdm` | `character varying(2)` | 检察机关意见代码 |
| `jcjgmc` | `character varying(200)` | 检察机关名称 |
| `jcjgpsrq` | `date` | 检察机关批示日期 |
| `cswh` | `character varying(100)` | 措施文号 |
| `sfbczc` | `character varying(1)` | 补充侦查标志 |
| `psbmbh` | `character varying(12)` | 批示部门编号 |
| `psjgdm` | `character varying(1)` | 批示结果代码 |
| `psrbh` | `character varying(6)` | 批示人编号 |
| `psrq` | `date` | 批示日期 |
| `psyj` | `character varying(1000)` | 批示意见 |
| `fhqk` | `character varying(4000)` | 复核情况 |
| `fhyj` | `character varying(4000)` | 复核意见 |
| `fhflyj` | `character varying(1000)` | 复核法律依据 |
| `shfzr` | `character varying(60)` | 审核负责人 |
| `csjdqxdm` | `character varying(6)` | 措施决定期限代码 |
| `csjdjgdm` | `character varying(5)` | 措施决定结果代码 |
| `jdrq` | `date` | 决定日期 |
| `jdjgbh` | `character varying(12)` | 决定机关编号 |
| `zzjdqx` | `character varying(6)` | 最终决定期限代码 |
| `ytlq` | `character varying(16)` | 原停留期 |
| `xtlq` | `character varying(16)` | 现停留期至 |
| `bmjbdm` | `character varying(2)` | 保密级别代码 |
| `cbdwmc` | `character varying(200)` | 承办单位名称 |
| `cbrxm` | `character varying(400)` | 承办人姓名 |
| `djsj` | `timestamp(6) without time zone` | 登记时间 |
| `djrbh` | `character varying(6)` | 登记人编号 |
| `djrxm` | `character varying(60)` | 登记人姓名 |
| `djdwbh` | `character varying(12)` | 登记单位编号 |
| `djdwmc` | `character varying(200)` | 登记单位名称 |
| `xgsj` | `timestamp(6) without time zone` | 修改时间 |
| `xgrbh` | `character varying(6)` | 修改人编号 |
| `xgrxm` | `character varying(64)` | 修改人姓名 |
| `xgdwbh` | `character varying(12)` | 修改单位编号 |
| `xgdwmc` | `character varying(200)` | 修改单位名称 |
| `shbmmc` | `character varying(200)` | 审核部门名称 |
| `shrxm` | `character varying(60)` | 审核人姓名 |
| `spbmmc` | `character varying(200)` | 审批部门名称 |
| `sprxm` | `character varying(200)` | 审批人姓名 |
| `cbdwshrxm` | `character varying(60)` | 承办单位审核人姓名 |
| `jdjgmc` | `character varying(200)` | 决定机关名称 |
| `wsbz` | `character varying(1)` | 文书标志 |
| `cbdwbh` | `character varying(12)` | 承办单位编号 |
| `dxlbdm` | `character varying(1)` | 对象类别代码 |
| `baozhengrenxm` | `character varying(64)` | 保证人姓名 |
| `bzje` | `numeric(10,2)` | 保证金额 |
| `jcjgbh` | `character varying(12)` | 检查机关编号 |
| `spjbdm` | `character varying(1)` | 审批级别代码 |
| `gljgbh` | `character varying(2000)` | 关联机构编号 |
| `dxmc` | `character varying(200)` | 对象名称 |
| `dxbh` | `character varying(23)` | 对象编号 |
| `dxxbdm` | `character varying(1)` | 对象性别代码 |
| `dxcsrq` | `date` | 对象出生日期 |
| `dxzjzljhm` | `character varying(200)` | 对象证件种类及号码 |
| `dxxzz` | `character varying(200)` | 对象现住址 |
| `dxgzdw` | `character varying(200)` | 对象工作单位 |
| `dxlxfs` | `character varying(200)` | 对象联系方式 |
| `dxfrdbxm` | `character varying(200)` | 对象法人代表姓名 |
| `dxcyrlbdm` | `character varying(1)` | 对象持有人类别代码 |
| `cszxdd` | `character varying(200)` | 措施执行地点 |
| `ssjgmc` | `character varying(200)` | 诉讼机构名称 |
| `fyjgmc` | `character varying(200)` | 复议机关名称 |
| `shspbsdm` | `character varying(1)` | 审核审批标识代码 |
| `csyy` | `character varying(400)` | 措施原因 |
| `csdxxx` | `character varying(400)` | 措施对象信息 |
| `cszxrxm` | `character varying(200)` | 措施执行人姓名 |
| `hxcsbz` | `character varying(1)` | 后续措施标志 |
| `bcxx` | `character varying(2000)` | 补充信息 |
| `cszxdwmc` | `character varying(200)` | 措施执行单位名称 |
| `csajlbmc` | `character varying(200)` | 措施案件类别名称 |
| `jzcqbs` | `character varying(1)` | 集中呈请标志 |
| `cqwsbh` | `character varying(23)` | 呈请文书编号 |
| `csjsr` | `character varying(26)` | 措施接收人编号 |
| `jsrxm` | `character varying(200)` | 接收人姓名 |
| `psrxm` | `character varying(200)` | 批示人姓名 |
| `sdrq` | `date` | 送达日期 |
| `sdrxm` | `character varying(60)` | 送达人 |
| `sjshbmbh` | `character varying(12)` | 市级审核部门编号 |
| `sjshjgdm` | `character varying(1)` | 市级审核结果代码 |
| `sjshrbh` | `character varying(6)` | 市级审核人编号 |
| `sjshrxm` | `character varying(200)` | 市级审核人姓名 |
| `sjshrq` | `date` | 市级审核日期 |
| `sjshyj` | `character varying(1000)` | 市级审核意见 |
| `sjshbmmc` | `character varying(200)` | 市级审核部门名称 |
| `psbmmc` | `character varying(200)` | 批示部门名称 |
| `zdshrq` | `date` | 总队审核日期 |
| `zdshbmbh` | `character varying(12)` | 总队审核部门编号 |
| `zdshbmmc` | `character varying(200)` | 总队审核部门名称 |
| `zdshrbh` | `character varying(6)` | 总队审核人编号 |
| `zdshrxm` | `character varying(64)` | 总队审核人姓名 |
| `zdshjgdm` | `character varying(1)` | 总队审核结果代码 |
| `zdshyj` | `character varying(1000)` | 总队审核意见 |
| `fzybh` | `character varying(6)` | 法制员编号 |
| `fzyxm` | `character varying(64)` | 法制员姓名 |
| `fzybmbh` | `character varying(12)` | 法制员部门编号 |
| `fzybmmc` | `character varying(200)` | 法制员部门名称 |
| `fzyshjgdm` | `character varying(1)` | 法制员审核结果代码 |
| `fzyshrq` | `date` | 法制员审核日期 |
| `fzyshyj` | `character varying(1000)` | 法制员审核意见 |
| `cqflbdm` | `character varying(2)` | 呈请副类别代码 |
| `ssyj` | `character varying(2500)` | 事实依据 |
| `start_dt` | `date` | 开始日期 |
| `end_dt` | `date` | 结束日期 |
| `del_flag` | `character varying(1)` | 删除标志 |
| `etl_job` | `character varying(50)` | ETL任务名 |

### `std_evt_dpt_aj_flws`
**描述**: 大平台案件法律文书

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `jlbh` | `character varying(23)` | 记录编号 |
| `csbh` | `character varying(23)` | 措施编号 |
| `ajbh` | `character varying(20)` | 案件编号 |
| `wszbh` | `character varying(8)` | 文书字编号 |
| `wszmc` | `character varying(60)` | 文书字名称 |
| `wsn` | `character varying(8)` | 文书年 |
| `wsh` | `character varying(10)` | 文书号 |
| `wsbtdm` | `character varying(4)` | 文书标题代码 |
| `wsbtmc` | `character varying(200)` | 文书标题名称 |
| `wsnr` | `character varying(4000)` | 文书内容 |
| `tfrbh` | `character varying(6)` | 填发人编号 |
| `tfrxm` | `character varying(64)` | 填发人姓名 |
| `tfsj` | `date` | 填发时间 |
| `tfdwbh` | `character varying(12)` | 填发单位编号 |
| `tfdwmc` | `character varying(200)` | 填发单位名称 |
| `djsj` | `timestamp(6) without time zone` | 登记时间 |
| `djrbh` | `character varying(6)` | 登记人编号 |
| `djrxm` | `character varying(64)` | 登记人姓名 |
| `djdwbh` | `character varying(12)` | 登记单位编号 |
| `djdwmc` | `character varying(200)` | 登记单位名称 |
| `xgsj` | `timestamp(6) without time zone` | 修改时间 |
| `xgrbh` | `character varying(6)` | 修改人编号 |
| `xgrxm` | `character varying(64)` | 修改人姓名 |
| `xgdwbh` | `character varying(12)` | 修改单位编号 |
| `xgdwmc` | `character varying(200)` | 修改单位名称 |
| `wslx` | `character varying(2)` | 文书类型代码 |
| `wswh` | `character varying(100)` | 法律文书文号 |
| `wszt` | `character varying(2)` | 法律文书状态 |
| `cbdwfzrqz` | `character varying(1)` | 承办单位负责人签章标志 |
| `shrqzbz` | `character varying(1)` | 审核人签章标志 |
| `sprqzbz` | `character varying(1)` | 审批人签章标志 |
| `psrqzbz` | `character varying(1)` | 批示人签章标志 |
| `wsqzbz` | `character varying(1)` | 文书签章标志 |
| `dxbh` | `character varying(2000)` | 对象编号 |
| `sjshrqz` | `character varying(1)` | 市级审核人签章标志 |
| `zdshrqz` | `character varying(1)` | 重点审核人签章标志 |
| `qzgzdm` | `character varying(4)` | 签字盖章代码 |
| `fzdxbh` | `character varying(2000)` | 犯罪对象编号 |
| `wbdrbs` | `character varying(1)` | 外部导入标志 |
| `wsnr_pdf` | `character varying(4000)` | PDF文书内容 |
| `wsnr_bj` | `character varying(2500)` | 编辑内容 |
| `wsnr_wps` | `character varying(4000)` | WPS编辑内容 |
| `qmnybs` | `character varying(200)` | 签名捺印标志 |
| `start_dt` | `date` | 开始日期 |
| `end_dt` | `date` | 结束日期 |
| `del_flag` | `character varying(1)` | 删除标志 |
| `etl_job` | `character varying(50)` | ETL任务名 |

### `std_evt_dpt_aj_jbxx`
**描述**: 大平台案件基本信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `ajjlbh` | `character varying(23)` | 案件记录编号 |
| `ajbh` | `character varying(20)` | 案件编号 |
| `ajmjdm` | `character varying(1)` | 案件密级代码 |
| `ajlbdm` | `character varying(6)` | 案件类别代码 |
| `ajfabdm` | `character varying(8)` | 案件副案别代码 |
| `kfxajlbdm` | `character varying(2)` | 可防性案件类别代码 |
| `ajswqhlbdm` | `character varying(1)` | 案件涉外侵害类别代码 |
| `ajmc` | `character varying(200)` | 案件名称 |
| `ajsx` | `character varying(16)` | 案件属性 |
| `ajztdm` | `character varying(2)` | 案件状态代码 |
| `ajxzdm` | `character varying(3)` | 案件性质代码 |
| `ajlydm` | `character varying(2)` | 案件来源代码 |
| `barxm` | `character varying(64)` | 报案人姓名 |
| `barxbdm` | `character varying(1)` | 报案人性别代码 |
| `barcsrq` | `timestamp(6) without time zone` | 报案人出生日期 |
| `bardwmc` | `character varying(200)` | 报案人单位名称 |
| `barlxfs` | `character varying(100)` | 报案人联系方式 |
| `barzz` | `character varying(200)` | 报案人住址 |
| `barzjzldm` | `character varying(3)` | 报案人证件种类代码 |
| `barzjhm` | `character varying(60)` | 报案人证件号码 |
| `barbmjbdm` | `character varying(2)` | 报案人保密级别代码 |
| `basj` | `timestamp(6) without time zone` | 报案时间 |
| `fxsj` | `timestamp(6) without time zone` | 发现时间 |
| `fasjsx` | `timestamp(6) without time zone` | 发案时间上限 |
| `fasjxx` | `timestamp(6) without time zone` | 发案时间下限 |
| `ajssxzqh` | `character varying(6)` | 案件所属县区编号 |
| `ajjlxdm` | `character varying(12)` | 案件街路巷编号 |
| `ajmlph` | `character varying(40)` | 案件门楼牌号 |
| `ajmphz` | `character varying(1)` | 案件门牌后缀 |
| `ajmlxxdz` | `character varying(200)` | 案件门楼详细地址 |
| `ajxxdz` | `character varying(200)` | 案件详细地址 |
| `ajsszrqbh` | `character varying(12)` | 案件所属责任区编号 |
| `ajsszrqmc` | `character varying(200)` | 案件所属责任区名称 |
| `ajfadydm` | `character varying(1)` | 案件发案地域代码 |
| `ajfacsdm` | `character varying(2)` | 案件发案处所代码 |
| `ajfabwdm` | `character varying(4)` | 案件发案部位代码 |
| `slsj` | `timestamp(6) without time zone` | 受理时间 |
| `slrbh` | `character varying(6)` | 受理人编号 |
| `slrxm` | `character varying(64)` | 受理人姓名 |
| `sldwbh` | `character varying(12)` | 受理单位编号 |
| `sldwmc` | `character varying(200)` | 受理单位名称 |
| `ajslfsdm` | `character varying(2)` | 案件受理方式代码 |
| `jyaq` | `character varying(4000)` | 简要案情 |
| `zbdwbh` | `character varying(12)` | 主办单位编号 |
| `zbdwmc` | `character varying(200)` | 主办单位名称 |
| `xbdwbh` | `character varying(24)` | 协办单位编号 |
| `zsbadwbh` | `character varying(12)` | 直属办案单位编号 |
| `zsbadwmc` | `character varying(200)` | 直属办案单位名称 |
| `zbrbh` | `character varying(6)` | 主办人编号 |
| `zbrxm` | `character varying(64)` | 主办人姓名 |
| `xbrbh` | `character varying(200)` | 协办人编号 |
| `xbrxm` | `character varying(500)` | 协办人姓名 |
| `ladwbh` | `character varying(12)` | 立案单位编号 |
| `ladwmc` | `character varying(200)` | 立案单位名称 |
| `lasj` | `timestamp(6) without time zone` | 立案时间 |
| `lapzrbh` | `character varying(6)` | 立案批准人编号 |
| `lapzrxm` | `character varying(64)` | 立案批准人姓名 |
| `zabz` | `character varying(1)` | 专案标志 |
| `ajblyydm` | `character varying(1)` | 案件补立原因代码 |
| `ajwhcddm` | `character varying(1)` | 案件危害程度代码 |
| `dbjbdm` | `character varying(1)` | 督办级别代码 |
| `dbbh` | `character varying(40)` | 督办编号 |
| `ajgxfgdm` | `character varying(2)` | 案件管辖分工代码 |
| `ajfzztlxdm` | `character varying(1)` | 案件犯罪主体类型代码 |
| `parq` | `timestamp(6) without time zone` | 破案日期 |
| `pafsdm` | `character varying(3)` | 破案方式代码 |
| `palxdm` | `character varying(1)` | 破案类型代码 |
| `padwbh` | `character varying(12)` | 破案单位编号 |
| `padwmc` | `character varying(200)` | 破案单位名称 |
| `xpdwmc` | `character varying(200)` | 协破单位名称 |
| `pajk` | `character varying(4000)` | 破案简况 |
| `aqzs` | `character varying(4000)` | 案情综述 |
| `jarq` | `timestamp(6) without time zone` | 结案日期 |
| `cxrq` | `timestamp(6) without time zone` | 撤销日期 |
| `cxyydm` | `character varying(1)` | 撤销原因代码 |
| `gdztdm` | `character varying(1)` | 归档状态代码 |
| `gdsj` | `character varying(28)` | 归档时间 |
| `jsdwbh` | `character varying(12)` | 接收单位编号 |
| `yssj` | `timestamp(6) without time zone` | 移送时间 |
| `ysdwbh` | `character varying(12)` | 移送单位编号 |
| `ysrbh` | `character varying(68)` | 移送人编号 |
| `ysdwlxdh` | `character varying(32)` | 移送单位联系电话 |
| `ysyysm` | `character varying(200)` | 移送原因说明 |
| `sazjz` | `numeric(17,0)` | 涉案总价值 |
| `jjss` | `numeric(17,0)` | 经济损失 |
| `whzjz` | `numeric(17,0)` | 挽回总价值 |
| `jhzjz` | `numeric(17,0)` | 缴获总价值 |
| `zars` | `integer` | 作案人数 |
| `jjets` | `integer` | 解救儿童数 |
| `jjfns` | `integer` | 解救妇女数 |
| `jjrzs` | `integer` | 解救人质数 |
| `rysss` | `integer` | 人员受伤数 |
| `rysws` | `integer` | 人员死亡数 |
| `yxcbsbz` | `character varying(1)` | 有现场标识代码 |
| `kcxcbz` | `character varying(1)` | 勘察现场标志 |
| `fjcabh` | `character varying(20)` | 分局串案编号 |
| `sjcabh` | `character varying(20)` | 市局串案编号 |
| `xsbh` | `character varying(23)` | 线索编号 |
| `zajbh` | `character varying(20)` | 转案件编号 |
| `djsj` | `timestamp(6) without time zone` | 登记时间 |
| `djrbh` | `character varying(6)` | 登记人编号 |
| `djrxm` | `character varying(64)` | 登记人姓名 |
| `djdwbh` | `character varying(12)` | 登记单位编号 |
| `djdwmc` | `character varying(200)` | 登记单位名称 |
| `xgsj` | `timestamp(6) without time zone` | 修改时间 |
| `xgrbh` | `character varying(6)` | 修改人编号 |
| `xgrxm` | `character varying(64)` | 修改人姓名 |
| `xgdwbh` | `character varying(12)` | 修改单位编号 |
| `xgdwmc` | `character varying(200)` | 修改单位名称 |
| `jssj` | `timestamp(6) without time zone` | 接收时间 |
| `flajbh` | `character varying(32)` | 分类案件编号 |
| `stcabh` | `character varying(20)` | 省厅串案编号 |
| `cxdwbh` | `character varying(12)` | 撤销单位编号 |
| `cxdwmc` | `character varying(200)` | 撤销单位名称 |
| `cxpzrbh` | `character varying(6)` | 撤销批准人编号 |
| `cxpzrxm` | `character varying(64)` | 撤销批准人姓名 |
| `papzsj` | `timestamp(6) without time zone` | 破案批准时间 |
| `papzrxm` | `character varying(64)` | 破案批准人姓名 |
| `papzdwbh` | `character varying(200)` | 破案批准单位名称 |
| `sldwlxdh` | `character varying(32)` | 受理单位联系电话 |
| `zbrdh` | `character varying(32)` | 主办人电话 |
| `qtshrs` | `integer` | 其他受害人数 |
| `jsdwmc` | `character varying(200)` | 接收单位名称 |
| `ysdwmc` | `character varying(200)` | 移送单位名称 |
| `ysrxm` | `character varying(64)` | 移送人姓名 |
| `jsrbh` | `character varying(6)` | 接收人编号 |
| `jsrxm` | `character varying(64)` | 接收人姓名 |
| `ajysjsdwlxdh` | `character varying(32)` | 案件移送接收单位联系电话 |
| `zsfjajbz` | `character varying(1)` | 直属分局案件标志 |
| `glajbh` | `character varying(20)` | 关联案件编号 |
| `wbjsdwbh` | `character varying(200)` | 外部接收单位名称 |
| `wbjsrbh` | `character varying(64)` | 外部接收人姓名 |
| `fasjddm` | `character varying(1)` | 发案时间段代码 |
| `ajsjgjdqdm` | `character varying(3)` | 案件涉及国家地区代码 |
| `ajnwgjbz` | `character varying(1)` | 案件内外勾结标志 |
| `nwgjdx` | `character varying(400)` | 内外勾结对象 |
| `lascdqrq` | `timestamp(6) without time zone` | 立案审查到期日期 |
| `scrq` | `timestamp(6) without time zone` | 审查日期 |
| `jzajsxdm` | `character varying(21)` | 经侦案件属性代码 |
| `baoandwmc` | `character varying(200)` | 报案单位名称 |
| `badwdz` | `character varying(200)` | 报案单位地址 |
| `badwlxrxm` | `character varying(64)` | 报案单位联系人姓名 |
| `badwlxfs` | `character varying(32)` | 报案单位联系方式 |
| `pasjddm` | `character varying(1)` | 破案时间段代码 |
| `dyabz` | `character varying(1)` | 大要案标志 |
| `ajztc` | `character varying(24)` | 案件主题词 |
| `ajlbmc` | `character varying(200)` | 案件类别名称 |
| `hbpaajbh` | `character varying(2000)` | 合并破案案件编号 |
| `jscabh` | `character varying(46)` | 技术串案编号 |
| `fxcabh` | `character varying(46)` | 分析串案编号 |
| `xgajlbdm` | `character varying(138)` | 相关案件类别代码 |
| `yzb` | `character varying(4000)` | Y坐标 |
| `xzb` | `character varying(4000)` | X坐标 |
| `bzsj` | `timestamp(6) without time zone` | 标注时间 |
| `bzdwbh` | `character varying(12)` | 标注单位编号 |
| `bzrjybh` | `character varying(6)` | 标注人警员编号 |
| `bzrxm` | `character varying(64)` | 标注人姓名 |
| `bzdwmc` | `character varying(200)` | 标注单位名称 |
| `gxsj` | `timestamp(6) without time zone` | 更新时间 |
| `gxrxm` | `character varying(64)` | 更新人姓名 |
| `gxrbh` | `character varying(6)` | 更新人编号 |
| `gxdwmc` | `character varying(200)` | 更新单位名称 |
| `gxdwbh` | `character varying(12)` | 更新单位编号 |
| `ksbl` | `character varying(4)` | 快速办理 |
| `start_dt` | `timestamp(6) without time zone` | 开始日期 |
| `end_dt` | `timestamp(6) without time zone` | 结束日期 |
| `del_flag` | `character varying(1)` | 删除标志 |
| `etl_job` | `character varying(50)` | ETL任务名 |

### `std_evt_dpt_aj_xyrxx`
**描述**: 大平台案件嫌疑人信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `xyrjlbh` | `character varying(23)` | 嫌疑人记录编号 |
| `ajbh` | `character varying(20)` | 案件编号 |
| `rybh` | `character varying(20)` | 人员编号 |
| `bmjbdm` | `character varying(2)` | 保密级别代码 |
| `xzz` | `character varying(200)` | 现住址 |
| `xyrsx` | `character varying(32)` | 嫌疑人属性 |
| `kydm` | `character varying(6)` | 口音代码 |
| `xszkdm` | `character varying(1)` | 现实状况代码 |
| `jkzkdm` | `character varying(1)` | 健康状况代码 |
| `rybsdm` | `character varying(1)` | 人员标识代码 |
| `zayydm` | `character varying(3)` | 作案原因代码 |
| `kyyjdm` | `character varying(2)` | 可疑依据代码 |
| `wfss` | `character varying(4000)` | 违法事实 |
| `zhfsdm` | `character varying(2)` | 抓获方式代码 |
| `zhrq` | `date` | 抓获日期 |
| `zhdq` | `character varying(6)` | 抓获地区 |
| `zhdd` | `character varying(200)` | 抓获地点 |
| `zhdwbh` | `character varying(12)` | 抓获单位编号 |
| `zhdwmc` | `character varying(200)` | 抓获单位名称 |
| `zhr` | `character varying(200)` | 抓获人 |
| `jwzhdw` | `character varying(4000)` | 局外抓获单位 |
| `ras` | `character varying(2)` | RAS |
| `bzxx` | `character varying(800)` | 备注信息 |
| `djsj` | `timestamp(6) without time zone` | 登记时间 |
| `djrbh` | `character varying(6)` | 登记人编号 |
| `djrxm` | `character varying(64)` | 登记人姓名 |
| `djdwbh` | `character varying(12)` | 登记单位编号 |
| `djdwmc` | `character varying(200)` | 登记单位名称 |
| `xgsj` | `timestamp(6) without time zone` | 修改时间 |
| `xgrbh` | `character varying(6)` | 修改人编号 |
| `xgrxm` | `character varying(64)` | 修改人姓名 |
| `xgdwbh` | `character varying(12)` | 修改单位编号 |
| `xgdwmc` | `character varying(200)` | 修改单位名称 |
| `zhdydm` | `character varying(1)` | 抓获地域代码 |
| `wffzjl` | `character varying(4000)` | 违法犯罪经历 |
| `ztxsdm` | `character varying(2)` | 在逃形式代码 |
| `zaitaorq` | `date` | 在逃日期 |
| `ztrybh` | `character varying(23)` | 在逃人员编号 |
| `zajbh` | `character varying(20)` | 转案件编号 |
| `xyrzhxsdm` | `character varying(1)` | 嫌疑人组合形式代码 |
| `xyrztdm` | `character varying(2)` | 嫌疑人状态代码 |
| `start_dt` | `date` | 开始日期 |
| `end_dt` | `date` | 结束日期 |
| `del_flag` | `character varying(1)` | 删除标志 |
| `etl_job` | `character varying(50)` | ETL任务名 |

### `std_evt_dpt_jcj_cjxx`
**描述**: 大平台处警信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `cjbh` | `character varying(30)` | 处警编号 |
| `jjbh` | `character varying(30)` | 接警编号 |
| `jjdbh` | `character varying(60)` | 接警单编号 |
| `pjdbh` | `character varying(60)` | 派警单编号 |
| `fklyh` | `character varying(28)` | 反馈录音号 |
| `cjlbdm` | `character varying(6)` | 处警类别代码 |
| `cjsj` | `timestamp(6) without time zone` | 处警时间 |
| `ddxcsj` | `timestamp(6) without time zone` | 到达现场时间 |
| `cjxzqhbh` | `character varying(6)` | 出警行政区划编号 |
| `cjjlx` | `character varying(24)` | 出警街路巷 |
| `mlph` | `character varying(40)` | 门楼牌号 |
| `mphzdm` | `character varying(1)` | 门牌后缀代码 |
| `xiangzhi` | `character varying(120)` | 详址 |
| `sfcsdm` | `character varying(3)` | 事发场所代码 |
| `fsyydm` | `character varying(4)` | 发生原因代码 |
| `tqqkdm` | `character varying(1)` | 天气情况代码 |
| `jqsx` | `character varying(32)` | 警情属性 |
| `cjrbh` | `character varying(68)` | 处警人编号 |
| `cjrxm` | `character varying(200)` | 处警人姓名 |
| `cjrlxfs` | `character varying(60)` | 处警人联系方式 |
| `sfxqdm` | `character varying(1)` | 事发星期代码 |
| `sfsjsx` | `timestamp(6) without time zone` | 事发时间上限 |
| `sfsjxx` | `timestamp(6) without time zone` | 事发时间下限 |
| `cljgnr` | `character varying(6000)` | 处理结果内容 |
| `bccljg` | `character varying(1000)` | 补充处理结果 |
| `ssxxqk` | `character varying(1200)` | 损失详细情况 |
| `cjfksj` | `timestamp(6) without time zone` | 处警反馈时间 |
| `spsj` | `timestamp(6) without time zone` | 审批时间 |
| `zbldbh` | `character varying(6)` | 值班领导编号 |
| `zbldxm` | `character varying(64)` | 值班领导姓名 |
| `ldclsj` | `timestamp(6) without time zone` | 领导处理时间 |
| `cjjgdm` | `character varying(2)` | 处警结果代码 |
| `cjysjsdw` | `character varying(200)` | 处警移送接收单位 |
| `cjysjsr` | `character varying(60)` | 处警移送接收人 |
| `cjysjssj` | `timestamp(6) without time zone` | 处警移送接收时间 |
| `cdjl` | `integer` | 出动警力 |
| `cdjdc` | `integer` | 出动机动车 |
| `cdcz` | `integer` | 出动船只 |
| `jjfns` | `integer` | 解救妇女数 |
| `jjets` | `integer` | 解救儿童数 |
| `jjrzs` | `integer` | 解救人质数 |
| `jzqz` | `integer` | 救助群众 |
| `jzsy` | `integer` | 救助伤员 |
| `rysss` | `integer` | 人员受伤数 |
| `rysws` | `integer` | 人员死亡数 |
| `jxscrs` | `integer` | 继续审查人数 |
| `phxxaj` | `integer` | 破获现行案件 |
| `phxsaj` | `integer` | 破获刑事案件 |
| `phzaaj` | `integer` | 破获治安案件 |
| `tprf` | `integer` | 逃跑人犯 |
| `zhzacy` | `integer` | 抓获作案成员 |
| `zjjjss` | `numeric(10,2)` | 直接经济损失 |
| `wanhuisunshi` | `numeric(10,2)` | 挽回损失 |
| `ajslr` | `character varying(26)` | 案件受理人 |
| `ajsldwbh` | `character varying(12)` | 案件受理单位编号 |
| `glajbh` | `character varying(23)` | 关联案件编号 |
| `glajztdm` | `character varying(2)` | 关联案件状态代码 |
| `jjxzb` | `numeric(14,8)` | 接警X坐标 |
| `jjyzb` | `numeric(14,8)` | 接警Y坐标 |
| `djdwbh` | `character varying(12)` | 登记单位编号 |
| `djrbh` | `character varying(6)` | 登记人编号 |
| `djsj` | `timestamp(6) without time zone` | 登记时间 |
| `xgrbh` | `character varying(6)` | 修改人编号 |
| `xgsj` | `timestamp(6) without time zone` | 修改时间 |
| `xgdwbh` | `character varying(12)` | 修改单位编号 |
| `djrxm` | `character varying(64)` | 登记人姓名 |
| `djdwmc` | `character varying(200)` | 登记单位名称 |
| `xgrxm` | `character varying(64)` | 修改人姓名 |
| `xgdwmc` | `character varying(200)` | 修改单位名称 |
| `cjdwbh` | `character varying(12)` | 处警单位编号 |
| `cjdwmc` | `character varying(200)` | 处警单位名称 |
| `cjxxdd` | `character varying(200)` | 处警详细地点 |
| `zblddwbh` | `character varying(12)` | 值班领导单位编号 |
| `zblddwmc` | `character varying(200)` | 值班领导单位名称 |
| `spxgsj` | `timestamp(6) without time zone` | 审批修改时间 |
| `yzb` | `character varying(4000)` | Y坐标 |
| `xzb` | `character varying(4000)` | X坐标 |
| `bzsj` | `timestamp(6) without time zone` | 标注时间 |
| `bzdwbh` | `character varying(12)` | 标注单位编号 |
| `baozhengrenxm` | `character varying(64)` | 保证人姓名 |
| `bzdwmc` | `character varying(200)` | 标注单位名称 |
| `gxsj` | `timestamp(6) without time zone` | 更新时间 |
| `gxrxm` | `character varying(64)` | 更新人姓名 |
| `gxrbh` | `character varying(6)` | 更新人编号 |
| `gxdwmc` | `character varying(200)` | 更新单位名称 |
| `gxdwbh` | `character varying(12)` | 更新单位编号 |
| `bzrbh` | `character varying(6)` | 标注人编号 |
| `start_dt` | `date` | 开始日期 |
| `end_dt` | `date` | 结束日期 |
| `del_flag` | `character varying(1)` | 删除标志 |
| `etl_job` | `character varying(50)` | ETL任务名 |

### `std_evt_dpt_jcj_jjxx`
**描述**: 大平台接警信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `jjbh` | `character varying(30)` | 接警编号 |
| `jjdbh` | `character varying(60)` | 接警单编号 |
| `pjdbh` | `character varying(60)` | 派警单编号 |
| `gljjdbh` | `character varying(60)` | 关联接警单编号 |
| `jjlybh` | `character varying(28)` | 接警录音编号 |
| `pjlybh` | `character varying(28)` | 派警录音编号 |
| `ldgbh` | `character varying(40)` | 路灯杆编号 |
| `jjyxm` | `character varying(64)` | 接警员姓名 |
| `pjrxm` | `character varying(64)` | 派警人姓名 |
| `jqlhlbdm` | `character varying(2)` | 警情来话类别代码 |
| `bjsj` | `timestamp(6) without time zone` | 报警时间 |
| `bjdhhm` | `character varying(32)` | 报警电话号码 |
| `bjdhyhxx` | `character varying(400)` | 报警电话用户信息 |
| `bjdhyhdz` | `character varying(400)` | 报警电话用户地址 |
| `thsc` | `bigint` | 通话时长 |
| `bjrxm` | `character varying(64)` | 报警人姓名 |
| `bjrxbdm` | `character varying(1)` | 报警人性别代码 |
| `bjrlxdh` | `character varying(100)` | 报警人联系电话 |
| `jqbjfsdm` | `character varying(2)` | 警情报警方式代码 |
| `jqlbdm` | `character varying(6)` | 警情类别代码 |
| `sfdz` | `character varying(400)` | 事发地址 |
| `bjnr` | `character varying(4000)` | 报警内容 |
| `bcnr` | `character varying(800)` | 补充内容 |
| `sjcph` | `character varying(200)` | 涉警车牌号 |
| `sjcllxdm` | `character varying(4)` | 涉警车辆类型代码 |
| `syqxsm` | `character varying(200)` | 伤员去向说明 |
| `clqxsm` | `character varying(200)` | 车辆去向说明 |
| `hzdjdm` | `character varying(4)` | 火灾等级代码 |
| `zddwbz` | `character varying(1)` | 重点单位标志 |
| `zddwbh` | `character varying(22)` | 重点单位编号 |
| `jqjzlbdm` | `character varying(2)` | 警情建筑类别代码 |
| `jqjzjgdm` | `character varying(2)` | 警情建筑结构代码 |
| `jqqhcsdm` | `character varying(4)` | 警情起火场所代码 |
| `jzwqk` | `character varying(200)` | 建筑物情况 |
| `plqk` | `character varying(200)` | 毗邻情况 |
| `sfbw` | `character varying(200)` | 事发部位 |
| `rswxzmc` | `character varying(200)` | 燃烧物性质名称 |
| `bzxldm` | `character varying(1)` | 爆炸泄露代码 |
| `tydm` | `character varying(1)` | 逃逸代码 |
| `bkrydm` | `character varying(1)` | 被困人员代码 |
| `xzb` | `numeric(14,8)` | X坐标 |
| `yzb` | `numeric(14,8)` | Y坐标 |
| `zxxscldm` | `character varying(1)` | 自行协商处理代码 |
| `bjtdyysm` | `character varying(800)` | 报警退单原因说明 |
| `cjdpjsj` | `timestamp(6) without time zone` | 处警单派警时间 |
| `cjyj` | `character varying(4000)` | 处警意见 |
| `ejjjdwddsj` | `timestamp(6) without time zone` | 二级接警单位到达时间 |
| `ejjjdwjssj` | `timestamp(6) without time zone` | 二级接警单位接收时间 |
| `ejjjdwxfsj` | `timestamp(6) without time zone` | 二级接警单位下发时间 |
| `ejjjdwjsrbh` | `character varying(6)` | 二级接警单位接收人编号 |
| `ejjjdwjsrxm` | `character varying(64)` | 二级接警单位接收人姓名 |
| `ejjjdwbh` | `character varying(12)` | 二级接警单位编号 |
| `ejjjdwmc` | `character varying(200)` | 二级接警单位名称 |
| `sjjjdwddsj` | `timestamp(6) without time zone` | 三级接警单位到达时间 |
| `sjjjdwjssj` | `timestamp(6) without time zone` | 三级接警单位接收时间 |
| `sjjjdwjsrbh` | `character varying(6)` | 三级接警单位接收人编号 |
| `sjjjdwjsrxm` | `character varying(64)` | 三级接警单位接收人姓名 |
| `sjjjdwbh` | `character varying(12)` | 三级接警单位编号 |
| `sjjjdwmc` | `character varying(200)` | 三级接警单位名称 |
| `cjbsdm` | `character varying(1)` | 处警标识代码 |
| `djdwbh` | `character varying(12)` | 登记单位编号 |
| `djrbh` | `character varying(6)` | 登记人编号 |
| `djsj` | `timestamp(6) without time zone` | 登记时间 |
| `xgrbh` | `character varying(6)` | 修改人编号 |
| `xgsj` | `timestamp(6) without time zone` | 修改时间 |
| `xgdwbh` | `character varying(12)` | 修改单位编号 |
| `djrxm` | `character varying(64)` | 登记人姓名 |
| `djdwmc` | `character varying(200)` | 登记单位名称 |
| `xgrxm` | `character varying(64)` | 修改人姓名 |
| `xgdwmc` | `character varying(200)` | 修改单位名称 |
| `jjsj` | `timestamp(6) without time zone` | 接警时间 |
| `jjdwbh` | `character varying(12)` | 接警单位编号 |
| `jjdwmc` | `character varying(200)` | 接警单位名称 |
| `jjrbh` | `character varying(6)` | 接警人编号 |
| `jjrxm` | `character varying(64)` | 接警人姓名 |
| `jjyjdwmc` | `character varying(200)` | 接警移交单位名称 |
| `jjyjsj` | `timestamp(6) without time zone` | 接警移交时间 |
| `jjyjsm` | `character varying(800)` | 接警移交说明 |
| `jjyjrxm` | `character varying(64)` | 接警移交人姓名 |
| `jjxzqhbh` | `character varying(6)` | 接警行政区划编号 |
| `jjgxdwbh` | `character varying(12)` | 接警管辖单位编号 |
| `fkyqdm` | `character varying(1)` | 反馈要求代码 |
| `dxfsdm` | `character varying(1)` | 短信发送代码 |
| `jjdxnr` | `character varying(4000)` | 交警短信内容 |
| `jjdxfsrq` | `date` | 交警短信发送日期 |
| `sbrq` | `date` | 上报日期 |
| `sbnr` | `character varying(4000)` | 上报内容 |
| `cdclbh` | `character varying(800)` | 出动车辆编号 |
| `jjlxdm` | `character varying(1)` | 接警类型代码 |
| `wxwzdm` | `character varying(1)` | 危险物质代码 |
| `zdyjrbh` | `character varying(60)` | 转递移交人编号 |
| `zdyjdwbh` | `character varying(200)` | 转递移交单位编号 |
| `zdyjsj` | `timestamp(6) without time zone` | 转递移交时间 |
| `zdyjsm` | `character varying(800)` | 转递移交说明 |
| `strksj` | `timestamp(6) without time zone` | 省厅入库时间 |
| `stxgsj` | `timestamp(6) without time zone` | 省厅修改时间 |
| `bddhbz` | `character varying(1)` | 拨打电话标志 |
| `pjbz` | `character varying(1)` | 派警标志 |
| `fkbz` | `character varying(1)` | 反馈标志 |
| `start_dt` | `date` | 开始日期 |
| `end_dt` | `date` | 结束日期 |
| `del_flag` | `character varying(1)` | 删除标志 |
| `etl_job` | `character varying(50)` | ETL任务名 |

### `std_evt_qb_zdry_sjlsbk`
**描述**: 临控人员表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `lkzljb` | `character varying(1024)` | 临控指令级别 |
| `sqrsfzh` | `character varying(1024)` | 申请人身份证号 |
| `sqrxm` | `character varying(1024)` | 申请人姓名 |
| `sqrlxdh` | `character varying(1024)` | 申请人联系电话 |
| `sqdwmc` | `character varying(1024)` | 申请单位名称 |
| `sqdwdm` | `character varying(1024)` | 申请单位代码 |
| `sqsj` | `character varying(1024)` | 申请时间 |
| `bkqssj` | `character varying(1024)` | 布控起始时间 |
| `bkjzsj` | `character varying(1024)` | 布控截止时间 |
| `bbkrzjlxdm` | `character varying(1024)` | 被布控人证件类型代码 |
| `bbkrzjhm` | `character varying(1024)` | 被布控人证件号码 |
| `bbkrxm` | `character varying(1024)` | 被布控人姓名 |
| `bbkrxbdm` | `character varying(1024)` | 被布控人性别代码 |
| `bbkrcsrq` | `character varying(1024)` | 被布控人出生日期 |
| `bbkrqttzxx` | `character varying(10240)` | 被布控人其他特征信息 |
| `rksj` | `character varying(1024)` | 入库时间 |
| `bkrybh` | `character varying(1024)` | 布控人员编号 |
| `bbkrlxdh` | `character varying(1024)` | 被布控人联系电话 |
| `bbkrqqhm` | `character varying(1024)` | 被布控人qq号码 |
| `bbkrtxrcxx` | `character varying(10240)` |  被布控人同行人车信息 |
| `ckztbs` | `character varying(1024)` | 撤控状态标识 |
| `lsbkssbs` | `character varying(1024)` | 临时布控所属标识 |
| `lkzllx` | `character varying(1024)` | 临控指令类型 |
| `lkdllx` | `character varying(1024)` | 临控大类类型 |
| `lkczcs` | `character varying(1024)` | 临控处置措施 |
| `lkczxl` | `character varying(1024)` | 临控处置细类 |
| `czcsyq` | `character varying(10240)` | 处置措施要求 |
| `lkzlbh` | `character varying(1024)` | 临控指令编号 |
| `ckyy` | `text` | 撤控原因 |
| `chekongsj` | `character varying(1024)` | 撤控时间 |
| `zfyj` | `text` | 执法依据 |
| `bxcksy` | `text` | 布续撤控事由 |
| `glajbh` | `character varying(1024)` | 关联案件编号 |
| `bklxdm` | `character varying(1024)` | 布控类型代码 |
| `tsfw` | `character varying(1024)` | 推送范围 |
| `lkdxlx` | `character varying(1024)` | 临控对象类型 |
| `gkdwmc` | `character varying(1024)` | 管控单位名称 |
| `gkdwdm` | `character varying(1024)` | 管控单位代码 |
| `lincezt` | `character varying(1024)` | 临测专题 |
| `rxsfbdbs` | `character varying(1024)` | 人像是否对比标识 |
| `jslx` | `character varying(1024)` | 接收类型 |
| `etl_dt` | `character varying(1024)` | etl日期 |
| `etl_job` | `character varying(1024)` | etl任务名 |
| `create_time` | `bigint` | 写入时间 |

### `std_evt_stsjgl_t_xz_ztry`
**描述**: 在逃人员

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `ztrybh` | `character varying(100)` |   |
| `ztrylxdm` | `character varying(100)` |   |
| `asjbh` | `character varying(100)` |   |
| `lasj` | `character varying(100)` |   |
| `ladw_gajgjgdm` | `character varying(100)` |   |
| `ladw_gajgmc` | `character varying(200)` |   |
| `ajlbdm` | `character varying(180)` |   |
| `jyaq` | `character varying(5000)` |   |
| `tjlbh` | `character varying(900)` |   |
| `tjjbdm` | `character varying(100)` |   |
| `bdb_pdbz` | `character varying(100)` |   |
| `ztjj` | `character varying(100)` |   |
| `tpsj` | `character varying(100)` |   |
| `jnwqxdm` | `character varying(100)` |   |
| `rycjqryj` | `character varying(1000)` |   |
| `tpfx_jyqk` | `character varying(100)` |   |
| `zjcjsj` | `character varying(100)` |   |
| `bik_kssj` | `character varying(100)` |   |
| `bik_jssj` | `character varying(100)` |   |
| `hstbhm` | `character varying(100)` |   |
| `hstbdqrq` | `character varying(100)` |   |
| `fzxyrdaztdm` | `character varying(100)` |   |
| `ssjzrmby` | `character varying(100)` |   |
| `whjz` | `character varying(100)` |   |
| `xm` | `character varying(100)` |   |
| `cym` | `character varying(100)` |   |
| `bmch` | `character varying(100)` |   |
| `cyzjdm` | `character varying(100)` |   |
| `zjhm` | `character varying(100)` |   |
| `csrq` | `character varying(100)` |   |
| `xbdm` | `character varying(100)` |   |
| `gjdm` | `character varying(100)` |   |
| `jgssxbh` | `character varying(100)` |   |
| `mzdm` | `character varying(100)` |   |
| `hjdz_xzqhbh` | `character varying(100)` |   |
| `hjdz_dzmc` | `character varying(300)` |   |
| `xzz_xzqhbh` | `character varying(100)` |   |
| `xzz_dzmc` | `character varying(300)` |   |
| `sgxx` | `character varying(100)` |   |
| `sgsx` | `character varying(100)` |   |
| `tmtzms` | `character varying(400)` |   |
| `tbbjms` | `character varying(400)` |   |
| `zylbdm` | `character varying(100)` |   |
| `szzwbh` | `character varying(100)` |   |
| `bz` | `character varying(1000)` |   |
| `swsj` | `character varying(100)` |   |
| `ztjjdx_jyqk` | `character varying(1000)` |   |
| `zhfzxyr_pdbz` | `character varying(100)` |   |
| `zhrq` | `character varying(100)` |   |
| `zhdd_xzqhbh` | `character varying(100)` |   |
| `zhdd_dzmc` | `character varying(300)` |   |
| `zhdw_gajgjgbh` | `character varying(100)` |   |
| `zhdw_gajgmc` | `character varying(120)` |   |
| `jwzbxzdw_dwmc` | `character varying(200)` |   |
| `zhfsdm` | `character varying(100)` |   |
| `cxdw_gajgjgbh` | `character varying(100)` |   |
| `cxdw_gajgmc` | `character varying(120)` |   |
| `cxsj` | `character varying(100)` |   |
| `djspsftg_pdbz` | `character varying(100)` |   |
| `djspyj_jyqk` | `character varying(2000)` |   |
| `djspdw_gajgjgbh` | `character varying(100)` |   |
| `djspdw_gajgmc` | `character varying(120)` |   |
| `djspr_xm` | `character varying(100)` |   |
| `djspr_gmsfhm` | `character varying(100)` |   |
| `djspr_lxdh` | `character varying(100)` |   |
| `djsp_spsj` | `character varying(100)` |   |
| `cxspsftg_pdbz` | `character varying(100)` |   |
| `cxspyj_jyqk` | `character varying(2000)` |   |
| `cxspdw_gajgjgbh` | `character varying(100)` |   |
| `cxspdw_gajgmc` | `character varying(120)` |   |
| `cxspr_xm` | `character varying(100)` |   |
| `cxspr_gmsfhm` | `character varying(100)` |   |
| `cxspr_lxdh` | `character varying(100)` |   |
| `cxsp_spsj` | `character varying(100)` |   |
| `xxsc_pdbz` | `character varying(100)` |   |
| `xxdjdw_gajgjgbh` | `character varying(100)` |   |
| `xxdjdw_gajgmc` | `character varying(300)` |   |
| `xxdjry_xm` | `character varying(100)` |   |
| `xxdjry_gmsfhm` | `character varying(100)` |   |
| `xxdjry_lxdh` | `character varying(100)` |   |
| `djsj` | `character varying(100)` |   |
| `xxczdw_gajgjgbh` | `character varying(100)` |   |
| `xxczdw_gajgmc` | `character varying(300)` |   |
| `xxczry_xm` | `character varying(100)` |   |
| `xxczry_gmsfhm` | `character varying(100)` |   |
| `gxsj` | `character varying(100)` |   |
| `xxlyms` | `character varying(200)` |   |
| `xxrsksj_rqsj` | `character varying(100)` |   |
| `xxrbksj_rqsj` | `character varying(100)` |   |
| `ywztdm` | `character varying(100)` |   |
| `ryztdm` | `character varying(100)` |   |
| `yjmm` | `character varying(100)` |   |
| `yjbz` | `character varying(100)` |   |
| `nlsx` | `character varying(100)` |   |
| `nlxx` | `character varying(100)` |   |
| `spwtgyy` | `character varying(400)` |   |
| `zbdw_gajgjgbh` | `character varying(100)` |   |
| `zbdw_gajgmc` | `character varying(120)` |   |
| `zbr_xm` | `character varying(100)` |   |
| `zbr_gmsfhm` | `character varying(100)` |   |
| `zbr_lxdh` | `character varying(400)` |   |
| `ztry_dnabh` | `character varying(100)` |   |
| `ztry_glxxzjbh` | `character varying(100)` |   |
| `sfcxtjl_pdbz` | `character varying(100)` |   |
| `ladwfldm` | `character varying(100)` |   |
| `zhdwfldm` | `character varying(100)` |   |
| `asjswry_rs` | `character varying(100)` |   |
| `xzdwfldm` | `character varying(100)` |   |
| `cxrxm` | `character varying(100)` |   |
| `zhdd_xzqhdm_dmbcms` | `character varying(200)` |   |
| `zhdwfldm_dmbcms` | `character varying(200)` |   |
| `xzdwfldm_dmbcms` | `character varying(200)` |   |
| `xxzjbh` | `character varying(100)` |   |
| `ryzt_x` | `character varying(100)` |   |
| `ywzt_x` | `character varying(100)` |   |
| `sqxgbh` | `character varying(100)` |   |
| `sqxgywztdm` | `character varying(100)` |   |
| `zbdwfldm` | `character varying(100)` |   |
| `ztsprxm` | `character varying(100)` |   |
| `ky` | `character varying(100)` |   |
| `zbdw_lxdh` | `character varying(100)` |   |
| `scsy` | `character varying(100)` |   |
| `cxspr` | `character varying(100)` |   |
| `cxxgsj` | `character varying(100)` |   |
| `cxyrdw_pdbz` | `character varying(100)` |   |
| `ztxgsj` | `character varying(100)` |   |
| `dbjb` | `character varying(100)` |   |
| `hjdszd_gajgjgbh` | `character varying(100)` |   |
| `strksj` | `character varying(100)` |   |
| `stxgsj` | `character varying(100)` |   |
| `start_dt` | `character varying(100)` |   |
| `end_dt` | `character varying(100)` |   |
| `del_flag` | `character varying(100)` |   |
| `etl_job` | `character varying(100)` |   |

### `std_god_pck_zapc_wpxx`
**描述**: 盘查物品信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `pcwpgzqkbh` | `character varying(40)` | 盘查物品工作情况编号 |
| `bpcwprybh` | `character varying(40)` | 盘查物品人员编号 |
| `bpcwpajbh` | `character varying(40)` | 盘查物品案件编号 |
| `bpcwplxdm` | `character varying(5)` | 被盘查物品类型代码 |
| `bpcwpmc` | `character varying(100)` | 被盘查物品名称 |
| `bpcwptz` | `character varying(160)` | 被盘查物品特征 |
| `bpcwpsl` | `integer` | 被盘查物品数量 |
| `bpcwpsldw` | `character varying(12)` | 被盘查物品数量单位 |
| `bpcwpjz` | `character varying(800)` | 被盘查物品物品价值 |
| `bpcwpys` | `character varying(10)` | 被盘查物品颜色 |
| `bpcwpcp` | `character varying(200)` | 被盘查物品厂牌 |
| `bpcwpxh` | `character varying(40)` | 被盘查物品型号 |
| `bpcwpssdw` | `character varying(200)` | 被盘查物品所属单位 |
| `bpcwpssdwdm` | `character varying(40)` | 被盘查物品所属单位代码 |
| `qtxgwp` | `character varying(800)` | 其他相关物品 |
| `bpcwpbz` | `character varying(600)` | 被盘查物品备注 |
| `clxh` | `character varying(100)` | 车辆型号 |
| `clhpzldm` | `character varying(2)` | 车辆号牌种类代码 |
| `bpcwpbhy` | `character varying(80)` | 被盘查物品编号一 |
| `bpcwpbhe` | `character varying(80)` | 被盘查物品编号二 |
| `bpcwpbhs` | `character varying(80)` | 被盘查物品编号三 |
| `bpcwpbhsi` | `character varying(80)` | 被盘查物品编号四 |
| `bpcwpbhw` | `character varying(80)` | 被盘查物品编号五 |
| `bpcwppcsj` | `timestamp(6) without time zone` | 被盘查物品盘查时间 |
| `bpcwppcdd` | `character varying(200)` | 被盘查物品盘查地点 |
| `pcwpyy` | `character varying(2)` | 盘查物品原因 |
| `bpcwppcdw` | `character varying(24)` | 被盘查物品盘查单位 |
| `bpcwpdjsj` | `timestamp(6) without time zone` | 被盘查物品登记时间 |
| `bpcwpdjr` | `character varying(20)` | 被盘查物品登记人 |
| `bpcwpdjdw` | `character varying(24)` | 被盘查物品登记单位 |
| `bpcwpcljgdm` | `character varying(2)` | 被盘查物品处理结果代码 |
| `bpcwpclqk` | `character varying(800)` | 被盘查物品处理情况 |
| `bpcwpxgsj` | `timestamp(6) without time zone` | 被盘查物品修改时间 |
| `bpcwpxgr` | `character varying(20)` | 被盘查物品修改人 |
| `bpcwpxgdw` | `character varying(24)` | 物品盘查修改单位 |
| `bpcwplbdm` | `character varying(1)` | 被盘查物品类别代码 |
| `bpcwpglbh` | `character varying(40)` | 盘查物品关联编号 |
| `clmdd` | `character varying(100)` | 被盘查车辆目的地 |
| `clyt` | `character varying(4)` | 车辆用途 |
| `clysdm` | `character varying(1)` | 车辆颜色代码 |
| `pcdwmc` | `character varying(200)` | 盘查单位名称 |
| `djrxm` | `character varying(60)` | 登记人姓名 |
| `djdwmc` | `character varying(200)` | 登记单位名称 |
| `xgrxm` | `character varying(60)` | 修改人姓名 |
| `xgdwmc` | `character varying(200)` | 修改单位名称 |
| `jdcjccfx` | `character varying(2)` | 机动车进出城方向 |
| `bpcwppcr` | `character varying(20)` | 被盘查物品盘查人 |
| `bpcwppcrxm` | `character varying(60)` | 被盘查物品盘查人姓名 |
| `clpp` | `character varying(64)` | 车辆品牌 |
| `clsyr` | `character varying(256)` | 车辆所有人 |
| `clsyrsfzmhm` | `character varying(44)` | 车辆所有人身份证明号码 |
| `bpcwpyjdw` | `character varying(24)` | 被盘查物品移交单位 |
| `bpcwpyjdwmc` | `character varying(200)` | 被盘查物品移交单位名称 |
| `bpcwpyjyy` | `character varying(16)` | 被盘查物品移交原因 |
| `shangchuansj` | `timestamp(6) without time zone` | 上传时间 |
| `zpsl` | `integer` | 照片数量 |
| `gzqkbh` | `character varying(60)` | 工作情况编号 |
| `start_dt` | `date` | 开始日期 |
| `end_dt` | `date` | 结束日期 |
| `del_flag` | `character varying(1)` | 删除标志 |
| `etl_job` | `character varying(50)` | ETL任务名 |

### `std_per_dpt_rs_ryxxb`
**描述**: 大平台入所人员信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `chsj` | `timestamp(6) without time zone` | 查获时间 |
| `rsclqkdm` | `character varying(2)` | 入所处理情况代码 |
| `djsj` | `timestamp(6) without time zone` | 登记时间 |
| `djrbh` | `character varying(6)` | 登记人编号 |
| `djrxm` | `character varying(64)` | 登记人姓名 |
| `djdwbh` | `character varying(12)` | 登记单位编号 |
| `djdwmc` | `character varying(200)` | 登记单位名称 |
| `xgsj` | `timestamp(6) without time zone` | 修改时间 |
| `xgrbh` | `character varying(6)` | 修改人编号 |
| `xgrxm` | `character varying(64)` | 修改人姓名 |
| `xgdwbh` | `character varying(12)` | 修改单位编号 |
| `xgdwmc` | `character varying(200)` | 修改单位名称 |
| `glbh` | `character varying(23)` | 关联编号 |
| `ajbh` | `character varying(20)` | 案件编号 |
| `ljd` | `character varying(400)` | 落脚地 |
| `zwcjbs` | `character varying(46)` | 指纹采集标识 |
| `xdbdsj` | `timestamp(6) without time zone` | 吸毒对比时间 |
| `jsy` | `character varying(2)` | 驾驶员 |
| `bdbsdm` | `character varying(1)` | 比对标识代码 |
| `jsybdsj` | `timestamp(6) without time zone` | 驾驶员对比时间 |
| `start_dt` | `date` | 开始日期 |
| `end_dt` | `date` | 结束日期 |
| `del_flag` | `character varying(1)` | 删除标志 |
| `etl_job` | `character varying(50)` | ETL任务名 |
| `jlbh` | `character varying(23)` | 记录编号 |
| `rybh` | `character varying(20)` | 人员编号 |
| `rsdrfsdm` | `character varying(2)` | 入所带入方式代码 |
| `shenchayuanyin` | `character varying(400)` | 审查原因 |
| `daorusj` | `timestamp(6) without time zone` | 带入时间 |
| `rssxfldm` | `character varying(1)` | 入所涉嫌分类代码 |
| `ajlbdm` | `character varying(6)` | 案件类别代码 |
| `clmjbh` | `character varying(6)` | 处理民警编号 |
| `clmjxm` | `character varying(60)` | 处理民警姓名 |
| `chdw` | `character varying(20)` | 查获单位 |
| `chdwmc` | `character varying(200)` | 查获单位名称 |

### `std_per_pck_zapc_ryxx`
**描述**: 盘查人员信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `rybdfsdm` | `character varying(2)` | 人员比对方式代码 |
| `rybdjgdm` | `character varying(2)` | 人员比对结果代码 |
| `pcdwbh` | `character varying(12)` | 盘查单位编号 |
| `ryyjdw` | `character varying(24)` | 人员移交单位 |
| `djrbh` | `character varying(20)` | 登记人编号 |
| `djsj` | `timestamp(6) without time zone` | 登记时间 |
| `djdwbh` | `character varying(12)` | 登记单位编号 |
| `xgrbh` | `character varying(20)` | 修改人编号 |
| `xgsj` | `timestamp(6) without time zone` | 修改时间 |
| `xgdwbh` | `character varying(12)` | 修改单位编号 |
| `rytz` | `character varying(400)` | 人员特征 |
| `wpbh` | `character varying(40)` | 物品编号 |
| `jccfx` | `character varying(2)` | 进出城方向 |
| `pcdwmc` | `character varying(200)` | 盘查单位名称 |
| `yjdwmc` | `character varying(200)` | 移交单位名称 |
| `djdwmc` | `character varying(200)` | 登记单位名称 |
| `djrxm` | `character varying(64)` | 登记人姓名 |
| `xgdwmc` | `character varying(200)` | 修改单位名称 |
| `xgrxm` | `character varying(100)` | 修改人姓名 |
| `xzz` | `character varying(400)` | 现住址 |
| `pcrbh` | `character varying(20)` | 盘查人编号 |
| `pcrxm` | `character varying(64)` | 盘查人姓名 |
| `gltxrybh` | `character varying(40)` | 关联同行人员编号 |
| `yjyy` | `character varying(16)` | 移交原因 |
| `bpcrsfz` | `character varying(18)` | 被盘查人身份证 |
| `bpcrxm` | `character varying(64)` | 被盘查人姓名 |
| `bpcrxbdm` | `character varying(1)` | 被盘查人性别代码 |
| `bpcrfwcs` | `character varying(160)` | 被盘查人服务处所 |
| `shangchuansj` | `timestamp(6) without time zone` | 上传时间 |
| `zpsl` | `integer` | 照片数量 |
| `start_dt` | `date` | 开始日期 |
| `end_dt` | `date` | 结束日期 |
| `del_flag` | `character varying(1)` | 删除标志 |
| `etl_job` | `character varying(50)` | ETL任务名 |
| `pcrybh` | `character varying(23)` | 盘查人员编号 |
| `gzbh` | `character varying(23)` | 工作编号 |
| `guanlirybh` | `character varying(40)` | 管理人员编号 |
| `ajbh` | `character varying(40)` | 案件编号 |
| `jkrybh` | `character varying(40)` | 缉控人员编号 |
| `qtlxfs` | `character varying(80)` | 其他联系方式 |
| `rycljgdm` | `character varying(2)` | 人员处理结果代码 |
| `ryclqk` | `character varying(400)` | 人员处理情况 |
| `rybz` | `character varying(400)` | 人员备注 |
| `rypcyydm` | `character varying(2)` | 人员盘查原因代码 |
| `rypcdd` | `character varying(200)` | 人员盘查地点 |
| `rypcsj` | `timestamp(6) without time zone` | 人员盘查时间 |

### `std_per_qb_t_bu_zdry`
**描述**: 部七类人员源数据

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `csrq` | `character varying(50)` | 出生日期 yyyy-MM-dd HH:mm:ss |
| `zdryxl` | `character varying(100)` | 重点人员细类 |
| `mzdm` | `character varying(10)` | 民族代码 |
| `xmpy` | `character varying(100)` | 姓名拼音 |
| `xzdpcsbh` | `character varying(100)` | 现住地派出所编号 |
| `hjdpcsbh` | `character varying(100)` | 户籍地派出所编号 |
| `zdrylbbjdm` | `character varying(100)` | 重点人员类别标记代码 |
| `xbdm` | `character varying(100)` | 性别代码 |
| `zjlasj` | `character varying(50)` | 最近立案时间  yyyy-MM-dd HH:mm:ss |
| `jlcxsj` | `character varying(50)` | 记录撤销时间  yyyy-MM-dd HH:mm:ss |
| `hjdxz` | `character varying(200)` | 户籍地详址 |
| `ladwmc` | `character varying(100)` | 立案单位名称 |
| `bjzdrybh` | `character varying(100)` | 部级重点人员编号 |
| `ladwjgbh` | `character varying(100)` | 立案单位机构编号  |
| `xzdpcsmc` | `character varying(100)` | 现住地派出所名称 |
| `jlxzsj` | `character varying(50)` | 记录新增时间  yyyy-MM-dd HH:mm:ss |
| `jgqhbh` | `character varying(100)` | 籍贯区划编号 |
| `hjdpcsmc` | `character varying(100)` | 户籍地派出所名称 |
| `gjdm` | `character varying(100)` | 国籍代码 |
| `guanxiadwmc` | `character varying(100)` | 管辖单位名称 |
| `jlbgsj` | `character varying(50)` | 记录变更时间  yyyy-MM-dd HH:mm:ss |
| `hjdqhbh` | `character varying(100)` | 户籍地区划编号 |
| `nrbjzdryksj` | `character varying(50)` | 纳入部级重点人员库时间  yyyy-MM-dd HH:mm:ss |
| `wwxm` | `character varying(100)` | 外文姓名 |
| `end_dt` | `character varying(50)` | 结束日期  yyyy-MM-dd HH:mm:ss |
| `xzdqhbh` | `character varying(100)` | 现住地区划编号 |
| `gxdwjgbh` | `character varying(100)` | 管辖单位机构编号 |
| `xzdxz` | `character varying(100)` | 现住地详址 |
| `yxxbz` | `character varying(100)` | 有效性标志 |
| `start_dt` | `character varying(50)` | 开始日期  yyyy-MM-dd HH:mm:ss |
| `sfzh` | `character varying(100)` | 身份证号 |
| `xm` | `character varying(100)` | 姓名 |
| `qtzjhm` | `character varying(100)` | 其他证件号码 |

### `std_per_zdry_ry_jbxx`
**描述**: 重点人员人员基本信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `rybh` | `character varying` | 人员编号 |
| `gmsfhm` | `character varying` | 公民身份号码 |
| `xm` | `character varying` | 姓名 |
| `xmpy` | `character varying` | 姓名拼音 |
| `cym` | `character varying` | 曾用名 |
| `cympy` | `character varying` | 曾用名拼音 |
| `ywx` | `character varying` | 英文姓 |
| `ywm` | `character varying` | 英文名 |
| `zjzl` | `character varying` | 证件种类 |
| `zjhm` | `character varying` | 证件号码 |
| `bmch` | `character varying` | 别名绰号 |
| `bmchpy` | `character varying` | 别名绰号拼音 |
| `xbdm` | `character varying` | 性别代码 |
| `mzdm` | `character varying` | 民族代码 |
| `csrq` | `timestamp(6) without time zone` | 出生日期 |
| `csztcssj` | `character varying` | 初始状态产生时间 |
| `cszmbh` | `character varying` | 出生证明编号 |
| `csdqdm` | `character varying` | 出生地区代码 |
| `zdrycsqx` | `character varying` | 重点人员出生区县 |
| `csxz` | `character varying` | 出生详址 |
| `jgdq` | `character varying` | 籍贯地区 |
| `jgqx` | `character varying` | 籍贯区县 |
| `jgxz` | `character varying` | 籍贯详址 |
| `zjxydm` | `character varying` | 宗教信仰代码 |
| `zzmmdm` | `character varying` | 政治面貌代码 |
| `whcddm` | `character varying` | 文化程度代码 |
| `hyzkdm` | `character varying` | 婚姻状况代码 |
| `byzkdm` | `character varying` | 兵役状况代码 |
| `sg` | `character varying` | 身高 |
| `xxdm` | `character varying` | 血型代码 |
| `sfdm` | `character varying` | 身份代码 |
| `zhuanchangdm` | `character varying` | 专长代码 |
| `zw` | `character varying` | 职务 |
| `zy` | `character varying` | 职业 |
| `zylb` | `character varying` | 职业类别 |
| `fwcs` | `character varying` | 服务处所 |
| `lxdh` | `character varying` | 联系电话 |
| `zwsp` | `character varying` | 中文水平 |
| `swrq` | `timestamp(6) without time zone` | 死亡日期 |
| `swzmbh` | `character varying` | 死亡证明编号 |
| `zdrygjdq` | `character varying` | 重点人员国家地区 |
| `hjqh` | `character varying` | 户籍区划 |
| `hjzrq` | `character varying` | 户籍责任区 |
| `hjxz` | `character varying` | 户籍详址 |
| `xxjbdm` | `character varying` | 信息级别代码 |
| `rylbdm` | `character varying` | 人员类别代码 |
| `rysx` | `character varying` | 人员属性 |
| `ryzzbh` | `character varying` | 人员住址编号 |
| `zwbh` | `character varying` | 指纹编号 |
| `dnabh` | `character varying` | DNA编号 |
| `djrjh` | `character varying` | 登记人警号 |
| `djsj` | `timestamp(6) without time zone` | 登记时间 |
| `djdw` | `character varying` | 登记单位 |
| `xzzzrq` | `character varying` | 现住址责任区 |
| `xzzqh` | `character varying` | 现住址区划 |
| `xzzxz` | `character varying` | 现住址详址 |
| `djdwmc` | `character varying` | 登记单位名称 |
| `djrxm` | `character varying` | 登记人姓名 |
| `xgsj` | `timestamp(6) without time zone` | 修改时间 |
| `xgrjh` | `character varying` | 修改人警号 |
| `xgdw` | `character varying` | 修改单位 |
| `xgrxm` | `character varying` | 修改人姓名 |
| `xgdwmc` | `character varying` | 修改单位名称 |
| `hjqhmc` | `character varying` | 户籍区划名称 |
| `xzzqhmc` | `character varying` | 现住址区划名称 |
| `rytbbs` | `character varying` | 人员同步标识 |
| `rycjfs` | `character varying` | 人员采集方式 |
| `zdrysjly` | `character varying` | 重点人员数据来源 |
| `tz` | `integer` | 体重 |
| `bqrybz` | `character varying` | 剥权人员标志 |
| `bqkssj` | `timestamp(6) without time zone` | 剥权开始时间 |
| `bqjssj` | `timestamp(6) without time zone` | 剥权结束时间 |
| `citgc_source` | `character varying` | 数据来源 |
| `citgc_time` | `timestamp(6) without time zone` | 数据抽取时间 |
| `start_dt` | `timestamp(6) without time zone` | 开始日期 |
| `end_dt` | `timestamp(6) without time zone` | 结束日期 |
| `del_flag` | `character varying` | 删除标志 |
| `etl_job` | `character varying` | ETL任务名 |

### `tbl_abnormal_ticket_data`
**描述**: 异常票卡数据

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `data_date` | `character varying(16)` | 计算日期 yyyy-MM-dd |
| `data_type` | `character varying(128)` | 数据类型 high_frequency:高频出行 long_time:耗时过长 night_travel:夜间出行 only_board:只进不出 abs_long_time:绝对耗时过长 |
| `ticket_number` | `character varying(128)` | 票卡号 |
| `passenger_name` | `character varying(32)` | 姓名 |
| `high_frequency_count` | `integer` | 高频出行次数 |
| `long_time_threshold` | `character varying(16)` | 耗时过长阈值 |
| `long_time_count` | `integer` | 耗时过长次数 |
| `night_travel_count` | `integer` | 夜间出行次数 |
| `only_board_count` | `integer` | 只进不出次数 |
| `abs_long_time_threshold` | `character varying(16)` | 绝对耗时过长阈值 |
| `abs_long_time_count` | `integer` | 绝对耗时过长次数 |

### `tbl_algorithm_model`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `name` | `character varying(100)` |   |
| `rule_content` | `text` |   |
| `rule_version` | `character varying(100)` |   |
| `jar_version` | `character varying(100)` |   |
| `describe` | `text` |   |
| `status` | `boolean` |   |
| `type` | `character varying(50)` |   |
| `code` | `character varying(16)` |   |

### `tbl_algorithm_task`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `model_id` | `bigint` |   |
| `name` | `character varying(100)` |   |
| `rule_content` | `text` |   |
| `task_content` | `text` |   |
| `rule_version` | `character varying(50)` |   |
| `jar_version` | `character varying(50)` |   |
| `task_start_time` | `bigint` |   |
| `task_end_time` | `bigint` |   |
| `create_user_name` | `character varying(50)` |   |
| `create_user_code` | `character varying(50)` |   |
| `status` | `integer` | 0-队列中；1-运算中；2-已完成；3-失败；4-取消 |
| `result_data_url` | `character varying(200)` |   |

### `tbl_approval_attachment`
**描述**: 表单附件表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(64)` |   |
| `update_time` | `bigint` |   |
| `form_id` | `bigint` | 表单id |
| `attachment_url` | `character varying(256)` | 附件链接 |
| `attachment_name` | `character varying(64)` | 附件名称 |
| `available` | `boolean` |   |

### `tbl_approval_instance`
**描述**: 审批实例信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `approval_instance_type` | `character varying(128)` | 审批实例类型 |
| `approval_instance_id` | `character varying(128)` | 审批流实例ID |
| `approval_business_type` | `character varying(128)` | 业务类型 |
| `approval_title` | `character varying(512)` | 审批主题 |
| `approval_start_time` | `bigint` | 审批开始时间 |
| `approval_end_time` | `bigint` | 审批结束时间 |
| `approval_status` | `integer` | 审批状态 |
| `relation_id` | `bigint` | 关联业务ID |
| `approval_before_data` | `text` | 审批前数据 |
| `approval_before_msg` | `text` | 审批前数据显示信息 |
| `approval_after_data` | `text` | 审批后数据 |
| `approval_after_msg` | `text` | 审批后数据显示信息 |
| `submitter_id` | `bigint` | 提交人ID |
| `submitter_name` | `character varying(512)` | 提交人名称 |
| `submitter_org_id` | `bigint` | 提交人所属组织ID |
| `submitter_org_name` | `character varying(512)` | 提交人所属组织名称 |
| `approval_next_user_id` | `character varying(1024)` | 下一步审批人ID |
| `approval_next_user_name` | `character varying(2048)` | 下一步审批人名称 |
| `approval_next_org_name` | `character varying(2048)` | 下一步审批人所属组织 |
| `process_definition` | `character varying(1024)` | 流标识 |

### `tbl_approval_record`
**描述**: 审批业务记录表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `approval_business_type` | `character varying(64)` | 业务类型 |
| `approval_instance_id` | `character varying(64)` | 审批流实体ID |
| `approval_task_id` | `character varying(64)` | 审批流任务ID |
| `approval_status` | `integer` | 审批状态 |
| `relation_id` | `bigint` | 关联业务ID |
| `approval_time` | `bigint` | 审批时间 |
| `approval_user_id` | `bigint` | 操作人ID |
| `approval_user_name` | `character varying(128)` | 操作人名称 |
| `approval_org_id` | `bigint` | 操作人所属组织ID |
| `approval_org_name` | `character varying(128)` | 操作人所属组织名称 |
| `approval_opinion` | `character varying(1024)` | 审批备注 |
| `create_user_id` | `character varying(512)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(512)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `approval_id` | `bigint` |   |

### `tbl_auth_resource_data`
**描述**: 数据资源表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `system_id` | `bigint` | 系统ID |
| `code` | `character varying(256)` | 数据编码 |
| `name` | `character varying(256)` | 数据名称 |
| `type` | `integer` | 数据类型 |
| `parent_id` | `bigint` | 父ID |
| `memos` | `character varying(512)` | 备注 |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |

### `tbl_auth_resource_func`
**描述**: API资源表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `name` | `character varying(256)` | 资源名称 |
| `code` | `character varying(256)` | 资源编码 |
| `type` | `integer` | 资源类型 |
| `memos` | `character varying(512)` | 备注 |
| `parent_id` | `bigint` | 父ID |
| `system_id` | `bigint` | 系统ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |

### `tbl_auth_resource_menu`
**描述**: 菜单资源表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `name` | `character varying(256)` | 资源名称 |
| `code` | `character varying(256)` | 资源编码 |
| `type` | `integer` | 资源类型（1菜单；2按钮） |
| `memos` | `character varying(512)` | 备注 |
| `parent_id` | `bigint` | 父ID |
| `system_id` | `bigint` | 系统ID |
| `enable` | `boolean` | 是否可用 |
| `display` | `boolean` | 是否可见 |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `icon` | `character varying(256)` | 图标 |

### `tbl_auth_role`
**描述**: 角色表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `name` | `character varying(128)` | 角色名称 |
| `group_id` | `bigint` | 角色组id |
| `system_id` | `bigint` | 系统Id |
| `enable` | `boolean` | 启用，禁用 |
| `memos` | `text` | 备注 |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |

### `tbl_auth_role_group`
**描述**: 角色组表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `name` | `character varying(128)` | 角色组名称 |
| `system_id` | `bigint` | 系统id |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |

### `tbl_auth_role_resource`
**描述**: 角色资源关联表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `role_id` | `bigint` | 角色id |
| `resource_type` | `integer` | 资源类型 |
| `system_id` | `bigint` | 系统ID |
| `resource_id` | `bigint` | 资源id |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |

### `tbl_auth_secret`
**描述**: 密钥存储表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(64)` |   |
| `update_time` | `character varying(64)` |   |
| `party_id` | `character varying(32)` | 第三方id，指挥云101 |
| `type` | `character varying(16)` | 加密类型(大写)，RSA,DSA,DES,3DES,AES等 |
| `public_key` | `character varying(2048)` | 非对称加密公钥，对称加密时，字段空 |
| `private_key` | `character varying(4096)` | 非对称加密中的私钥，对称加密中的密钥 |
| `available` | `boolean` | 是否有效 |
| `party_name` | `character varying(32)` | 厂商名称 |

### `tbl_auth_system`
**描述**: 系统表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `name` | `character varying(128)` | 系统名称 |
| `url` | `character varying(128)` | 系统网址 |
| `introduction` | `text` | 系统简介 |
| `responsibility_org_name` | `character varying(128)` | 责任单位名称 |
| `responsibility_user_name` | `character varying(128)` | 责任单位负责人名称 |
| `responsibility_phone` | `character varying(16)` | 责任单位联系电话 |
| `ops_org_name` | `character varying(128)` | 运维单位名称 |
| `ops_user_name` | `character varying(128)` | 运维人员名称 |
| `ops_phone` | `character varying(16)` | 运维联系电话 |
| `menu_resource_enable` | `boolean` | 菜单资源开关（默认关闭） |
| `data_resource_enable` | `boolean` | 数据资源开关（默认关闭） |
| `func_resource_enable` | `boolean` | 功能资源开关（默认关闭） |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |

### `tbl_auth_system_version`
**描述**: 系统版本信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` |   |
| `system_id` | `bigint` | 系统ID |
| `public_version` | `character varying(20)` | 通用版本号，V-1.0.0 |
| `android_recent_version` | `integer` | 安卓最新版本号 |
| `android_min_version` | `integer` | 安卓最小支持版本号 |
| `android_recent_url` | `character varying(256)` | 安卓最新版本下载URL |
| `ios_recent_version` | `character varying(20)` | IOS最新版本号 |
| `ios_min_version` | `character varying(20)` | IOS最小支持版本号 |
| `ios_recent_url` | `character varying(256)` | IOS最新版本下载URL |
| `remark` | `character varying(256)` | 备注 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |

### `tbl_auth_user`
**描述**: 系统用户表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `account` | `character varying(64)` | 账号 |
| `name` | `character varying(32)` | 真实姓名 |
| `password` | `character varying(64)` | 密码 |
| `type` | `integer` | 账号类型,1内部人员，2外部用户 |
| `email` | `character varying(32)` | 邮箱 |
| `phone` | `character varying(12)` | 座机号码 |
| `id_card` | `character varying(32)` | 身份证号 |
| `enable` | `boolean` | 用户启用状态，false表示用户无法登陆所有系统 |
| `available` | `boolean` | 是否有效 |
| `update_time` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(64)` |   |
| `create_user_id` | `character varying(64)` |   |
| `mobile` | `character varying(11)` | 手机号码 |
| `memos` | `text` | 备注 |
| `department` | `character varying(128)` | 部门 |
| `position` | `character varying(128)` | 行政职务 |
| `salt` | `character varying(32)` | 密码盐，默认为账号 |
| `expire_time` | `bigint` | 过期时间，为null表示永久 |

### `tbl_auth_user_group_info`
**描述**: 用户分组基础信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `name` | `character varying(128)` | 用户组名称 |
| `system_id` | `bigint` | 系统id |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |

### `tbl_auth_user_group_relation`
**描述**: 用户分组关系表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `user_id` | `bigint` | 用户主键 |
| `user_group_id` | `bigint` | 用户组主键 |
| `system_id` | `bigint` | 系统ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |

### `tbl_auth_user_role`
**描述**: 用户角色关系表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `user_id` | `bigint` | 用户id |
| `role_id` | `bigint` | 角色Id |
| `system_id` | `bigint` | 系统id |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |

### `tbl_auth_user_system`
**描述**: 用户系统关系表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `user_id` | `bigint` | 用户id |
| `system_id` | `bigint` | 系统id |
| `enable` | `boolean` | 是否启用，默认为true |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |

### `tbl_base_bus_company`
**描述**: 巴士公司信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识：true有效，false无效 |
| `code` | `character varying(64)` | 公司编号 |
| `name` | `character varying(64)` | 公司名称 |
| `address` | `character varying(128)` | 公司地址 |

### `tbl_base_bus_route`
**描述**: 公交线路信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 唯一主键ID |
| `create_user_id` | `character varying(100)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(100)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `route_code` | `character varying(10)` | 线路编号 |
| `route_name` | `character varying(100)` | 线路名称 |
| `first_up_time` | `integer` | 首班时间，0点到首班时间的毫秒数 |
| `latest_down_time` | `integer` | 末班时间，0点到末班时间的毫秒数 |
| `status` | `integer` | 状态，0:未启用,1:启用 |
| `available` | `boolean` | 是否有效 |
| `org_name` | `character varying(256)` | 机构名称 |

### `tbl_base_bus_route_station`
**描述**: 公交线路站点关系表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 唯一主键ID |
| `create_user_id` | `character varying(100)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(100)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `route_id` | `bigint` | 线路ID |
| `station_id` | `bigint` | 站点ID |
| `order_no` | `integer` | 站序 |
| `available` | `boolean` | 是否有效 |
| `direction` | `integer` | 方向，1：上行，2：下行 |
| `station_name` | `character varying(256)` | 站点名称 |
| `lat` | `double precision` | 纬度 |
| `lng` | `double precision` | 经度 |
| `stop_code` | `character varying(256)` | 站点逻辑编码，与站台编码不同 |
| `coordinate_system` | `character varying(32)` | 坐标系,WGS-84,GCJ-02,BD-09 |

### `tbl_base_bus_station`
**描述**: 公交站点信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 唯一主键ID |
| `create_user_id` | `character varying(100)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(100)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `station_code` | `character varying(100)` | 站点编号 |
| `station_name` | `character varying(255)` | 站点名称 |
| `lng` | `numeric(10,7)` | 经度 |
| `lat` | `numeric(10,7)` | 纬度 |
| `status` | `integer` |   |
| `available` | `boolean` | 是否有效 |
| `coordinate_system` | `character varying(32)` | 坐标系,WGS-84,GCJ-02,BD-09 |

### `tbl_base_bus_team`
**描述**: 公交车车队

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `code` | `character varying(64)` | 车队编码 |
| `name` | `character varying(64)` | 车队名称 |
| `company_id` | `bigint` | 车队所属公司 |

### `tbl_base_bus_vehicle`
**描述**: 公交设备信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 唯一主键ID |
| `create_user_id` | `character varying(100)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(100)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `plate_no` | `character varying(10)` | 车牌号 |
| `plate_type` | `integer` | 车辆类型 |
| `status` | `integer` | 状态，0:未启用,1:启用 |
| `available` | `boolean` | 是否有效 |
| `bus_code` | `character varying(64)` | 车辆自编号 |
| `bus_company_id` | `bigint` | 所属巴士公司id |
| `bus_team_id` | `bigint` | 所属车队id |
| `route_id` | `bigint` | 执行线路id |
| `remark` | `character varying(256)` | 备注 |
| `brand_type` | `character varying(100)` | 车辆品牌 |

### `tbl_base_coach_station`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `code` | `character varying(50)` | 汽车站编码 |
| `name` | `character varying(255)` | 汽车站名 |
| `lat` | `double precision` | 纬度 |
| `lng` | `double precision` | 经度 |
| `police_org_id` | `bigint` | 所属单位ID |
| `police_org_name` | `character varying(200)` | 所属单位名 |
| `police_org_code` | `character varying(50)` | 所属单位编码 |
| `coordinate_system` | `character varying(32)` | 坐标系,WGS-84,GCJ-02,BD-09 |

### `tbl_base_date_state`
**描述**: 系统基础时间日期表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` | 创建时间 |
| `create_user_id` | `character varying(50)` | 创建用户 |
| `update_time` | `bigint` | 修改时间 |
| `update_user_id` | `character varying(50)` | 修改用户 |
| `available` | `boolean` | 是否可用 |
| `to_date` | `character varying(20)` | 日期 |
| `day_of_year` | `integer` | 一年中的第几天 |
| `type` | `integer` | 类型 |
| `type_des` | `text` | 类型描述 |
| `week_day` | `integer` | 星期几 |
| `week_of_year` | `integer` | 一年中第几星期 |
| `summer_vacation` | `character varying(10)` | 寒暑假 |
| `avoid` | `text` | 避祸 |
| `chinese_zodiac` | `character varying(10)` | 属相 |
| `constellation` | `character varying(10)` | 星座 |
| `lunar_calendar` | `character varying(20)` | 阴历 |
| `solar_terms` | `character varying(50)` |   |
| `suit` | `text` |   |
| `year_tips` | `text` |   |
| `non_statutory` | `character varying(50)` | 非法定节假日 |
| `events` | `character varying(50)` | 特殊事件日 |
| `remark` | `character varying(50)` |   |

### `tbl_base_device`
**描述**: 设备信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `name` | `character varying(256)` | 设备名称 |
| `gb_code` | `character varying(256)` | 国标码 |
| `code` | `character varying(256)` | 设备编号 |
| `status` | `integer` | 设备状态,1未启用,2启用,3废弃 |
| `sn` | `character varying(32)` | 设备SN码 |
| `type` | `integer` | 设备类型,1常规摄像头,2人脸摄像头,3感知门 |
| `mac` | `character varying(32)` | 设备MAC |
| `network_type` | `integer` | 设备所在网络类型 |
| `address` | `character varying(256)` | 设备安装地址 |
| `hardware_version` | `character varying(128)` | 设备型号 |
| `manufacturer` | `bigint` | 设备生产商，id |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `lat` | `numeric(10,7)` | 纬度 |
| `lng` | `numeric(10,7)` | 经度 |
| `camera_type` | `integer` | 摄像机类型，1球机 2半球 3固定枪机 4遥控枪机 |
| `user_name` | `character varying(32)` | 用户名 |
| `port` | `integer` | 端口 |
| `password` | `character varying(32)` | 密码 |
| `transport_protocol` | `integer` | 传输协议,0 sip, 1 sdk, 2 onvif |
| `connection_protocol` | `integer` | 连接协议,0 TCP,1 UDP |
| `install_time` | `bigint` | 安装时间 |
| `platform_control` | `integer` | 云台控制,0无 1有 |
| `origin_device_id` | `character varying(32)` | 原始设备编号 |
| `build_type` | `integer` | 建设类型1 交通卡口,2 电子警察卡口,3 固定测速卡口,4 视频监控卡口,5 停行车和住宅小区卡口,6 移动终端卡口 |
| `direction` | `integer` | 监控方向1 东向2 西向3 南向4 北向5 东南向6 东北向7 西南向8 西北向9 全向 |
| `district_code` | `character varying(32)` | 行政区域编码 |
| `manufacturer_name` | `character varying(32)` | 设备厂商，中文 |
| `project_source` | `character varying(128)` | 项目来源 |
| `remark` | `character varying(1024)` | 备注 |
| `ip_address` | `character varying(256)` | ip地址 |
| `coordinate_system` | `character varying(32)` | 坐标系,WGS-84,GCJ-02,BD-09 |

### `tbl_base_device_backup`
**描述**: 设备信息表backup

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `name` | `character varying(256)` |   |
| `gb_code` | `character varying(256)` |   |
| `code` | `character varying(256)` |   |
| `status` | `integer` |   |
| `sn` | `character varying(32)` |   |
| `type` | `integer` |   |
| `mac` | `character varying(32)` |   |
| `network_type` | `integer` |   |
| `address` | `character varying(256)` |   |
| `hardware_version` | `character varying(128)` |   |
| `manufacturer` | `bigint` |   |
| `create_user_id` | `character varying(32)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(32)` |   |
| `update_time` | `bigint` |   |
| `available` | `boolean` |   |
| `lat` | `numeric(10,7)` |   |
| `lng` | `numeric(10,7)` |   |
| `camera_type` | `integer` |   |
| `user_name` | `character varying(32)` |   |
| `port` | `integer` |   |
| `password` | `character varying(32)` |   |
| `transport_protocol` | `integer` |   |
| `connection_protocol` | `integer` |   |
| `install_time` | `bigint` |   |
| `platform_control` | `integer` |   |
| `origin_device_id` | `character varying(32)` |   |
| `build_type` | `integer` |   |
| `direction` | `integer` |   |
| `district_code` | `character varying(32)` |   |
| `manufacturer_name` | `character varying(32)` |   |
| `project_source` | `character varying(128)` |   |
| `remark` | `character varying(1024)` |   |
| `ip_address` | `character varying(256)` |   |
| `coordinate_system` | `character varying(32)` |   |

### `tbl_base_device_ipc`
**描述**: 设备信息表-一机一档

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `name` | `character varying(256)` |   |
| `gb_code` | `character varying(256)` |   |
| `code` | `character varying(256)` |   |
| `status` | `integer` |   |
| `sn` | `character varying(32)` |   |
| `type` | `integer` |   |
| `mac` | `character varying(32)` |   |
| `network_type` | `integer` |   |
| `address` | `character varying(256)` |   |
| `hardware_version` | `character varying(128)` |   |
| `manufacturer` | `bigint` |   |
| `create_user_id` | `character varying(32)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(32)` |   |
| `update_time` | `bigint` |   |
| `available` | `boolean` |   |
| `lat` | `numeric(10,7)` |   |
| `lng` | `numeric(10,7)` |   |
| `camera_type` | `integer` |   |
| `user_name` | `character varying(32)` |   |
| `port` | `integer` |   |
| `password` | `character varying(32)` |   |
| `transport_protocol` | `integer` |   |
| `connection_protocol` | `integer` |   |
| `install_time` | `bigint` |   |
| `platform_control` | `integer` |   |
| `origin_device_id` | `character varying(32)` |   |
| `build_type` | `integer` |   |
| `direction` | `integer` |   |
| `district_code` | `character varying(32)` |   |
| `manufacturer_name` | `character varying(32)` |   |
| `project_source` | `character varying(128)` |   |
| `remark` | `character varying(1024)` |   |
| `ip_address` | `character varying(256)` |   |
| `coordinate_system` | `character varying(32)` |   |

### `tbl_base_device_keda`
**描述**: 设备信息表keda

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `name` | `character varying(256)` |   |
| `gb_code` | `character varying(256)` |   |
| `code` | `character varying(256)` |   |
| `status` | `integer` |   |
| `sn` | `character varying(32)` |   |
| `type` | `integer` |   |
| `mac` | `character varying(32)` |   |
| `network_type` | `integer` |   |
| `address` | `character varying(256)` |   |
| `hardware_version` | `character varying(128)` |   |
| `manufacturer` | `bigint` |   |
| `create_user_id` | `character varying(32)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(32)` |   |
| `update_time` | `bigint` |   |
| `available` | `boolean` |   |
| `lat` | `numeric(10,7)` |   |
| `lng` | `numeric(10,7)` |   |
| `camera_type` | `integer` |   |
| `user_name` | `character varying(32)` |   |
| `port` | `integer` |   |
| `password` | `character varying(32)` |   |
| `transport_protocol` | `integer` |   |
| `connection_protocol` | `integer` |   |
| `install_time` | `bigint` |   |
| `platform_control` | `integer` |   |
| `origin_device_id` | `character varying(32)` |   |
| `build_type` | `integer` |   |
| `direction` | `integer` |   |
| `district_code` | `character varying(32)` |   |
| `manufacturer_name` | `character varying(32)` |   |
| `project_source` | `character varying(128)` |   |
| `remark` | `character varying(1024)` |   |
| `ip_address` | `character varying(256)` |   |
| `coordinate_system` | `character varying(32)` |   |

### `tbl_base_dict`
**描述**: 字典

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `type` | `character varying(64)` | 类型名称 |
| `description` | `character varying(64)` | 描述 |
| `key` | `character varying(64)` | 字典值 |
| `value` | `character varying(128)` | 字典值描述 |
| `sort` | `integer` | 排序 |
| `parent_key` | `character varying(64)` | 父Key |
| `relation_id` | `character varying(64)` | 来源关联ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `remark` | `character varying(1024)` | 备注 |

### `tbl_base_dict_illegal`
**描述**: 违法字典

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `name` | `character varying(64)` | 名称 |
| `description` | `character varying(64)` | 描述 |

### `tbl_base_dict_type`
**描述**: 字典类型

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `type` | `character varying(64)` | 类型名称 |
| `description` | `character varying(64)` | 类型描述 |

### `tbl_base_gate_brake_unit`
**描述**: 基础信息表闸机组表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `gate_brake_unit_code` | `character varying(50)` | 闸机组编码 |
| `station_id` | `bigint` | 外键关联站点表ID |
| `position` | `character varying(50)` | 闸机组位置描述 |
| `position_image_path1` | `character varying(200)` | 闸机组位置图片1 |
| `position_image_path2` | `character varying(200)` | 闸机组位置图片2 |
| `in_station_gate_brake_num` | `integer` | 进站闸机数 |
| `out_station_gate_brake_num` | `integer` | 出站闸机数 |
| `in_out_station_gate_brake_num` | `integer` | 双向闸机数 |
| `create_time` | `bigint` | 创建时间 |
| `create_user_id` | `character varying(50)` | 创建者Id |
| `update_time` | `bigint` | 修改时间 |
| `update_user_id` | `character varying(50)` | 修改者Id |
| `available` | `boolean` | 是否可用 |

### `tbl_base_other_station`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `name` | `character varying(50)` | 地点名 |
| `code` | `character varying(50)` | 地点编码 |
| `lat` | `double precision` | 纬度 |
| `lng` | `double precision` | 经度 |
| `type` | `integer` | 地点类型，1地面 |
| `police_org_id` | `bigint` | 单位ID |
| `police_org_name` | `character varying(200)` | 单位名 |
| `police_org_code` | `character varying(50)` | 单位编码 |
| `coordinate_system` | `character varying(32)` | 坐标系,WGS-84,GCJ-02,BD-09 |

### `tbl_base_police_emp`
**描述**: 警局人员信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `code` | `character varying(32)` | 人员编号,警号 |
| `name` | `character varying(64)` | 人员姓名 |
| `idcard` | `character varying(18)` | 身份证号 |
| `sex` | `integer` | 性别,1男,2女 |
| `birthday` | `bigint` | 出生日期 |
| `phone` | `character varying(11)` | 手机号码 |
| `type` | `integer` | 人员类型,1民警,2辅警,3安保,4警犬 |
| `position` | `integer` | 人员岗位 |
| `police_org_id` | `bigint` | 所属组织ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `img_base64` | `text` | 人员图片 |
| `img_url` | `character varying(128)` | 人员图片链接 |
| `duties` | `integer` | 行政职务 |
| `police_rank` | `integer` | 警衔 |
| `nationality` | `character varying(64)` | 民族 |
| `auth_user_id` | `bigint` | 关联用户id |
| `display` | `boolean` | 是否显示 |
| `sign_url` | `character varying(256)` | 电子签名图片 |
| `rank_level` | `integer` | 职级 |
| `status` | `character varying(32)` | 人员状态（在职、离职、退休，字典：SYSTEM_EMP_STATUS） |
| `assist_police_code` | `character varying(32)` | 辅警编号 |
| `job_type` | `character varying(32)` | 岗位类别 |
| `assist_police_job` | `character varying(32)` | 工作岗位 |
| `assist_prethoracic_no` | `character varying(64)` | 辅警胸牌号 |
| `police_phone` | `character varying(18)` | 警用手机 |
| `emergency_contact_name` | `character varying(64)` | 紧急联系人姓名 |
| `emergency_contact_phone` | `character varying(64)` | 紧急联系人联系方式 |
| `address_province` | `character varying(32)` | 住址——省份SYSTEM_COMMON_PROVINCE |
| `address_city` | `character varying(32)` | 住址——城市SYSTEM_COMMON_CITY |
| `address_area` | `character varying(32)` | 住址——地区SYSTEM_COMMON_AREA |
| `address_street` | `character varying(32)` | 住址——街道SYSTEM_COMMON_STREET |
| `address_detail` | `character varying(256)` | 住址——详情 |
| `party_date` | `bigint` | 入党日期 |

### `tbl_base_police_emp_tag`
**描述**: 警员标签关系表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | id |
| `emp_id` | `bigint` | 人员id |
| `tag_key` | `character varying(128)` | 标签 |
| `tag_value` | `character varying(128)` | 标签描述 |
| `create_user_id` | `character varying(128)` | 创建者id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(128)` | 更新者id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |

### `tbl_base_police_org`
**描述**: 警局组织信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `code` | `character varying(30)` | 组织编号 |
| `name` | `character varying(256)` | 组织名称 |
| `alias` | `character varying(128)` | 组织别名 |
| `type` | `integer` | 组织类型 |
| `parent_id` | `bigint` | 父组织ID |
| `memos` | `character varying(256)` | 备注 |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `phone` | `character varying(32)` | 派出所值台电话 |
| `distance_from_branch` | `integer` | 派出所距离分局距离,米 |
| `wireless_call_number` | `character varying(32)` | 无线呼号 |
| `car_depot_num` | `integer` | 管辖车辆段数量 |
| `car_depot_name` | `character varying(256)` | 管辖车辆段名称 |
| `joint_unit` | `character varying(256)` | 联勤单位 |
| `district_num` | `integer` | 辖区跨越行政区数量 |
| `district_name` | `character varying(256)` | 辖区跨越行政区区名 |
| `lng` | `numeric(10,7)` | 经度 |
| `lat` | `numeric(10,7)` | 纬度 |
| `enable` | `boolean` | 启用标识 |
| `inside` | `boolean` |   |
| `announcement` | `text` | 分局公告 |
| `place_type` | `integer` | 1公交，2地铁 |
| `place_type_name` | `character varying(20)` | 公交地铁 |

### `tbl_base_police_org_station`
**描述**: 辖区站点关系表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | id |
| `police_org_id` | `bigint` | 辖区派出所id |
| `station_id` | `bigint` | 站点id |
| `station_code` | `character varying(64)` | 站点编码 |
| `station_name` | `character varying(32)` | 站点名称 |
| `police_org_name` | `character varying(128)` | 组织名称 |
| `is_transfer` | `boolean` | 收否是换乘站 |
| `available` | `boolean` | 是否有效 |
| `create_user_id` | `character varying(64)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(64)` |   |
| `update_time` | `bigint` |   |
| `type` | `integer` | 地点类型，1-地铁站，2-公交车，3-公交站点，99-其他 |

### `tbl_base_station`
**描述**: 地铁站点信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `station_code` | `character varying(32)` | 站点编号 |
| `name` | `character varying(64)` | 站点名称 |
| `status` | `integer` | 车站状态,1未启用,2启用,3废弃 |
| `security_level` | `integer` | 安保级别 |
| `phone` | `character varying(32)` | 电话 |
| `memos` | `character varying(256)` | 备注 |
| `passenger_control_time` | `character varying(128)` | 客流管控时间 |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `lat` | `numeric(10,7)` | 纬度 |
| `lng` | `numeric(10,7)` | 经度 |
| `location_type` | `integer` | 车站位置类型,1高架,2隧道 |
| `police_room_phone` | `character varying(32)` | 警务室电话 |
| `control_room_phone` | `character varying(32)` | 车控室电话 |
| `public_phone` | `character varying(32)` | 车站公共电话 |
| `police_community` | `character varying(64)` | 警务社区名称 |
| `operation_center` | `character varying(64)` | 所属运营中心 |
| `station_area` | `character varying(64)` | 地铁站区名称 |
| `building_area` | `numeric` | 建筑总面积 |
| `layer_num` | `character varying(32)` | 层数 |
| `layer_height` | `integer` | 层高 |
| `check_points_num` | `integer` | 安检点数量 |
| `ventilation_pavilion_num` | `integer` | 风亭数量 |
| `transformer_substation` | `character varying(64)` | 所属变电站名称 |
| `cold_tower` | `character varying(64)` | 所属冷塔名称 |
| `joint_unit` | `character varying(512)` | 联勤单位 |
| `police_org_id` | `bigint` | 派出所辖区id |
| `police_org_name` | `character varying(32)` | 派出所辖区名称 |
| `is_transfer` | `boolean` | 是否是换乘站 |
| `alias` | `character varying(64)` | 站点别名 |
| `max_flow_count` | `bigint` | 最大容纳客流量 |
| `platform_type` | `character varying(50)` | 站台样式 |
| `platform_num` | `integer` | 站台数量 |
| `coordinate_system` | `character varying(32)` | 坐标系,WGS-84,GCJ-02,BD-09 |
| `code` | `bigint` |   |

### `tbl_base_station_capacity`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `code` | `character varying(64)` |   |
| `station_id` | `bigint` |   |
| `station_name` | `character varying(64)` |   |
| `station_capacity` | `character varying(64)` |   |
| `available` | `boolean` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(100)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(100)` |   |
| `station_area` | `character varying(50)` | 面积 |

### `tbl_base_station_device`
**描述**: 站点设备关系信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `station_id` | `bigint` | 站点ID |
| `tbl_device_id` | `bigint` | 设备主键ID |
| `type` | `integer` | 2公交 1地铁 |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |

### `tbl_base_station_device_backup`
**描述**: 站点设备关系信息表backup

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `bigint` |   |
| `tbl_device_id` | `bigint` |   |
| `type` | `integer` |   |
| `create_user_id` | `character varying(32)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(32)` |   |
| `update_time` | `bigint` |   |
| `available` | `boolean` |   |

### `tbl_base_station_device_keda`
**描述**: KEDA站点设备关系信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `bigint` |   |
| `tbl_device_id` | `bigint` |   |
| `type` | `integer` |   |
| `create_user_id` | `character varying(32)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(32)` |   |
| `update_time` | `bigint` |   |
| `available` | `boolean` |   |

### `tbl_base_station_entrance`
**描述**: 地铁站出入口信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `station_id` | `bigint` | 站点ID |
| `name` | `character varying(64)` | 出入口名称 |
| `status` | `integer` | 出入口状态,1未开通,2开通,3关闭 |
| `memos` | `character varying(256)` | 备注 |
| `local_police` | `character varying(32)` | 派出所 |
| `local_police_phone` | `character varying(32)` | 派出所电话 |
| `local_police_address` | `character varying(256)` | 派出所地址 |
| `fire_police` | `character varying(32)` | 消防 |
| `fire_police_phone` | `character varying(32)` | 消防电话 |
| `fire_police_address` | `character varying(256)` | 消防地址 |
| `traffic_police` | `character varying(32)` | 交警 |
| `traffic_police_phone` | `character varying(32)` | 交警电话 |
| `traffic_police_address` | `character varying(256)` | 交警地址 |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `station_code` | `bigint` | 站点编码 |
| `road` | `character varying(64)` | 路段 |
| `landmark` | `character varying(128)` | 标志性建筑 |
| `shops` | `character varying(128)` | 商铺 |
| `station_name` | `character varying(32)` |   |

### `tbl_base_station_extend`
**描述**: 地铁站点拓展信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `station_id` | `bigint` | 站点ID |
| `duty_master_id` | `bigint` | 值班站长ID |
| `duty_emp_id` | `bigint` | 值班民警ID |
| `duty_supervisor_id` | `bigint` | 值班主任ID |
| `daily_avg_flow` | `bigint` | 站点日均客流 |
| `address` | `character varying(256)` | 地址 |
| `station_level` | `character varying(64)` | 站点等级 |

### `tbl_base_station_flow_monitor_device`
**描述**: 站点客流监控设备关联信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `station_id` | `bigint` | 站点ID |
| `device_id` | `bigint` | 设备主键ID |
| `device_gb_code` | `character varying(54)` | 设备国标码 |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `station_name` | `character varying(64)` |   |

### `tbl_base_station_infrastructure`
**描述**: 地铁站基础设施表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `infrastructure_id` | `bigint` | 基础设施id |
| `infrastructure_code` | `character varying(64)` | 基础设施编码 |
| `infrastructure_name` | `character varying(64)` | 基础设施名称 |
| `station_id` | `bigint` | 站点id |
| `station_code` | `bigint` | 站点编码 |
| `station_name` | `character varying(64)` | 站点名称 |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |

### `tbl_base_station_label`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `code` | `character varying(64)` |   |
| `station_id` | `bigint` |   |
| `station_name` | `character varying(64)` |   |
| `station_label` | `character varying(64)` |   |
| `available` | `boolean` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(100)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(100)` |   |

### `tbl_base_station_platform`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `available` | `boolean` |   |
| `code` | `character varying(255)` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(255)` |   |
| `describe` | `character varying(255)` |   |
| `line_id` | `integer` |   |
| `line_name` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(255)` |   |

### `tbl_base_station_relation`
**描述**: 站点关联的派出所

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `station_org_name` | `character varying(64)` | 站点对应派出所（和tbl_base_org不一样） |
| `station_org_leader_name` | `character varying(64)` | 分管所领导 |
| `station_org_leader_phone` | `character varying(20)` | 分管所领导电话 |
| `station_liaison_name` | `character varying(64)` | 联络员姓名 |
| `station_liaison_phone` | `character varying(20)` | 联络员电话 |
| `command_room_phone` | `character varying(20)` | 指挥室电话 |
| `station_entrance` | `character varying(32)` | 站点出入口 |
| `station_id` | `bigint` | 站点id |

### `tbl_base_subway`
**描述**: 地铁线路信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `code` | `character varying(32)` | 线路编号 |
| `name` | `character varying(64)` | 线路名称 |
| `status` | `integer` | 线路状态 |
| `time_consuming` | `integer` | 耗时,单位分钟 |
| `distance` | `integer` | 里程,单位米 |
| `start_station_code` | `bigint` | 起始站点ID |
| `start_station_name` | `character varying(64)` | 起始站点名称 |
| `start_station_time` | `character varying(32)` | 起始站点服务时间，例06:00-22:00 |
| `end_station_code` | `bigint` | 终点站点ID |
| `end_station_name` | `character varying(64)` |   |
| `end_station_time` | `character varying(32)` | 终点站点服务时间，例06:00-22:00 |
| `point_json` | `text` | 线路轨迹点集合,JSON格式，[{"lat":22.33,"lng":113.333,"order":1}] |
| `memos` | `character varying(256)` | 备注 |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `location_type` | `integer` | 位置类型（1高架、2隧道、3高架+隧道） |
| `car_depot` | `character varying(32)` | 所属车辆段 |
| `operation_center` | `character varying(32)` | 所属运营中心 |
| `train_model` | `character varying(256)` | 列车型号 |
| `district_num` | `integer` | 所经行政区数 |
| `district_name` | `character varying(64)` | 所经行政区列表 |
| `police_station_num` | `integer` | 所经地面派出所数 |
| `police_station_name` | `character varying(512)` | 所经地面派出列表 |
| `transformer_substation` | `character varying(64)` | 所属变电站名称 |
| `cold_tower` | `character varying(128)` | 所属冷塔名称 |
| `carriage_num` | `integer` | 列车车厢数量 |
| `max_capacity` | `integer` | 列车最大载客量 |
| `door_num` | `integer` | 列车车门数量 |

### `tbl_base_subway_company`
**描述**: 地铁公司

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `name` | `character varying(200)` | 公司名 |
| `code` | `character varying(50)` | 公司编码 |
| `phone` | `character varying(20)` | 场所电话 |
| `fenlei_no` | `character varying(20)` | 场所分类编码 |
| `hangye_no` | `character varying(20)` | 行业编码 |
| `hangye_cn` | `character varying(200)` | 行业中文 |
| `hangye2_no` | `character varying(20)` | 二级行业编码 |
| `hangye2_cn` | `character varying(200)` | 二级行业中文 |
| `xingzhi_no` | `character varying(20)` | 性质编码 |
| `xingzhi_cn` | `character varying(200)` | 性质中文 |
| `xingzhi2_no` | `character varying(20)` | 性质小类编码 |
| `xingzhi2_cn` | `character varying(200)` | 性质小类中文 |
| `biaoqian` | `character varying(200)` | 场所标签 |
| `yingyezhuangtai_no` | `character varying(20)` | 营业状态编码 |
| `yingyezhuangtai_cn` | `character varying(20)` | 营业状态中文 |
| `jianzhucenshu` | `integer` | 建筑层数 |
| `jianzhumianji` | `numeric(20,10)` | 建筑面积 |
| `shangyequyu` | `character varying(200)` | 商业区域 |
| `wifi` | `character varying(20)` | wifi |
| `shengshixian` | `character varying(200)` | 省市县 |
| `dizhi` | `character varying(500)` | 地址 |
| `lat` | `numeric(20,10)` | 经度 |
| `lng` | `numeric(20,10)` | 纬度 |
| `zhianfuzeren` | `character varying(50)` | 治安负责人 |
| `zhianshenfenzheng` | `character varying(20)` | 治安负责人身份证 |
| `zhianlianxidianhua` | `character varying(20)` | 治安负责人联系电话 |
| `zhianzhuzhi` | `character varying(500)` | 治安负责人住址 |
| `zerenqu` | `character varying(200)` | 责任区 |
| `shequ` | `character varying(200)` | 社区 |
| `police_org_id` | `integer` | 所属派出所ID |
| `police_org_name` | `character varying(200)` | 所属派出所中文 |
| `neibaodengji_no` | `character varying(20)` | 内保登记编码 |
| `neibaodengji_cn` | `character varying(200)` | 内保登记中文 |
| `gssw_zuzhijigoudaima` | `character varying(200)` | 组织机构代码 |
| `gssw_yingyezhizhao` | `character varying(200)` | 营业执照 |
| `gssw_fazhaoriqi` | `character varying(200)` | 发照日期 |
| `gssw_nashuirenzhonglei` | `character varying(200)` | 纳税人种类 |
| `gssw_youwuzhengzhao_no` | `character varying(10)` | 有无证照 |
| `gssw_youwuzhengzhao_cn` | `character varying(10)` | 有无证照 |
| `gssw_zhuceziben` | `numeric(20,10)` | 注册资本 |
| `gssw_youxiaoqi` | `character varying(20)` | 有效期 |
| `gssw_kaihuyinhang` | `character varying(200)` | 开户银行 |
| `gssw_jibenzhanghao` | `character varying(100)` | 基本账号 |
| `gssw_qitazhanghao` | `character varying(100)` | 其他账号 |
| `gssw_shuiwudengjihao` | `character varying(100)` | 税务登记号 |
| `gssw_dengjishijian` | `character varying(20)` | 登记时间 |
| `gssw_zhuceshijian` | `character varying(20)` | 注册时间 |
| `gssw_zhucedizhi` | `character varying(200)` | 注册地址 |
| `gssw_beizhu` | `character varying(500)` | 备注 |
| `glxx_guanlibumen` | `character varying(200)` | 管理部门 |
| `glxx_fadingdaibiao` | `character varying(50)` | 法定代表人 |
| `glxx_fadingdaibiaoshenfenzheng` | `character varying(20)` | 法定代表身份证 |
| `glxx_fadingdaibiaolianxidianhua` | `character varying(20)` | 法定代表联系电话 |
| `glxx_fadingdaibiaoguojiadiqu` | `character varying(100)` | 法定代表国家地区 |
| `glxx_fadingdaibiaohuzhao` | `character varying(50)` | 法定代表护照 |
| `glxx_fadingdaibiaozhuzhi` | `character varying(200)` | 法定代表住址 |
| `glxx_shequguanzhuleibie` | `character varying(200)` | 社区关注类别 |
| `glxx_neibaoqiyehaodanweizhonglei` | `character varying(200)` | 内保企业号单位种类 |
| `rrzb_congyerenshu` | `integer` | 从业人数 |
| `rrzb_zhengshirenshu` | `integer` | 正式人数 |
| `rrzb_lizhituixiurenshu` | `integer` | 离退休人数 |
| `rrzb_linshirenshu` | `integer` | 临时工人数 |
| `rrzb_xiagangrenshu` | `integer` | 下岗人数 |
| `rrzb_waijirenshu` | `integer` | 外籍人数 |
| `rrzb_xinjiangrenshu` | `integer` | 新疆人数 |
| `rrzb_gangaotairenshu` | `integer` | 港澳台人数 |
| `rrzb_jingunshu` | `integer` | 警棍数 |
| `rrzb_diantaishu` | `integer` | 电台数 |
| `rrzb_qicheshu` | `integer` | 汽车数 |
| `rrzb_fanghushebeishu` | `character varying(200)` | 防护设备数 |
| `rrzb_yejianzhiban` | `character varying(200)` | 夜间值班 |
| `rwjf_qiandingzhianzerenshushijian` | `character varying(200)` | 签订治安责任书时间 |
| `rwjf_youwujifang_no` | `character varying(20)` | 有无技防 |
| `rwjf_youwujifang_cn` | `character varying(20)` | 有无技防 |
| `rwjf_youwujingwushi_no` | `character varying(20)` | 有无警务室 |
| `rwjf_youwujingwushi_cn` | `character varying(20)` | 有无警务室 |
| `rwjf_zhuanzhiminjingshu` | `integer` | 专职民警数 |
| `rwjf_jianzhiminjingshu` | `integer` | 兼职民警数 |
| `rwjf_zhuanzhifuzhushu` | `integer` | 专职辅助人数 |
| `rwjf_zhuanzhibaoweishu` | `integer` | 专职保卫人数 |
| `rwjf_jianzhibaoweishu` | `integer` | 兼职保卫人数 |
| `rwjf_baoweililiangshu` | `integer` | 保卫力量数 |
| `rwjf_baoanshu` | `integer` | 保安数 |
| `rwjf_huweiquanshu` | `integer` | 护卫犬数 |
| `rwjf_sui50baoanshu` | `integer` | 50岁保安人数 |
| `rwjf_gonganwangrenlianshexiangtou` | `character varying(20)` | 公安网联网人脸抓拍摄像头 |
| `rwjf_shexiangtoushu` | `integer` | 摄像头数 |
| `rwjf_neibaocongyerenyuan` | `character varying(200)` | 内保从业人员数 |
| `rwjf_shifoufankongzhongyaomubiao` | `character varying(20)` | 是否反恐重要目标 |
| `swdw_touzidanweixingzhi` | `character varying(200)` | 单位性质 |
| `swdw_touziguojia` | `text` | 投资国家 |
| `shxx_shenherenjinghao` | `character varying(20)` | 审核人警号 |
| `shxx_shenheriqi` | `character varying(20)` | 审核日期 |
| `suoshuqiye` | `character varying(200)` | 所属企业 |
| `column_102` | `integer` |   |
| `fenlei_cn` | `character varying(200)` |   |
| `gssw_jingyingfanwei` | `character varying(500)` |   |
| `jianchen` | `character varying(200)` | 单位简称 |
| `company_type` | `bigint` |   |
| `line` | `character varying(32)` |   |
| `zrmj` | `character varying(32)` |   |
| `subway_id` | `bigint` |   |

### `tbl_base_subway_station`
**描述**: 地铁线路站点关系信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `subway_id` | `bigint` | 线路ID |
| `station_id` | `bigint` | 站点ID |
| `subway_code` | `character varying(32)` | 线路编码 |
| `station_code` | `character varying(64)` | 站点编码 |
| `subway_name` | `character varying(20)` | 线路名称 |
| `station_name` | `character varying(64)` | 站点名称 |
| `order_no` | `integer` | 站点顺序号 |
| `is_transfer` | `boolean` | 是否是换乘站 |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |

### `tbl_base_subway_transfer_affiliation`
**描述**: 地铁换乘站归属线路关系

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `subway_id` | `bigint` | 线路ID |
| `station_id` | `bigint` | 站点ID |
| `subway_code` | `character varying(32)` | 线路编码 |
| `station_code` | `character varying(32)` | 站点编码 |
| `subway_name` | `character varying(20)` | 线路名称 |
| `station_name` | `character varying(64)` | 站点名称 |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |

### `tbl_base_tag`
**描述**: 标签信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(64)` |   |
| `available` | `boolean` |   |
| `tag_key` | `character varying(64)` | 标签key |
| `tag_value` | `character varying(64)` | 标签值 |
| `business_type` | `integer` | 业务类型 |

### `tbl_base_tag_group`
**描述**: 标签分组表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(64)` |   |
| `available` | `boolean` |   |
| `group_name` | `character varying(128)` | 分组名称 |
| `business_type` | `integer` | 业务类型 |

### `tbl_base_tag_group_relation`
**描述**: 标签分组关系表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(64)` |   |
| `available` | `boolean` |   |
| `tag_id` | `bigint` | 标签id |
| `group_id` | `bigint` | 标签分组id |

### `tbl_base_train_schedule`
**描述**: 列车时刻表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `train_code` | `character varying(64)` | 列车编号 |
| `route_code` | `character varying(64)` | 线路编号 |
| `route_name` | `character varying(64)` | 线路名称 |
| `station_code` | `character varying(64)` | 站点编号 |
| `station_name` | `character varying(64)` | 站点名称 |
| `direction` | `integer` | 行驶方向, 1:上行, 2:下行 |
| `type` | `integer` | 类型, 1:到站, 2:离站 |
| `train_time` | `character varying(64)` | 列车时间 |

### `tbl_command_event`
**描述**: 应急指挥事件信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(32)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(32)` |   |
| `available` | `boolean` | 是否有效 |
| `event_name` | `character varying(64)` | 事件名称 |
| `event_time` | `bigint` | 事件发生时间 |
| `event_level` | `integer` | 事件等级 |
| `event_type` | `integer` | 事件类型 |
| `status` | `integer` | 状态 1-未确认 2-指挥中 3-结束 |
| `source_type` | `integer` | 数据来源 1-人工新建 2-风险隐患紧急上报 |
| `source_id` | `bigint` | 数据来源关联id |
| `source_user_id` | `character varying(128)` | 上报人(来源) |
| `description` | `character varying(256)` | 事件描述 |
| `template_id` | `bigint` | 指挥体系模板id |
| `plan_type_id` | `bigint` | 预案类型id |
| `plan_id` | `bigint` | 预案id |
| `plan_name` | `character varying(128)` | 预案名称 |
| `summary` | `character varying(2048)` | 总结 |
| `location_id` | `bigint` | 事件发生地点id |
| `location_name` | `character varying(128)` | 事件发生地点名称 |
| `plan_type_name` | `character varying(128)` | 预案类型名称 |

### `tbl_command_event_attachment`
**描述**: 应急指挥事件附件表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(32)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(32)` |   |
| `available` | `boolean` | 是否有效 |
| `event_id` | `bigint` | 事件id |
| `event_log_id` | `bigint` | 指令记录id |
| `file_url` | `character varying(256)` | 附件url |
| `file_name` | `character varying(128)` | 附件名称 |

### `tbl_command_event_log`
**描述**: 应急指挥事件-指令记录表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(32)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(32)` |   |
| `available` | `boolean` | 是否有效 |
| `event_id` | `bigint` | 事件id |
| `description` | `character varying(256)` | 指令内容 |
| `receiver_array` | `character varying(1024)` | 接收人（逗号分割） |
| `type` | `integer` | 指令类型 1-指令 2-反馈 |
| `create_user_name` | `character varying(128)` | 创建人姓名 |
| `create_org_id` | `bigint` | 创建人组织id |
| `create_org_name` | `character varying(128)` | 创建组织名称 |
| `create_user_duties` | `character varying(128)` | 创建人职位 |

### `tbl_command_event_relation`
**描述**: 应急指挥事件-人员关联表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(32)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(32)` |   |
| `available` | `boolean` | 是否有效 |
| `event_id` | `bigint` | 事件id |
| `emp_id` | `bigint` | 人员id |
| `group_name` | `character varying(32)` | 分组名称 |

### `tbl_command_event_task`
**描述**: 指令任务表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `event_id` | `bigint` | 事件id |
| `command_system_id` | `bigint` | 指挥体系id |
| `task_info` | `character varying(512)` | 指令信息 |
| `complete_status` | `integer` | 指令完成状态(0-未完成，1-已完成) |
| `complete_user_id` | `character varying(32)` | 指令完成人id |
| `feedback_info` | `character varying(512)` | 反馈信息 |
| `order_no` | `integer` | 排序号 |

### `tbl_command_system`
**描述**: 指挥体系表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `role_name` | `character varying(128)` | 角色名称 |
| `job_description` | `character varying(512)` | 岗位职责 |
| `event_id` | `bigint` | 事件id |
| `order_no` | `integer` | 排序号 |

### `tbl_command_system_person`
**描述**: 指挥体系成员表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `emp_id` | `character varying(32)` | 人员id |
| `command_system_id` | `bigint` | 指挥体系id |

### `tbl_command_system_task`
**描述**: 预案指令表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `command_system_id` | `bigint` | 指挥体系id |
| `task_info` | `character varying(512)` | 指令信息 |
| `order_no` | `integer` | 排序号 |

### `tbl_command_task_relation`
**描述**: 指令与人员关系表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `command_event_task_id` | `bigint` | 指令id |
| `emp_id` | `character varying(32)` | 指令接收人id |
| `read_status` | `integer` | 指令已读状态(0-未读，1-已读) |

### `tbl_command_template`
**描述**: 应急指挥体系模板表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(32)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(32)` |   |
| `available` | `boolean` | 是否有效 |
| `template_name` | `character varying(64)` | 模板名称 |
| `group_array` | `character varying(512)` | 分组列表，逗号分割 |

### `tbl_common_article_attachment`
**描述**: 通用文章发布附件信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `relation_id` | `bigint` | 文章id/反馈id |
| `type` | `character varying(32)` | 所属类型（article-文章；feedback-接收信息） |
| `fid` | `character varying(128)` | fid信息 |
| `file_name` | `character varying(128)` | 文件名称 |
| `file_url` | `character varying(256)` | 文件地址 |

### `tbl_common_article_receive`
**描述**: 通用文章签收页面（通报信息，督办信息，督查报告）

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `article_id` | `bigint` | 文章信息id |
| `receive_org_id` | `bigint` | 签收单位id |
| `receive_org_code` | `character varying(32)` | 签收单位编码 |
| `receive_org_name` | `character varying(32)` | 签收单位名称 |
| `receive_emp_id` | `bigint` | 签收人id |
| `receive_emp_name` | `character varying(32)` | 签收人姓名 |
| `receive_time` | `bigint` | 签收时间 |
| `feedback_emp_id` | `bigint` | 反馈人id |
| `feedback_emp_name` | `character varying(128)` | 反馈人姓名 |
| `html_edit_content_id` | `bigint` | 关联的富文本内容id |
| `feedback_title` | `character varying(128)` | 反馈标题 |
| `feedback_time` | `bigint` | 反馈时间 |
| `org_receive_status` | `character varying(32)` | 部门对文章的接收状态（wait_get代签收；has_get-已签收；has_feedback-已反馈） |

### `tbl_common_html_edit`
**描述**: 富文本编辑内容

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `content` | `text` | 内容 |
| `business_type` | `character varying(128)` | 业务类型 |

### `tbl_common_push_article`
**描述**: 通用发布文章信息表（通报信息，督办信息，督查报告）

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `title` | `character varying(128)` | 文章标题 |
| `writer_org_id` | `bigint` | 签发单位id |
| `writer_org_name` | `character varying(64)` | 签发单位名称 |
| `writer_emp_id` | `bigint` | 签发人员id |
| `writer_emp_code` | `character varying(64)` | 签发人员编号 |
| `writer_emp_name` | `character varying(128)` | 签发人员名称 |
| `html_edit_content_id` | `bigint` | 关联的富文本id |
| `push_time` | `bigint` | 发布时间 |
| `receive_num` | `integer` | 签收情况 |
| `feedback_num` | `integer` | 反馈情况 |
| `status` | `character varying(18)` | 文章发布状态（create-创建；has_get-已签收；has_feedback-已反馈） |
| `business_type` | `character varying(32)` | 文章业务类型（notice_all-通报信息，supervise-督办信息，check-督查信息） |
| `push_org_num` | `integer` |   |

### `tbl_comprehensive_statistics_daily`
**描述**: 综合统计

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `total_police_force` | `integer` | 总警力 |
| `total_people_police` | `integer` | 民警 |
| `total_auxiliary_police` | `integer` | 辅警 |
| `mass_prevention_and_treatment` | `integer` | 群防群治 |
| `total_number_of_inspections` | `integer` | 查验总数 |
| `police_link` | `integer` | 警务通 |
| `pda` | `integer` | PDA |
| `interrogation_and_capture` | `integer` | 盘查抓获 |
| `criminal_record_of_drug_abuse` | `integer` | 吸毒前科 |
| `other_violations` | `integer` | 其他违法数 |
| `oz_of_distribution` | `integer` | 101情况下发数 |
| `oz_of_verifications` | `integer` | 101情况核查数 |
| `oz_of_arrests` | `integer` | 101情况抓获数 |
| `pky_of_distribution` | `integer` | 票卡预警情况下发数 |
| `pky_of_verifications` | `integer` | 票卡预警情况核查数 |
| `pky_of_arrests` | `integer` | 票卡预警情况抓获数 |
| `at_large` | `integer` | 在逃 |
| `public_security_temporary_control` | `integer` | 公安监控 |
| `court_trial` | `integer` | 法院临控 |
| `accepting_public_inquiries` | `integer` | 接受群众问询 |
| `pick_up_items` | `integer` | 捡拾物品 |
| `mass_service_others` | `integer` | 群众服务其他 |
| `total_passenger_volume` | `integer` | 总客运量 |
| `passenger_flow` | `integer` | 客流量 |
| `inbound_passenger_flow` | `integer` | 进站客流 |
| `outbound_passenger_flow` | `integer` | 出站客流 |
| `transfer_passenger_flow` | `integer` | 换乘客流 |
| `aj_of_packages` | `integer` | 安检情况过包数 |
| `aj_of_early_warning` | `integer` | 安检情况预警数 |
| `aj_prohibited_items` | `integer` | 安检情况禁带品数 |
| `min_combat_unit_exercise` | `integer` | 最小作战单元演练 |
| `yk_total_number_of_verifications` | `integer` | 疫情防控情况核查总数 |
| `yk_inspections_in_risk_areas` | `integer` | 疫情防控情况风险地区检查数 |
| `yellow_code` | `integer` | 疫情防控情况黄码 |
| `red_code` | `integer` | 疫情防控情况红码 |
| `persuade_to_leave` | `integer` | 疫情防控情况劝离 |
| `train_killing` | `integer` | 疫情防控情况列车消杀情况 |
| `yk_volunteer` | `integer` | 疫情防控情况志愿者 |
| `remarks` | `character varying(1000)` | 备注 |
| `police_org_id` | `bigint` | 关联的组织id(单位) |
| `violations` | `character varying(2000)` | json存储其他违法的信息 |
| `data_time` | `character varying(200)` | 数据时间 |
| `public_number` | `bigint` | 服务群众小计 |
| `clue_sorting` | `character varying(255)` | 线索摸排 |
| `case_investigation` | `character varying(255)` | 案件侦办 |
| `propaganda_mobilization` | `character varying(255)` | 宣传运动员 |
| `inspection_supervision` | `character varying(255)` | 检查督导 |
| `police_org_station_id` | `integer` | 站点id |
| `police_org_name` | `character varying(255)` | 单位名称 |
| `public_security_inspection` | `character varying(10000)` | 客流安检情况 |
| `police_org_station_name` | `character varying(255)` | 站点名称 |
| `tourist_flow` | `integer` | 游客流量(人次) |
| `vehicle` | `integer` | 机动车 |
| `no_vehicle` | `integer` | 非机动车 |
| `bus` | `integer` | 大巴车 |
| `traffic_statistics` | `integer` | 景区流量统计 |
| `station_disinfection_num` | `integer` | վ����ɱ��� |
| `temperature_check_num` | `integer` | �����˿������� |
| `temperature_abnormal_num` | `integer` | �쳣�������� |
| `lan_xin_num` | `integer` | 蓝信 |

### `tbl_comprehensive_statistics_police_station`
**描述**: 综合统计

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `passenger_flow` | `integer` | 总客流量 |
| `inbound_passenger_flow` | `integer` | 进站客流 |
| `outbound_passenger_flow` | `integer` | 出站客流 |
| `transfer_passenger_flow` | `integer` | 换乘客流 |
| `aj_of_packages` | `integer` | 安检情况过包数 |
| `aj_of_early_warning` | `integer` | 安检情况预警数 |
| `aj_prohibited_items` | `integer` | 安检情况禁带品数 |
| `police_org_station_id` | `bigint` | 站点id |
| `police_org_station_name` | `character varying(255)` | 站点名称 |
| `daily_id` | `bigint` | 关联的c\日常数据表id |
| `police_org_id` | `bigint` | 单位id |
| `police_org_name` | `character varying(255)` | 单位名称 |

### `tbl_contraband_inspection`
**描述**: 违禁品查登记信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_time` | `bigint` | 创建时间 |
| `update_time` | `bigint` | 更新时间 |
| `create_user_id` | `character varying(64)` | 创建人 |
| `update_user_id` | `character varying(64)` | 修改人 |
| `available` | `boolean` | 是否可用 |
| `security_inspectors_num` | `integer` | 安检人数 |
| `packages_num` | `integer` | 过包数 |
| `tool_num` | `integer` | 刀具 |
| `simulation_num` | `integer` | 仿真枪 |
| `crossbow_num` | `integer` | 弩 |
| `defibrillator_num` | `integer` | 电击器 |
| `slingshot_num` | `integer` | 弹弓 |
| `baton_num` | `integer` | 甩棍 |
| `finger_tiger_num` | `integer` | 指虎 |
| `handcuffs_num` | `integer` | 手铐 |
| `control_apparatus_others` | `integer` | 其他的管制器具 |
| `explosives_num` | `integer` | 爆炸物品 |
| `inflammable_num` | `integer` | 易燃物品 |
| `hazardous_num` | `integer` | 有毒害物品 |
| `corrosive_num` | `integer` | 腐蚀物品 |
| `radioactive_num` | `integer` | 放射性物品 |
| `pathogens_num` | `integer` | 传染病病原体及医疗废弃物 |
| `forbidden_num` | `integer` | 其他禁带品 |
| `life_tool_num` | `integer` | 生活类刀具 |
| `living_metals_num` | `integer` | 生活类金属 |
| `wooden_stick_num` | `integer` | 木质棍状物品 |
| `lighter_num` | `integer` | 打火机 |
| `match_num` | `integer` | 安全火柴 |
| `balloon_num` | `integer` | 气球 |
| `spray_num` | `integer` | 喷雾 |
| `perfume_num` | `integer` | 香水 |
| `baijiu_num` | `integer` | 白酒 |
| `substances_others` | `integer` | 其他含易燃物质的生活用品 |
| `sub_way_id` | `bigint` | 关联线路id |
| `sub_way_name` | `character varying(128)` | 关联线路名称 |
| `sub_way_station_id` | `bigint` | 关联线路站点ID |
| `sub_way_station_name` | `character varying(64)` | 关联线路站点名称 |
| `police_org_id` | `bigint` | 归属单位id |
| `police_org_name` | `character varying(128)` | 归属单位名称 |
| `data_time` | `bigint` | 数据时间 |

### `tbl_device_group_info`
**描述**: 刷卡闸机组表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(64)` |   |
| `update_time` | `bigint` |   |
| `available` | `boolean` |   |
| `group_name` | `character varying(64)` | 闸机组名 |
| `device_id` | `bigint` | 闸机设备主键 |
| `device_gb_code` | `character varying(64)` | 闸机编码 |
| `device_sort` | `integer` | 闸机顺序 |
| `device_address` | `character varying(64)` | 闸机位置 |
| `station_id` | `bigint` | 站点主键 |
| `station_code` | `character varying(64)` | 站点编码 |
| `station_name` | `character varying(64)` | 站名 |
| `camera_code` | `character varying(64)` | 摄像头编码 |
| `device_agm_code` | `character varying(64)` | AGM识别号 |
| `police_org_id` | `bigint` | 单位主键 |
| `police_org_code` | `character varying(64)` | 单位编码 |
| `police_org_name` | `character varying(64)` | 单位名字 |

### `tbl_device_management`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `device_name` | `character varying(100)` |   |
| `gbcode` | `character varying(100)` |   |
| `device_type` | `bigint` |   |
| `device_type_value` | `character varying(100)` |   |
| `device_dept_id` | `bigint` |   |
| `device_dept_name` | `character varying(100)` |   |
| `device_ip` | `character varying(100)` |   |
| `device_id` | `character varying(100)` |   |
| `device_install_location_id` | `bigint` |   |
| `device_install_location` | `character varying(100)` |   |
| `device_company` | `character varying(100)` |   |
| `device_contact_name` | `character varying(100)` |   |
| `device_contact_phone` | `character varying(100)` |   |
| `device_status` | `integer` |   |
| `device_remark` | `character varying(100)` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `update_user_id` | `character varying(64)` |   |
| `available` | `boolean` |   |

### `tbl_device_warranty`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `warranty_title` | `character varying(100)` |   |
| `warranty_time` | `bigint` |   |
| `device_id` | `bigint` |   |
| `warranty_desc` | `character varying(2048)` |   |
| `warranty_remark` | `character varying(1024)` |   |
| `warranty_images` | `character varying(5120)` |   |
| `warranty_emp_id` | `bigint` |   |
| `warranty_emp_name` | `character varying(100)` |   |
| `feedback_emp_id` | `bigint` |   |
| `feedback_emp_name` | `character varying(100)` |   |
| `feedback_time` | `bigint` |   |
| `feedback_desc` | `character varying(2048)` |   |
| `feedback_images` | `character varying(5120)` |   |
| `feedback_status` | `integer` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `update_user_id` | `character varying(64)` |   |
| `available` | `boolean` |   |

### `tbl_duty_emp`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `police_org_id` | `bigint` | 单位主键 |
| `duty_date` | `character varying(100)` | 日期 天 yyyy-MM-dd" |
| `post_id` | `bigint` | 岗位表主键 |
| `turn_id` | `bigint` | 班次表主键 |
| `area_id` | `bigint` | 单位/站点主键 |
| `emp_id` | `bigint` | 值班人员主键 |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `update_user_id` | `character varying(64)` |   |
| `available` | `boolean` |   |
| `duty_date_time` | `bigint` | 值班日期时间戳 |
| `source_turn_group_id` | `bigint` | 来源班组主键 如果是单个添加 则为-1 |
| `station_area_status` | `integer` | 是否是站区岗位排班 1 是   2 不是 |

### `tbl_duty_emp_location`
**描述**: 勤务管理-人员地点关联表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `emp_id` | `bigint` | 用户ID |
| `location_id` | `bigint` | 签到地点ID |
| `available` | `boolean` | 是否有效 |

### `tbl_duty_emp_shift_detail`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `platoon_group_id` | `bigint` | 排班组Id |
| `shifts_id` | `bigint` | 班次id |
| `to_date` | `character varying(10)` | 排班日期 |
| `week` | `integer` | 星期 |
| `police_emp_id` | `bigint` | 人员Id |
| `police_emp_name` | `character varying(50)` | 人员姓名 |
| `create_time` | `bigint` | 创建时间 |
| `create_user_id` | `character varying(32)` | 创建用户Id |
| `update_time` | `bigint` | 修改时间 |
| `update_user_id` | `character varying(32)` | 修改用户Id |
| `available` | `boolean` | 是否可用 |
| `shifts_detail_id` | `bigint` | 班次明细Id |
| `shift_id` | `bigint` | 轮班Id |
| `content` | `character varying(1000)` | 值班时间 |
| `shift_name` | `character varying(50)` | 轮班名称 |
| `platoon_group_name` | `character varying(255)` | 排班组名称 |

### `tbl_duty_location`
**描述**: 勤务管理-定位地点表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `name` | `character varying(64)` | 签到地点名称 |
| `code` | `character varying(64)` | 编号，站点编号或其他地图元素编号 |
| `lng` | `numeric(10,7)` | 经度 |
| `lat` | `numeric(10,7)` | 纬度 |
| `sign_distance` | `integer` | 签到距离 |
| `available` | `boolean` | 是否有效 |

### `tbl_duty_platoon_group`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `name` | `character varying(50)` | 排班组名称 |
| `police_org_id` | `bigint` | 单位Id |
| `police_org_name` | `character varying(50)` | 单位名称 |
| `create_time` | `bigint` | 创建时间 |
| `create_user_id` | `character varying(32)` | 创建用户Id |
| `update_time` | `bigint` | 修改时间 |
| `update_user_id` | `character varying(32)` | 修改用户Id |
| `available` | `boolean` | 是否可用 |
| `order_no` | `integer` | 排序序号 |
| `type` | `integer` | 排班组类型 1-民警 2-辅警 3-其他 |
| `is_success` | `boolean` | 是否添加成功 |

### `tbl_duty_post`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `police_org_id` | `bigint` | 单位主键 |
| `post_name` | `character varying(100)` | 岗位名 |
| `post_role` | `integer` | 角色 1: 民警； 2: 辅警 |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `update_user_id` | `character varying(64)` |   |
| `available` | `boolean` |   |

### `tbl_duty_post_turn`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `police_org_id` | `bigint` | 单位主键 |
| `post_id` | `bigint` | 岗位主键 |
| `turn_id` | `bigint` | 班次主键 |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `update_user_id` | `character varying(64)` |   |
| `available` | `boolean` |   |

### `tbl_duty_post_turn_group`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `police_org_id` | `bigint` | 单位主键 |
| `turn_group_id` | `bigint` | 岗位ID |
| `area_id` | `bigint` | 站点/单位ID |
| `emp_id` | `bigint` | 人员ID |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `update_user_id` | `character varying(64)` |   |
| `available` | `boolean` |   |

### `tbl_duty_quality`
**描述**: 暗访检查计划

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `date_time` | `bigint` | 数据时间 |
| `police_emp_id` | `bigint` | 警员主键 |
| `police_org_id` | `bigint` | 警员单位 |
| `police_emp_name` | `character varying(20)` | 警员姓名 |
| `police_emp_code` | `character varying(20)` | 警号 |
| `police_emp_phone` | `character varying(20)` | 警员手机号 |
| `police_org_name` | `character varying(20)` | 警员姓名 |
| `type` | `integer` | 异常类型 1: 巡站异常 2: 打卡时间异常 3: 盘查次数过少 4: 超龄盘查 5: 重复盘查 6: 高频盘查 |
| `duty_info` | `text` | 巡站异常 排班信息 |
| `sign_in_info` | `text` | 巡站异常 巡站签到信息 |
| `turn_info` | `text` | 上班时间异常 值班班次信息 |
| `sign_in_work_info` | `text` | 上班时间异常 上下班打卡信息 |
| `pcry_least_required_count` | `integer` | 盘查要求最少次数 |
| `pcry_count` | `integer` | 盘查次数 |
| `pcry_least_info` | `text` | 盘查次数过低异常 盘查信息 |
| `age_low_bound` | `integer` | 低龄高龄盘查异常 年龄下限 |
| `age_high_bound` | `integer` | 低龄高龄盘查异常 年龄上限 |
| `pcry_age_bound_info` | `text` | 低龄高龄盘查异常 盘查信息 |
| `pcry_over_check_count` | `integer` | 重复盘查 重复次数阈值 |
| `pcry_over_check_day` | `integer` | 重复盘查 天数 |
| `pcry_over_check_info` | `text` | 重复盘查 盘查信息 |
| `pcry_high_frequency_hour` | `integer` | 高频盘查 时间范围 |
| `pcry_high_frequency_rate` | `integer` | 高频盘查 占比阈值 |
| `pcry_high_frequence_info` | `text` | 高频盘查 盘查信息 |

### `tbl_duty_quality_pcry_config`
**描述**: 暗访检查计划

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `least_count` | `integer` | 最少盘查次数 |
| `high_frequency_time` | `integer` | 高频检查时长 |
| `high_frequency_rate` | `integer` | 高频检查阈值 |
| `re_check_day` | `integer` | 重复检查天数 |
| `re_check_count` | `integer` | 重复检查次数 |
| `age_low_bound` | `integer` | 年龄下限 |
| `age_high_bound` | `integer` | 年龄上限 |

### `tbl_duty_rule_shift_detail`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `police_emp_id` | `bigint` | 人员Id |
| `police_emp_name` | `character varying(50)` | 人员姓名 |
| `platoon_group_id` | `bigint` | 排班组Id |
| `shift_id` | `bigint` | 轮班Id |
| `shifts_id` | `bigint` | 排班Id |
| `serial_num` | `integer` | 序号 |
| `create_time` | `bigint` | 创建时间 |
| `create_user_id` | `character varying(32)` | 创建用户Id |
| `update_time` | `bigint` | 修改时间 |
| `update_user_id` | `character varying(32)` | 修改用户Id |
| `available` | `boolean` | 是否可用 |
| `police_emp_type` | `integer` | 人员类型 |

### `tbl_duty_shift`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `name` | `character varying(50)` | 轮班名称 |
| `platoon_group_id` | `bigint` | 排班组Id |
| `shifts_id` | `bigint` | 班次Id |
| `create_time` | `bigint` | 创建时间 |
| `create_user_id` | `character varying(32)` | 创建用户Id |
| `update_time` | `bigint` | 修改时间 |
| `update_user_id` | `character varying(32)` | 修改用户Id |
| `available` | `boolean` | 是否可用 |

### `tbl_duty_shifts`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `name` | `character varying(50)` | 班次名称 |
| `type` | `integer` | 班次类型 1-每周七天相同 2-每周七天不同 |
| `platoon_group_id` | `bigint` | 排班组Id |
| `effective_date` | `character varying(10)` | 有效日期 |
| `create_time` | `bigint` | 创建时间 |
| `create_user_id` | `character varying(32)` | 创建用户Id |
| `update_time` | `bigint` | 修改时间 |
| `update_user_id` | `character varying(32)` | 修改用户Id |
| `available` | `boolean` | 是否可用 |

### `tbl_duty_shifts_detail`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `week` | `integer` | 星期 |
| `platoon_group_id` | `bigint` | 排班组Id |
| `shifts_id` | `bigint` | 班次Id |
| `content` | `character varying(1000)` | 值班时间 |
| `serial_num` | `integer` | 序号 |
| `create_time` | `bigint` | 创建时间 |
| `create_user_id` | `character varying(32)` | 创建用户Id |
| `update_time` | `bigint` | 修改时间 |
| `update_user_id` | `character varying(32)` | 修改用户Id |
| `available` | `boolean` | 是否可用 |

### `tbl_duty_sign_in`
**描述**: 勤务管理-签到表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | id |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `emp_id` | `bigint` | 警员ID |
| `police_code` | `character varying(32)` | 警号 |
| `emp_name` | `character varying(32)` | 人员姓名 |
| `id_card` | `character varying(32)` | 身份证 |
| `phone` | `character varying(11)` | 手机号码 |
| `org_type` | `integer` | 组织类型，1分局内，2分局外 |
| `org_code` | `character varying(32)` | 组织编码 |
| `org_name` | `character varying(64)` | 组织名称 |
| `position` | `character varying(32)` | 职位 |
| `sign_type` | `integer` | 签到类型1自动定位，2手动定位 |
| `sign_time` | `bigint` | 签到时间 |
| `station_code` | `bigint` | 签到地点对应站点编号 |
| `station_name` | `character varying(32)` | 签到地点对应站点名称 |
| `lng` | `numeric(10,7)` | 经度 |
| `lat` | `numeric(10,7)` | 纬度 |
| `location_name` | `character varying(32)` | 签到地点名称 |
| `location_id` | `bigint` | 签到点id |
| `available` | `boolean` | 是否有效 |
| `emp_type` | `integer` | 人员类型，1民警、2辅警、3武警，4机构用户，99其他 |
| `sign_img_url` | `character varying(256)` | 手动签到照片地址 |
| `fail_reason_key` | `character varying(64)` | 人工签到原因key |
| `remarks` | `character varying(256)` | 人工签到备注 |
| `operator_key` | `integer` | 运营商字典key 1-联通 2-移动 3-电信 |
| `operator_value` | `character varying(32)` | 运营商字典值 |

### `tbl_duty_turn`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `police_org_id` | `bigint` | 单位主键 |
| `turn_name` | `character varying(100)` | 班次名 |
| `start_time` | `character varying(100)` | 上班时间 |
| `start_day` | `integer` | 上班日 1: 当日   2: 次日 |
| `end_time` | `character varying(100)` | 下班时间 |
| `end_day` | `integer` | 下班日 1: 当日   2: 次日 |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `update_user_id` | `character varying(64)` |   |
| `available` | `boolean` |   |

### `tbl_duty_turn_group`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `police_org_id` | `bigint` | 单位主键 |
| `post_id` | `bigint` | 岗位主键 |
| `group_name` | `character varying(100)` | 班组名称 |
| `station_area_status` | `integer` | 是否站区 1: 是   2: 不是 |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `update_user_id` | `character varying(64)` |   |
| `available` | `boolean` |   |

### `tbl_duty_turn_shift`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `police_org_id` | `bigint` | 单位主键 |
| `guid` | `character varying(36)` | 批次号 |
| `post_id` | `bigint` | 岗位主键 |
| `sort` | `integer` | 第几天 sort |
| `start_day` | `character varying(100)` | 开始日期 天 yyyy-MM-dd |
| `end_day` | `character varying(100)` | 结束日期 天 yyyy-MM-dd |
| `turn_id` | `bigint` | 班次主键 |
| `turn_group_id` | `bigint` | 班组主键 |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `update_user_id` | `character varying(64)` |   |
| `available` | `boolean` |   |
| `length` | `integer` | 规则天数 |

### `tbl_dynamic_message`
**描述**: 事件动态消息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `content` | `character varying(512)` | 消息内容 |
| `event_id` | `bigint` | 事件id |
| `message_type` | `integer` | 消息类型（1-文字，2-图片） |

### `tbl_emergency_plan`
**描述**: 预案信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `plan_name` | `character varying(64)` | 预案名称 |
| `plan_code` | `character varying(64)` | 预案编号 |
| `plan_type` | `character varying(20)` | 预案类型 |

### `tbl_emergency_plan_step`
**描述**: 预案处置步骤

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `plan_id` | `bigint` | 预案ID |
| `setp_no` | `integer` | 步骤序号 |
| `step_content` | `character varying(256)` | 处置内容 |

### `tbl_event_base_info`
**描述**: 事件基础信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `event_title` | `character varying(128)` | 事件标题 |
| `event_type` | `character varying(64)` | 事件类型 |
| `event_time` | `bigint` | 事发时间 |
| `event_status` | `character varying(64)` | 事件状态 |
| `event_description` | `character varying(1024)` | 事件描述 |
| `event_location_code` | `character varying(64)` | 事发地点编号 |
| `event_location_name` | `character varying(64)` | 事发地点名称 |
| `event_position` | `character varying(64)` | 事发部位 |
| `discoverer_code` | `character varying(64)` | 发现人编号 |
| `discoverer_name` | `character varying(64)` | 发现人名称 |
| `police_org_code` | `character varying(64)` | 所属辖区编号 |
| `police_org_name` | `character varying(64)` | 所属辖区名称 |
| `screen_display` | `boolean` | 大屏是否显示 |
| `remark` | `character varying(256)` | 备注 |
| `event_source` | `character varying(64)` | upload:事件上报,issue:下发 |
| `issue_police_org_code` | `character varying(64)` | 下发单位编号 |
| `issue_police_org_name` | `character varying(64)` | 下发单位名称 |
| `handle_result` | `character varying(1024)` | 处理结果 |
| `handle_police_emp_id` | `bigint` | 处理人id |
| `handle_police_emp_name` | `character varying(64)` | 处理人姓名 |
| `handle_police_emp_code` | `character varying(64)` | 处理人编号 |
| `handle_img_url` | `text` | 处理图片，字符串数组 |
| `handle_voice_url` | `character varying(1024)` | 语音URL |
| `feedback_status` | `boolean` | 反馈状态 |

### `tbl_event_extend`
**描述**: 事件拓展信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `event_id` | `bigint` | 事件ID |
| `extend_type` | `character varying(64)` | 拓展信息类型 |
| `extend_content` | `character varying(256)` | 拓展信息内容 |

### `tbl_event_litigant`
**描述**: 事件当事人信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `event_id` | `bigint` | 事件ID |
| `name` | `character varying(64)` | 当事人姓名 |
| `id_card` | `character varying(20)` | 当事人身份证 |
| `phone` | `character varying(20)` | 当事人联系方式 |

### `tbl_exam_question`
**描述**: 考试管理-题目表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `question_bank_id` | `bigint` | 题库ID |
| `question_type` | `character varying(64)` | 题型 |
| `question_stem` | `character varying(1024)` | 题干 |
| `question_answer` | `character varying(64)` | 答案 |
| `question_option` | `text` | 题目选项，json字符串，{“A”:"选项1", "B":"选项B"} |
| `serial` | `integer` | 题序 |

### `tbl_exam_question_bank`
**描述**: 考试管理-题库表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `name` | `character varying(256)` | 题库名称 |
| `description` | `character varying(256)` | 描述 |
| `status` | `character varying(64)` | 状态 |
| `file_url` | `character varying(1024)` | 数据导入文件URL |
| `file_name` | `character varying(256)` | 文件名 |

### `tbl_exam_task`
**描述**: 考试管理-考试任务表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `task_name` | `character varying(256)` | 考试任务名称 |
| `start_time` | `bigint` | 考试开始时间 |
| `end_time` | `bigint` | 考试结束时间 |
| `exam_duration` | `integer` | 考试时长 |
| `score_sync` | `boolean` | 分数是否同步到个人档案 |
| `question_bank_id` | `bigint` | 考试题库ID |
| `total_score` | `integer` | 总分 |
| `passing_score` | `integer` | 合格分数 |
| `single_choice_num` | `integer` | 单选题数量 |
| `single_choice_score` | `integer` | 单选题分数 |
| `multiple_choice_score` | `integer` | 多选题分数 |
| `multiple_choice_num` | `integer` | 多选题数量 |
| `true_false_num` | `integer` | 判断题数量 |
| `true_false_score` | `integer` | 判断题分数 |
| `remark` | `character varying(256)` | 备注 |

### `tbl_exam_task_emp`
**描述**: 考试人员关联表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `task_id` | `bigint` | 考试任务 |
| `task_name` | `character varying(256)` | 考试任务名称 |
| `emp_id` | `bigint` | 人员ID |
| `police_code` | `character varying(10)` | 警号 |
| `police_name` | `character varying(20)` | 姓名 |
| `start_time` | `bigint` | 考试实际开始时间 |
| `end_time` | `bigint` | 考试实际结束时间 |
| `score` | `integer` | 考试分数 |
| `status` | `character varying(64)` | 考试状态，01: 未开始, 02:进行中, 03:合格, 04:不合格 |
| `task_emp_batch_id` | `character varying(64)` | 确认考试批次ID |
| `task_emp_cur_batch_id` | `character varying(64)` | 当前考试批次ID |

### `tbl_exam_task_emp_batch`
**描述**: 考试人员考试批次表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `task_id` | `bigint` | 考试任务 |
| `emp_id` | `bigint` | 人员ID |
| `start_time` | `bigint` | 考试实际开始时间 |
| `end_time` | `bigint` | 考试实际结束时间 |
| `score` | `integer` | 考试分数 |
| `status` | `character varying(64)` | 考试状态，01：进行中，02：确认考试成绩，03：已完成 |
| `pass_exam` | `boolean` | 本次考试是否合格 |

### `tbl_exam_task_emp_question`
**描述**: 考试人员答题记录表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `task_id` | `bigint` | 考试任务ID |
| `emp_id` | `bigint` | 考试人员ID |
| `question_id` | `bigint` | 题目ID |
| `answer` | `character varying(20)` | 作答答案 |
| `answer_right` | `boolean` | 回答正确/错误 |
| `serial` | `integer` | 题序 |
| `task_emp_batch_id` | `bigint` | 考试批次ID |

### `tbl_feedback_info`
**描述**: 用户反馈信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间 |
| `available` | `boolean` | 是否有效 |
| `model_name` | `character varying(128)` | 反馈模块名称 |
| `account` | `character varying(64)` | 反馈人账户名 |
| `name` | `character varying(32)` | 反馈人姓名 |
| `police_code` | `character varying(10)` | 反馈人警号 |
| `feedback_time` | `bigint` | 反馈时间 |
| `content` | `text` | 反馈内容 |
| `images` | `character varying(500)` | 反馈图片 |
| `status` | `integer` | 反馈状态：0未处理、1已回复 |
| `model_code` | `character varying(128)` |   |

### `tbl_feedback_reply`
**描述**: 用户反馈回复

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间 |
| `available` | `boolean` | 是否有效 |
| `feedback_id` | `bigint` | 反馈id |
| `account` | `character varying(64)` | 回复人账户名 |
| `name` | `character varying(32)` | 回复人姓名 |
| `police_code` | `character varying(10)` | 回复人警号 |
| `reply_time` | `bigint` | 回复时间 |
| `content` | `text` | 回复内容 |

### `tbl_flow_alarm`
**描述**: 客流预警数据

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | id |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `subway_id` | `bigint` | 线路ID |
| `station_id` | `bigint` | 站点ID |
| `station_name` | `character varying(64)` | 站点名称 |
| `max_station_flow` | `bigint` | 站点预警最大客流阈值 |
| `current_flow` | `bigint` | 当前客流 |
| `alarm_type` | `character varying(16)` | 客流类型0进站，1出站 |
| `alarm_time` | `bigint` | 预警时间 |
| `alarm_level` | `character varying(64)` | 预警等级 |
| `alarm_image_url` | `character varying(1024)` | 预警图片 |
| `subway_name` | `character varying(64)` | 线路名称 |
| `alarm_end_time` | `bigint` | 预警结束时间 |
| `alarm_status` | `bigint` | 预警状态, 1:预警中，2：预警结束 |
| `alarm_location` | `character varying(64)` | 发生部位 |
| `live_situation` | `character varying(1024)` | 现场情况 |
| `disposal_measure` | `character varying(1024)` | 处理措施 |
| `live_img` | `text` | 现场图片,json字符串 |
| `max_flow` | `bigint` | 客流峰值 |
| `feedback_time` | `bigint` | 反馈时间 |
| `feedback_emp_id` | `bigint` | 反馈人ID |
| `feedback_emp_code` | `character varying(64)` | 反馈人警号 |
| `feedback_emp_name` | `character varying(64)` | 反馈人姓名 |
| `feedback_voice` | `text` | 反馈语音，json字符串 |
| `feedback_status` | `integer` | 反馈状态,0:已反馈, 1:已反馈 |
| `has_issued` | `boolean` | 是否已下发 |
| `police_org_id` | `bigint` | 所属辖区 |
| `issue_time` | `bigint` | 下发时间 |

### `tbl_flow_alarm_issue`
**描述**: 客流预警预警下发

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | id |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `alarm_id` | `bigint` | 预警ID |
| `emp_id` | `bigint` | 警员ID |
| `emp_code` | `character varying(64)` | 警号 |
| `emp_name` | `character varying(64)` | 姓名 |
| `handle_time` | `bigint` | 处理时间 |
| `issue_status` | `integer` | 处理状态 -1 已撤回 1 已下发  2 处理中  3 处理结束   99 已过期 超过客流预警开始时间一段时间后仍然没有被处理 |
| `video_start_time` | `bigint` | 视频开始时间 |
| `video_stop_time` | `bigint` | 视频结束时间 |
| `video_status` | `integer` | 录像状态 0 初始状态未录像  1 录像中   2 录像结束 |
| `video_url` | `character varying(1024)` | 视频地址 |
| `issue_emp` | `character varying(10240)` | 下发人信息 |

### `tbl_flow_alarm_issue_emp`
**描述**: 客流预警下发人员表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_user_id` | `character varying(32)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(32)` |   |
| `update_time` | `bigint` |   |
| `available` | `boolean` |   |
| `alarm_id` | `bigint` | 预警主键 |
| `issue_emp` | `bigint` | 下发人主键 |

### `tbl_flow_alarm_video`
**描述**: 客流预警视频信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | id |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `alarm_id` | `bigint` | 预警ID |
| `device_id` | `bigint` | 设备ID |
| `device_gb_code` | `character varying(256)` | 设备国标码 |
| `video_url` | `character varying(256)` | 视频地址 |
| `video_name` | `character varying(256)` | 视频名称 |

### `tbl_gps_police_car`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `vehicle_id` | `character varying(100)` |   |
| `registration_num` | `character varying(100)` |   |
| `sim` | `character varying(50)` |   |
| `team_name` | `character varying(100)` |   |
| `type_name` | `character varying(100)` |   |
| `data_state` | `character varying(10)` |   |
| `gps_time` | `timestamp(6) without time zone` |   |
| `longitude` | `character varying(100)` |   |
| `latitude` | `character varying(100)` |   |
| `speed` | `character varying(10)` |   |
| `direction` | `character varying(10)` |   |
| `status_word` | `character varying(10)` |   |
| `message_time` | `timestamp(6) without time zone` |   |
| `distance_to_end` | `character varying(50)` |   |
| `write_time` | `timestamp(6) without time zone` |   |
| `center_name` | `character varying(100)` |   |
| `company_name` | `character varying(100)` |   |
| `unit_name` | `character varying(100)` |   |
| `team_code` | `character varying(100)` |   |
| `topic` | `character varying(50)` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |

### `tbl_gps_police_motorcar`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `imei` | `character varying(100)` |   |
| `name` | `character varying(100)` |   |
| `device_type` | `character varying(100)` |   |
| `hphm` | `character varying(100)` |   |
| `gbbh_list` | `character varying(100)` |   |
| `dept_code` | `character varying(100)` |   |
| `dept_name` | `character varying(100)` |   |
| `longitude` | `character varying(100)` |   |
| `latitude` | `character varying(100)` |   |
| `time` | `timestamp(6) without time zone` |   |
| `speed` | `character varying(100)` |   |
| `heading` | `character varying(100)` |   |
| `table_name` | `character varying(100)` |   |
| `op_type` | `character varying(100)` |   |
| `current_ts` | `timestamp(6) without time zone` |   |
| `topic` | `character varying(50)` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |

### `tbl_high_risk_attachment`
**描述**: 高风险附件表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `file_name` | `character varying(256)` | 文件名称 |
| `file_url` | `character varying(256)` | 文件URL |
| `business_id` | `bigint` | 业务ID |

### `tbl_high_risk_passenger`
**描述**: 高风险乘客信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `id_card_no` | `character varying(20)` | 身份证号 |
| `name` | `character varying(20)` | 姓名 |
| `key_person_emp` | `boolean` | 是否是重点关注人员 |
| `risk_type` | `character varying(1024)` | 风险类型, 字符串数组 |
| `evaluation_result` | `character varying(1024)` | 评估结果 |

### `tbl_key_person_alarm_video`
**描述**: 暗访检查计划

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `alarm_id` | `bigint` | 预警主键 |
| `video_url` | `character varying(1024)` | 视频地址 |
| `camera_gb_code` | `character varying(100)` | 摄像头设备编码 |
| `start_time` | `bigint` | 开始时间 |
| `end_time` | `bigint` | 结束时间 |
| `catch_img_url` | `character varying(128)` | 视频截图地址 |

### `tbl_kperson_attachment`
**描述**: 布控相关附件表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `attachment_type` | `integer` | 附件类型，0-布控任务附件，2-布控任务撤控附件，3-布控任务中人员撤控附件，4-重点人员附件 |
| `relation_id` | `bigint` | 业务关联ID |
| `attachment_url` | `character varying(256)` | 附件地址 |
| `attachment_name` | `character varying(256)` | 附件名称 |
| `task_id` | `bigint` | 任务ID |
| `emp_id` | `bigint` | 重点人员ID |

### `tbl_kperson_correlation`
**描述**: 重点人员相关布控信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `emp_id` | `bigint` | 重点人员主键 |
| `correlation_type` | `integer` | 类型 |
| `correlation_content` | `character varying(1024)` | 类型内容 |
| `send_flag` | `boolean` | 是否已发送布控 |
| `dispose_flag` | `boolean` | 布控是否成功 |
| `img_fid` | `character varying(128)` | 图片fid |
| `img_md5` | `character varying(1024)` | 图片MD5 |
| `shang_tang` | `character varying(100)` | 商汤ID |
| `yun_tian` | `character varying(64)` | 云天 |
| `dang_hong` | `character varying(256)` | 当虹关联ID |
| `yi_tu` | `character varying(256)` |   |

### `tbl_kperson_correlation_alarm`
**描述**: 重点人员特性预警信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `algorithm_alarm_id` | `character varying(128)` | 算法预警ID |
| `algorithm_type` | `integer` | 算法类型 |
| `algorithm_repository_id` | `character varying(128)` | 算法布控库ID |
| `algorithm_repository_name` | `character varying(256)` | 算法布控库名称 |
| `alarm_time` | `bigint` | 算法预警时间 |
| `data_time` | `bigint` | 数据采集时间 |
| `receive_time` | `bigint` | 预警接收时间 |
| `device_gb_code` | `character varying(32)` | 设备ID |
| `emp_id` | `bigint` | /重点人员ID |
| `correlation_id` | `bigint` | 重点人员特性ID |
| `correlation_content` | `character varying(1024)` | 重点人员特性内容 |
| `score` | `integer` | 相似度分数 |
| `img_min_url` | `character varying(256)` | 抓拍小图url |
| `img_max_url` | `character varying(256)` | 抓拍大图URL |
| `img_face_rect_x` | `double precision` | 小图在大图中的左上角x坐标 |
| `img_face_rect_y` | `double precision` | 小图在大图中的左上角y坐标 |
| `img_face_rect_width` | `double precision` | 宽度 |
| `img_face_rect_height` | `double precision` | 高度 |
| `img_max_url2` | `character varying(1024)` | 大图2 |
| `correlation_type` | `integer` | 重点人员特性类型 |
| `device_id` | `bigint` | 设备主键ID |
| `device_type` | `integer` | 设备类型 |
| `device_name` | `character varying(256)` | 设备名称 |
| `alarm_place_id` | `bigint` | 预警地点ID |
| `alarm_place_type` | `integer` | 预警地点类型，1-地铁站点，2-车辆 |
| `alarm_place_code` | `character varying(256)` | 预警地点编号 |
| `alarm_place_name` | `character varying(256)` | 预警地点名称 |
| `alarm_place_lat` | `double precision` | 预警地点纬度 |
| `alarm_place_lng` | `double precision` | 预警地点经度 |
| `alarm_vehicle_id` | `bigint` | 预警车辆ID |
| `alarm_vehicle_name` | `character varying(256)` | 预警车辆名称 |
| `alarm_route_id` | `bigint` | 预警线路ID |
| `alarm_route_name` | `character varying(256)` | 预警线路名称 |

### `tbl_kperson_correlation_error`
**描述**: 布控重点人员特性失败信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `algorithm_type` | `integer` | 算法类型 |
| `correlation_id` | `bigint` | 重点人员特性ID |
| `correlation_type` | `integer` | 重点人员特性类型 |
| `correlation_content` | `character varying(256)` | 重点人员特性内容 |
| `error_count` | `integer` | 失败次数 |
| `error_content` | `character varying(1024)` | 失败内容 |

### `tbl_kperson_dispose_img`
**描述**: 重点人员布控图片

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `relation_id` | `bigint` | 关联ID |
| `type` | `integer` | 类型，1全国在逃 |
| `img_url` | `character varying(256)` | 图片链接 |
| `img_fid` | `character varying(256)` | 图片fid |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `img_url2` | `character varying(256)` |   |

### `tbl_kperson_emp`
**描述**: 重点库人员基础信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `name` | `character varying(128)` | 姓名 |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `sex` | `integer` | 性别，0-未知，1-男，2-女 |
| `id_card` | `character varying(256)` | 身份证号 |
| `personnel_code` | `character varying(256)` | 人员编号 |
| `gender` | `character varying(256)` | 性别 |
| `used_name` | `character varying(256)` | 曾用名 |
| `country_of_origin` | `character varying(256)` | 籍贯国籍（地区） |
| `nation` | `character varying(256)` | 民族 |
| `native_place_province_city_county` | `character varying(256)` | 籍贯省市县 |
| `marital_status` | `character varying(256)` | 婚姻状况 |
| `military_service` | `character varying(256)` | 兵役情况 |
| `height` | `character varying(256)` | 身高 |
| `education_level` | `character varying(256)` | 文化程度 |
| `occupation` | `character varying(256)` | 职业 |
| `household_registration_num` | `character varying(256)` | 户号 |
| `relationship_with_householder` | `character varying(256)` | 与户主关系 |
| `registered_permanent_residence` | `character varying(256)` | 户口所在地 |
| `birth_place` | `character varying(256)` | 出生地 |
| `birth_nationality` | `character varying(256)` | 出生地国籍 |
| `birth_place_address` | `character varying(256)` | 出生地详址 |
| `birth_date` | `character varying(256)` | 出生日期 |
| `address` | `character varying(256)` | 住址省市县(区) |
| `address_details` | `character varying(256)` | 住址详址 |
| `other_address` | `character varying(256)` | 其他住址省市县(区) |
| `other_address_detail` | `character varying(256)` | 其他住址详址 |
| `police_name` | `character varying(256)` | 所属派出所名称 |
| `office` | `character varying(256)` | 服务处所 |
| `where_move_in` | `character varying(256)` | 何地迁入 |
| `change_reason` | `character varying(256)` | 变动原因 |
| `previous_record` | `character varying(256)` | 前科情况或现实情况 |
| `other_content` | `character varying(256)` | 其他情况 |

### `tbl_kperson_emp_alarm`
**描述**: 重点人员预警信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `algorithm_alarm_id` | `bigint` | 算法预警ID |
| `algorithm_alarm_time` | `bigint` | 算法预警时间 |
| `data_time` | `bigint` | 数据采集时间 |
| `alarm_receive_time` | `bigint` | 预警接收时间 |
| `device_type` | `integer` | 设备类型 |
| `device_name` | `character varying(256)` | 设备名称 |
| `emp_id` | `bigint` | 重点人员ID |
| `emp_name` | `character varying(256)` | 重点人员名称 |
| `emp_id_card` | `character varying(32)` | 重点人员身份证 |
| `emp_tag` | `character varying(1024)` | 重点人员标签 |
| `correlation_id` | `bigint` | 重点人员特性ID |
| `correlation_type` | `integer` | 重点人员特性类型，0-身份证，2-人脸图片，3-MAC，4-IMSI，5-乘车卡 |
| `correlation_content` | `character varying(256)` | 重点人员特性内容 |
| `algorithm_result` | `character varying(1024)` | 算法结果 |
| `img_min_url` | `character varying(256)` | 抓拍小图url |
| `img_max_url` | `character varying(256)` | 抓拍大图url |
| `img_face_rect_x` | `double precision` | 小图在大图中的左上角x坐标 |
| `img_face_rect_y` | `double precision` | 小图在大图中的左上角y坐标 |
| `img_face_rect_width` | `double precision` | 宽度 |
| `img_face_rect_height` | `double precision` | 高度 |
| `alarm_place_type` | `integer` | 预警地点类型，1-地铁站点，2-车辆 |
| `alarm_place_id` | `bigint` | 预警地点ID |
| `alarm_place_name` | `character varying(256)` | 预警地点名称 |
| `alarm_place_lat` | `double precision` | 预警地点纬度 |
| `alarm_place_lng` | `double precision` | 预警地点经度 |
| `alarm_delay_time` | `bigint` | 预警延迟时间，毫秒 |
| `task_id` | `bigint` | 布控任务Id |
| `task_name` | `character varying(256)` | 布控任务名称 |
| `task_alarm_type` | `integer` | 布控任务处置类型 |
| `task_emp_id` | `bigint` | 布控人员ID |
| `task_emp_name` | `character varying(256)` | 布控人员名称 |
| `task_emp_contact_way` | `character varying(256)` | 布控人员联系方式 |
| `task_org_id` | `bigint` | 布控任务单位 |
| `task_org_name` | `character varying(256)` | 布控单位名称 |
| `alarm_status` | `integer` | 预警状态 |
| `feedback_emp_id` | `bigint` | 反馈人 |
| `feedback_emp_name` | `character varying(64)` | 反馈人名称 |
| `feedback_time` | `bigint` | 反馈时间 |
| `feedback_type` | `character varying(128)` | 反馈方式 |
| `feedback_org_name` | `character varying(128)` | 反馈人所属单位 |
| `feedback_emp_phone` | `character varying(32)` | 反馈人联系方式 |
| `feedback_org_id` | `bigint` | 反馈人所属组织ID |
| `task_reason` | `character varying(1024)` | 布控任务原因 |
| `alarm_place_code` | `character varying(64)` | 预警地点编号 |
| `img_min_url_original` | `character varying(1024)` | 原始小图 |
| `img_max_url_original` | `character varying(1024)` | 原始大图 |
| `route_id` | `bigint` | 线路ID |
| `route_name` | `character varying(256)` | 线路名称 |
| `vehicle_id` | `bigint` | 车辆ID |
| `vehicle_name` | `character varying(256)` | 车辆名称 |
| `task_type` | `integer` | 任务类型，字典SYSTEM_KEY_PERSON_TASK_TYPE，0-个体，1-群体 |
| `task_disposal_guidance` | `character varying(1024)` | 任务处置指引 |
| `task_start_date` | `bigint` | 任务开始日期 |
| `alarm_status_detail` | `integer` | 预警状态下子类型，如果为2-核查放行该子类型则为字典SYSTEM_KEY_PERSON_ALARM_MISINFORMATION_TYPE；如果为4-抓捕，则为0-现场抓获，1-研判抓获 |
| `emp_arrest_time` | `bigint` | 抓获时间 |
| `emp_arrest_org_id` | `bigint` | 抓获单位 |
| `emp_arrest_org_name` | `character varying(128)` | 抓获单位名称 |
| `device_gb_code` | `character varying(255)` | 设备国标码 |
| `img_max_url2` | `character varying(1024)` | 大图2 |
| `device_id` | `bigint` | 设备主键ID |
| `pid` | `character varying(64)` |   |
| `jobid` | `character varying(64)` |   |
| `old_task_id` | `character varying(64)` |   |
| `not_push` | `boolean` | 是否不推送 |
| `not_push_reason` | `character varying(256)` | 不推送原因 |
| `not_push_rule_id` | `bigint` | 预警不推送规则ID |
| `alarm_handle_method` | `integer` | 预警处理方式（预警处置方式为已抓获时会有处理方式可选 1-移送;2-羁押;3-处罚 字典SYSTEM_KEY_PERSON_ALARM_HANDLE_METHOD） |
| `handle_voice` | `text` | 预警语音 |
| `transfer_to_org_name` | `character varying(64)` | 移交单位名称 |

### `tbl_kperson_emp_alarm_receiver`
**描述**: 重点人员预警接收人信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `alarm_id` | `bigint` | 预警ID |
| `receiver_type` | `integer` | 接收类型,1辖区,2全局 |
| `receiver_id_type` | `integer` | 接收人ID类型,1-组织,2-个人 |
| `receiver_id` | `bigint` | 接收人ID |
| `sms_flag` | `boolean` | 是否发送短信 |
| `task_id` | `bigint` | 布控任务ID |
| `task_type` | `integer` | 任务类型，字典SYSTEM_KEY_PERSON_TASK_TYPE，0-个体，1-群体 |

### `tbl_kperson_emp_alarm_receiver_tag`
**描述**: 重点人员预警接收人标签表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `alarm_id` | `bigint` | 预警ID |
| `task_id` | `bigint` | 布控任务ID |
| `tag_key` | `character varying(256)` | 标签类型 |
| `tag_value` | `character varying(256)` | 标签名称 |
| `task_type` | `integer` | 任务类型，字典SYSTEM_KEY_PERSON_TASK_TYPE，0-个体，1-群体 |

### `tbl_kperson_emp_alarm_transfer`
**描述**: 重点人员预警移交反馈记录

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `alarm_id` | `bigint` | （kperson_emp_alarm）人员预警主键id |
| `transfer_to_org_name` | `character varying(128)` | 移交到的单位名称 |
| `transfer_to_org_code` | `character varying(128)` | 移交到的单位编号（备用） |
| `feedback_content` | `character varying(1024)` | 移交反馈内容 |
| `feedback_img_url` | `text` | 图片链接地址，英文逗号分割 |
| `feedback_time` | `bigint` | 反馈时间 |
| `feedback_emp_id` | `bigint` | 反馈人 |
| `feedback_emp_code` | `character varying(32)` | 反馈人编号 |
| `feedback_emp_name` | `character varying(32)` | 反馈人名称 |

### `tbl_kperson_emp_extend`
**描述**: 重点人员扩展信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `emp_id` | `bigint` | 重点人员主键ID |
| `extend_type` | `character varying(128)` | 扩展类型，字典SYSTEM_KEY_PERSON_EXTEND_TYPE |
| `content` | `text` | 扩展信息内容 |

### `tbl_kperson_emp_extend_template`
**描述**: 重点人员扩展信息模板表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `extend_type` | `character varying(128)` | 扩展类型，字典SYSTEM_KEY_PERSON_EXTEND_TYPE |
| `template` | `text` | 模板, json格式, 如：[{"key":"字段名1", "style":"样式, single_text-单行文本框，rich_text-富文本框, time-时间选择器, number-数字输入框", "sort":"排序"}] |
| `name` | `character varying(50)` | 模版名称 |
| `describe` | `text` | 模版说明 |

### `tbl_kperson_emp_out`
**描述**: 第三方人员对应关系

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `mid` | `bigint` | 第三方mid |
| `emp_id` | `bigint` | 重点人员ID |
| `out_id` | `character varying(128)` | 第三方人员ID |

### `tbl_kperson_executor`
**描述**: 重点人员相关执行人

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `business_type` | `character varying(32)` | 业务类型 |
| `business_id` | `bigint` | 业务ID |
| `emp_id` | `bigint` | 人员主键ID |
| `emp_name` | `character varying(64)` | 人员名称 |
| `emp_code` | `character varying(32)` | 人员编号 |

### `tbl_kperson_gather_alarm`
**描述**: 重点人员群体预警信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `is_multi_place` | `boolean` | 是否是多地预警 |
| `start_time` | `bigint` | 预警开始时间，单位毫秒 |
| `end_time` | `bigint` | 预警结束时间，单位毫秒 |
| `place_person` | `integer` | 人数 |
| `place_time` | `integer` | 预警人数触发的时间域 |
| `alarm_place_name` | `character varying(1024)` | 预警地点名称 |
| `alarm_description` | `character varying(1024)` | 预警描述 |
| `task_id` | `bigint` | 任务ID |
| `task_name` | `character varying(256)` | 任务名称 |
| `task_alarm_type` | `integer` | 预警类型，字典SYSTEM_KEY_PERSON_ALARM_TYPE |
| `task_emp_id` | `bigint` | 布控人员ID |
| `task_emp_name` | `character varying(256)` | 布控人员名称 |
| `task_emp_contact_way` | `character varying(256)` | 布控人员联系方式 |
| `task_org_id` | `bigint` | 布控任务单位ID |
| `task_org_name` | `character varying(256)` | 布控单位名称 |
| `task_reason` | `character varying(1024)` | 布控任务原因 |
| `task_disposal_guidance` | `character varying(1024)` | 任务处置指引 |
| `task_place_person` | `integer` | 任务地点人数出现数量 |
| `task_place_time` | `integer` | 任务地点时间域，毫秒 |
| `task_start_date` | `bigint` | 任务开始日期，毫秒 |
| `alarm_place_id` | `bigint` | 预警地点ID |

### `tbl_kperson_gather_alarm_emp`
**描述**: 重点人员群体预警下人员预警详情

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `gather_alarm_id` | `bigint` | 群体预警主键ID |
| `emp_alarm_id` | `bigint` | 人员预警主键ID |

### `tbl_kperson_import_file`
**描述**: 重点人员导入信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `file_name` | `character varying(256)` | 文件名称 |
| `amount` | `integer` |   |

### `tbl_kperson_import_file_detail`
**描述**: 重点人员导入详情信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `file_id` | `bigint` | 导入文件主键ID |
| `name` | `character varying(256)` | 姓名 |
| `type` | `character varying(256)` | 人员类型 |
| `idcard` | `character varying(36)` | 身份证 |
| `case_code` | `character varying(256)` | 案件编号 |
| `mac` | `character varying(256)` |   |
| `imsi` | `character varying(256)` |   |
| `ticket_card` | `character varying(256)` | 乘车卡 |
| `face_img` | `text` | 人脸图片 |

### `tbl_kperson_repository`
**描述**: 重点人员库信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `name` | `character varying(255)` | 库名称 |
| `type` | `integer` | 库类型 |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `describe` | `text` | 描述 |

### `tbl_kperson_repository_emp`
**描述**: 重点库人关系表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `repository_id` | `bigint` | 库ID |
| `emp_id` | `bigint` | 人员ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |

### `tbl_kperson_rule`
**描述**: 布控规则信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `name` | `character varying(256)` | 规则名称 |
| `type` | `character varying(256)` | 规则类型 |
| `content` | `character varying(1024)` | 规则内容 |

### `tbl_kperson_scene`
**描述**: 布控场景基本信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `name` | `character varying(128)` | 场景名称 |

### `tbl_kperson_scene_algorithm`
**描述**: 布控场景算法信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `scene_id` | `bigint` | 场景ID |
| `time_id` | `bigint` | 场景时间ID |
| `algorithm_type` | `integer` | 算法类型 |
| `algorithm_range` | `integer` | 算法阈值幅度 |

### `tbl_kperson_scene_device`
**描述**: 设备场景关系信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `device_id` | `bigint` | 设备主键ID	 |
| `scene_id` | `bigint` | 场景主键ID |

### `tbl_kperson_scene_time`
**描述**: 布控场景时间段信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `scene_id` | `bigint` | 场景ID |
| `start_time` | `integer` | 开始时间，毫秒 |
| `end_time` | `integer` | 结束时间，毫秒 |

### `tbl_kperson_sensitive`
**描述**: 敏感人员

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 唯一主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `id_card` | `character varying(32)` | 身份证号 |
| `mobile_phone` | `character varying(512)` | 手机号码（多个，分割） |
| `plate_no` | `character varying(32)` | 车牌号（多个，分割） |
| `memos` | `character varying(32)` | 备注 |

### `tbl_kperson_task`
**描述**: 布控任务

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `task_name` | `character varying(256)` | 任务名称 |
| `task_reason` | `character varying(1024)` | 布控理由 |
| `task_start_date` | `bigint` | 任务生效日期 |
| `task_end_date` | `bigint` | 任务失效日期 |
| `task_alarm_type` | `integer` | 预警类型 |
| `task_status` | `integer` | 任务状态 |
| `task_org_id` | `bigint` | 布控单位ID |
| `task_org_name` | `character varying(256)` | 布控单位名称 |
| `task_emp_id` | `bigint` | 布控人ID |
| `region_type` | `integer` | 布控区域类型(废弃) |
| `region_num` | `integer` | 布控区域数量 |
| `alarm_police_receive_enable` | `boolean` | 预警是否开启辖区接收 |
| `alarm_police_sms_flag` | `boolean` | 预警辖区接收是否开启短信 |
| `receiver_num` | `integer` | 接收人数量 |
| `kperson_num` | `integer` | 布控人员数量 |
| `kperson_running_num` | `integer` | 布控中人员数量 |
| `kperson_revocation_num` | `integer` | 撤控人员数量 |
| `algorithm_threshold` | `character varying(1024)` | 算法阈值 |
| `task_revocation_time` | `bigint` | 任务撤控时间 |
| `task_revocation_type` | `integer` | 任务撤控类型 |
| `task_revocation_reason` | `character varying(1024)` | 任务撤控原因 |
| `kperson_percent` | `integer` | 重点人员布控进度 |
| `notify_url` | `character varying(1024)` | 预警通知地址 |
| `task_emp_name` | `character varying(256)` | 布控人名称 |
| `task_emp_contact_way` | `character varying(128)` | 布控人联系方式 |
| `allow_bus_region` | `boolean` | 是否允许公交布控 |
| `task_type` | `integer` | 任务类型，字典SYSTEM_KEY_PERSON_TASK_TYPE，0-个体，1-群体 |
| `singleton_place_person` | `integer` | 单个地点人数出现数量 |
| `singleton_place_time` | `integer` | 单个地点时间域，毫秒 |
| `multi_place_person` | `integer` | 多个地点人数出现数量 |
| `multi_place_time` | `integer` | 多个地点时间域，毫秒 |
| `disposal_guidance` | `character varying(1024)` | 处置指引 |
| `allow_subway_region` | `boolean` | 是否地铁站点布控 |
| `allow_other_region` | `boolean` | 是否其他地点布控 |
| `kperson_has_cancle_num` | `integer` | 已取消的人员数量 |
| `kperson_has_time_out_num` | `integer` | 已过期的人员数量 |

### `tbl_kperson_task_emp`
**描述**: 布控任务重点人员信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `task_id` | `bigint` | 布控任务ID |
| `emp_id` | `bigint` | 重点人员ID |
| `emp_name` | `character varying(128)` | 重点人员名称 |
| `emp_status` | `integer` | 重点人员布控状态 |
| `emp_revocation_time` | `bigint` | 重点人员撤控时间 |
| `emp_revocation_type` | `integer` | 重点人员撤控类型 |
| `emp_revocation_reason` | `character varying(1024)` | 重点人员撤控原因 |
| `emp_arrest_time` | `bigint` | 重点人员抓捕时间 |
| `emp_arrest_org_id` | `bigint` | 重点人员抓捕单位 |
| `emp_revocation_source_type` | `integer` | 重点人员撤控来源，0-部级撤控，1-平台撤控 |
| `emp_revocation_type_detail` | `integer` | 撤控类型为抓获时，该值为抓获的类型，0-现场抓获，1-研判抓获 |
| `jobid` | `character varying(64)` |   |
| `pid` | `character varying(64)` |   |

### `tbl_kperson_task_emp_correlation`
**描述**: 布控任务中重点人员布控信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `task_id` | `bigint` | 任务ID |
| `emp_id` | `bigint` | 重点人员ID |
| `correlation_id` | `bigint` | 重点人员属性ID |
| `create_user_id` | `character varying(32)` | 创建人ID |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者ID |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `pid` | `character varying(64)` |   |
| `refid` | `character varying(64)` |   |
| `jobid` | `character varying(64)` |   |

### `tbl_kperson_task_receiver`
**描述**: 布控任务接收人

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `task_id` | `bigint` | 布控任务ID |
| `receiver_type` | `integer` | 接收类型,1辖区,2全局 |
| `receiver_id_type` | `integer` | 接收人ID类型,1组织,2个人,3个人标签 |
| `receiver_id` | `bigint` | 接收人ID |
| `receiver_name` | `character varying(256)` | 接收人名称 |
| `sms_flag` | `boolean` | 是否发送短信 |

### `tbl_kperson_task_receiver_tag`
**描述**: 布控任务接收人标签

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `task_id` | `bigint` | 布控任务ID |
| `tag_key` | `character varying(256)` | 标签类型 |
| `tag_value` | `character varying(256)` | 标签名称 |

### `tbl_kperson_task_region`
**描述**: 布控任务布控范围

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `task_id` | `bigint` | 任务ID |
| `region_type` | `integer` | 范围类型:1-地铁站点，99-其他 |
| `region_id` | `bigint` | 范围ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `jobid` | `character varying(64)` |   |
| `station_id` | `character varying(64)` |   |
| `region_name` | `character varying(256)` | 范围名称 |

### `tbl_kperson_task_rule`
**描述**: 布控任务规则信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `task_id` | `bigint` | 布控任务主键ID |
| `rule_id` | `bigint` | 规则ID |

### `tbl_large_scale_activity`
**描述**: 大型活动

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `name` | `character varying(32)` | 活动名称 |
| `location` | `character varying(32)` | 活动地点 |
| `start_time` | `bigint` | 活动开始时间,unix时间戳,精确到毫秒 |
| `end_time` | `bigint` | 活动结束时间,unix时间戳,精确到毫秒 |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间,unix时间戳,精确到毫秒 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间,unix时间戳,精确到毫秒 |
| `available` | `boolean` | 是否有效 |
| `predict_number` | `integer` | 预计参与人数 |

### `tbl_large_scale_activity_info`
**描述**: 活动填报

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `large_scale_activity_id` | `bigint` | 活动表主键 |
| `police_org_id` | `bigint` | 填报单位ID |
| `police_org_name` | `character varying(64)` | 填报单位名称 |
| `contact_name` | `character varying(32)` | 联系人姓名 |
| `contact_phone` | `character varying(32)` | 联系人电话 |
| `police_num` | `integer` | 出动警力 |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间,unix时间戳,精确到毫秒 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间,unix时间戳,精确到毫秒 |
| `available` | `boolean` | 是否有效 |
| `fill_in_id` | `character varying(64)` | 填报人id |
| `fill_sign` | `boolean` | 活动填报标识 |
| `fill_in_time` | `bigint` | 填报时间 |

### `tbl_law_enforcement_supervision`
**描述**: 执法-视频-通报

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_time` | `bigint` | 创建时间 |
| `update_time` | `bigint` | 更新时间 |
| `create_user_id` | `character varying(200)` | 创建人 |
| `update_user_id` | `character varying(200)` | 更新人 |
| `available` | `boolean` | 是否可用 |
| `company_id` | `bigint` | 单位id |
| `title` | `text` | 标题 |
| `nonstandard_content` | `text` | 内容 |
| `enforcement_time` | `bigint` | 执行时间 |
| `inspection_id` | `bigint` | 督查单位id |
| `type` | `character varying(200)` | "1"执法监督 "2"视频督查 "3"通报信息 |

### `tbl_law_file`
**描述**: 文件

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_time` | `bigint` | 创建时间 |
| `update_time` | `bigint` | 更新时间 |
| `create_user_id` | `character varying(200)` | 创建人 |
| `update_user_id` | `character varying(200)` | 修改人 |
| `file_name` | `character varying(200)` | 文件名 |
| `file_url` | `character varying(200)` | 文件地址 |
| `inspection_id` | `bigint` | 关联id |
| `available` | `boolean` |   |

### `tbl_law_photo`
**描述**: 图片

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_time` | `bigint` | 创建时间 |
| `update_time` | `bigint` | 更新时间 |
| `create_user_id` | `character varying(200)` | 创建人 |
| `update_user_id` | `character varying(200)` | 修改人 |
| `photo_name` | `character varying(200)` | 图片名 |
| `photo_url` | `character varying(200)` | 图片地址 |
| `inspection_id` | `bigint` | 关联id |
| `available` | `boolean` |   |

### `tbl_law_poson`
**描述**: 人员

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_time` | `bigint` | 创建时间 |
| `update_time` | `bigint` | 更新时间 |
| `create_user_id` | `character varying(200)` | 创建人 |
| `update_user_id` | `character varying(200)` | 更新人 |
| `available` | `boolean` | 是否可用 |
| `supervision_id` | `bigint` | 关联id |
| `is_read` | `boolean` | 是否已读 |
| `recive_id` | `bigint` |   |

### `tbl_law_supervision`
**描述**: 执法-视频-通报

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_time` | `bigint` | 创建时间 |
| `update_time` | `bigint` | 更新时间 |
| `create_user_id` | `character varying(200)` | 创建人 |
| `update_user_id` | `character varying(200)` | 更新人 |
| `available` | `boolean` | 是否可用 |
| `inspection_id` | `bigint` | 关联id |
| `supervision_id` | `bigint` | 多选 |

### `tbl_law_video_inspection`
**描述**: 视频-督查

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_time` | `bigint` | 创建时间 |
| `update_time` | `bigint` | 更新时间 |
| `create_user_id` | `character varying(200)` | 创建人 |
| `update_user_id` | `character varying(200)` | 更新人 |
| `available` | `boolean` | 是否可用 |
| `company_id` | `bigint` | 执法单位ID |
| `title` | `text` | 标题 |
| `nonstandard_content` | `text` | 不规范内容 |
| `file` | `text` | 文件 |

### `tbl_long_time_ticket_alarm`
**描述**: ִ绝对耗时过长预警

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(64)` |   |
| `update_time` | `bigint` |   |
| `available` | `boolean` |   |
| `out_station_time` | `bigint` |   |
| `passenger_name` | `character varying(64)` |   |
| `in_station_time` | `character varying(64)` |   |
| `long_time_cost_bound` | `character varying(100)` |   |
| `long_time_count` | `integer` |   |
| `real_time_cost` | `character varying(100)` |   |
| `card_no` | `character varying(64)` |   |
| `long_time_count_bound` | `integer` |   |
| `in_station_id` | `bigint` |   |
| `out_station_id` | `bigint` |   |

### `tbl_message_info`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_user_id` | `character varying(32)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(32)` |   |
| `update_time` | `bigint` |   |
| `available` | `boolean` |   |
| `type` | `character varying(32)` | 消息类型 |
| `business_type` | `character varying(32)` |   |
| `business_id` | `character varying(256)` |   |
| `content` | `character varying(2048)` | 消息通知内容 |
| `send_user_id` | `bigint` |   |
| `send_user_name` | `character varying(64)` |   |
| `send_org_id` | `bigint` |   |
| `send_org_name` | `character varying(256)` |   |

### `tbl_message_notified`
**描述**: 消息阅读记录表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `user_id` | `bigint` | 用户ID |
| `message_id` | `bigint` | 消息ID |
| `read` | `boolean` | 是否已读 |
| `send_msg_enable` | `boolean` | 是否发送短信 |
| `phone` | `character varying(32)` | 手机号码 |

### `tbl_news_rotation`
**描述**: 新闻轮播表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `title` | `character varying(128)` | 标题 |
| `img_path` | `character varying(1024)` | 封面图片路径 |
| `status` | `integer` | 发布状态(0-草稿，1-发布，2-下线) |
| `org_id` | `bigint` | 单位id |
| `org_name` | `character varying(64)` | 单位名称 |

### `tbl_news_rotation_content`
**描述**: 新闻内容表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `type` | `integer` | 内容类型(0-文字，1-图片) |
| `content` | `text` | 新闻内容 |
| `order_no` | `integer` | 排序号 |
| `news_rotation_id` | `bigint` | 新闻id |

### `tbl_nginx_access_log`
**描述**: nginx访问日志

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `log_id` | `character varying(256)` | 日志ID |
| `user_id` | `character varying(32)` | 用户ID |
| `system_id` | `character varying(32)` | 系统ID |
| `client_ip` | `character varying(64)` | 客户端IP |
| `server_ip` | `character varying(64)` | 服务端IP |
| `proxypass` | `character varying(64)` | 代理服务IP |
| `request_time` | `bigint` | 访问时间 |
| `request_method` | `character varying(32)` | 请求方法 |
| `request_status` | `character varying(32)` | 请求状态 |
| `cost_time` | `character varying(32)` | 耗时 |
| `user_agent` | `character varying(1024)` | 客户端信息 |
| `request_uri` | `character varying(1024)` | 请求接口 |
| `referer` | `text` | 请求来源 |
| `request_param` | `text` | 请求参数 |
| `response_body` | `text` | 响应体 |

### `tbl_operate_log`
**描述**: 应用请求日志采集

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `operate_time` | `bigint` | 操作时间 |
| `log_id` | `character varying(256)` | 日志ID |
| `client_ip` | `character varying(256)` | 客户端IP |
| `server_ip` | `character varying(256)` | 服务端IP |
| `server_name` | `character varying(256)` | 服务名称 |
| `source_type` | `character varying(256)` | 来源类型 |
| `user_id` | `character varying(256)` | 用户ID |
| `uri` | `character varying(256)` | 请求资源 |
| `param` | `text` | 请求参数 |
| `cost_ms` | `bigint` | 耗时 |
| `is_sensitive` | `boolean` | 是否是敏感访问 |

### `tbl_opinion_manage`
**描述**: 舆情管理表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `opinion_title` | `text` | 舆情标题 |
| `opinion_source` | `character varying(2)` | 舆情来源（01-苏e行，02-微博，03-12345，04-政府网站咨询投诉(字典type=PUBLIC_OPINION_LATTER_SORUCE)） |
| `opinion_create_time` | `bigint` | 舆情产生时间 |
| `opinion_content` | `text` | 舆情内容 |
| `opinion_in_time` | `bigint` | 舆情接入时间 |
| `opinion_place` | `character varying(32)` | 涉及场所 |
| `station_id` | `bigint` | 事发站点id |
| `involve_user_name` | `character varying(128)` | 涉及人员 |
| `opinion_prefer` | `character varying(2)` | 舆情倾向(01-正面，02-负面，03-中性(字典type=PUBLIC_OPINION_PREFER)) |
| `opinion_type` | `character varying(2)` | 舆情类型(01-投诉，02-表扬，03-求助，04-咨询，05-建议，06-其他(字典type=PUBLIC_OPINION_REFLECT_TYPE)) |
| `mark_time` | `bigint` | 标注时间 |
| `mark_user_id` | `bigint` | 标注人 |
| `mark_status` | `integer` | 标注状态(0-未标注，1-已标注) |
| `subway_id` | `bigint` | 线路id |
| `involve_info` | `text` | 当事人信息 |

### `tbl_passenger_flow_alarm_rule`
**描述**: 客流预警规则

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(64)` |   |
| `update_time` | `bigint` |   |
| `available` | `boolean` |   |
| `station_id` | `bigint` | 站点ID |
| `continuous_count` | `integer` | 连续次数 |
| `least_count` | `integer` | 达到阈值次数 |

### `tbl_passenger_flow_gzm`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `passenger` | `bigint` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202011`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202012`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202101`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202102`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202103`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202104`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202105`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202106`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202107`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202108`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202109`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202110`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202111`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202112`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202201`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202202`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202203`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202204`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202205`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202206`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202207`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202208`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202209`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202210`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202211`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202212`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202301`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202302`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202303`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202304`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202305`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202306`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202307`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202308`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202309`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202310`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202311`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202312`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202401`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202402`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202403`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202404`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202405`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202406`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202407`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202408`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202409`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202410`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202411`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202412`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202501`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202502`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_gzm_device_202503`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `device_id` | `character varying(255)` |   |
| `passenger` | `bigint` |   |
| `police_id` | `character varying(255)` |   |
| `station_id` | `character varying(255)` |   |
| `t1` | `bigint` |   |
| `t15` | `bigint` |   |
| `t30` | `bigint` |   |
| `t5` | `bigint` |   |
| `t60` | `bigint` |   |
| `to_date` | `bigint` |   |

### `tbl_passenger_flow_mac_resident`
**描述**: 乘客平均驻留时长表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键Id |
| `station_id` | `character varying(20)` | 站点Id |
| `to_date` | `bigint` | 创建日期（例如20190830） |
| `total_avg_time` | `bigint` | 平均驻留时间 |
| `mac_count` | `bigint` | mac数量 |
| `create_time` | `bigint` | 采集数据创建时间 |
| `create_user_id` | `character varying(50)` | 创建用户 |
| `update_time` | `bigint` | 数据插入数据库时间 |
| `update_user_id` | `character varying(50)` | 修改用户 |

### `tbl_passenger_flow_mac_resident_202011`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202012`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202101`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202102`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202103`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202104`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202105`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202106`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202107`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202108`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202109`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202110`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202111`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202112`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202201`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202202`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202203`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202204`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202205`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202206`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202207`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202208`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202209`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202210`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202211`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202212`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202301`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202302`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202303`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202304`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202305`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202306`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202307`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202308`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202309`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202310`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202311`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202312`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202401`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202402`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202403`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202404`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202405`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202406`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202407`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202408`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202409`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202410`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202411`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202412`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202501`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202502`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_resident_202503`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_id` | `character varying(20)` |   |
| `to_date` | `bigint` |   |
| `total_avg_time` | `bigint` |   |
| `mac_count` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_waiting`
**描述**: 站台候车乘客组成表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键Id |
| `station_platform_id` | `character varying(50)` | 站台Id |
| `to_date` | `bigint` | 日期 |
| `c_1` | `bigint` | 候车次数1次 |
| `c_2` | `bigint` | 候车次数2次 |
| `c_3` | `bigint` | 候车次数3次 |
| `c_m_3` | `bigint` | 候车次数>3 |
| `create_time` | `bigint` | 创建时间 |
| `create_user_id` | `character varying(50)` | 创建用户 |
| `update_time` | `bigint` | 数据库插入数据时间 |
| `update_user_id` | `character varying(50)` | 修改用户 |

### `tbl_passenger_flow_mac_waiting_2021`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_platform_id` | `character varying(50)` |   |
| `to_date` | `bigint` |   |
| `c_1` | `bigint` |   |
| `c_2` | `bigint` |   |
| `c_3` | `bigint` |   |
| `c_m_3` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_waiting_2023`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_platform_id` | `character varying(50)` |   |
| `to_date` | `bigint` |   |
| `c_1` | `bigint` |   |
| `c_2` | `bigint` |   |
| `c_3` | `bigint` |   |
| `c_m_3` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_waiting_2024`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_platform_id` | `character varying(50)` |   |
| `to_date` | `bigint` |   |
| `c_1` | `bigint` |   |
| `c_2` | `bigint` |   |
| `c_3` | `bigint` |   |
| `c_m_3` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_mac_waiting_2025`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `station_platform_id` | `character varying(50)` |   |
| `to_date` | `bigint` |   |
| `c_1` | `bigint` |   |
| `c_2` | `bigint` |   |
| `c_3` | `bigint` |   |
| `c_m_3` | `bigint` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_time` | `bigint` |   |
| `update_user_id` | `character varying(50)` |   |

### `tbl_passenger_flow_od_date`
**描述**: 线网客流OD-各站点按天统计

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(20)` | 开始站点 |
| `date` | `character varying(8)` | 日期（格式yyyyMMdd） |
| `end_station` | `character varying(20)` | 结束站点 |
| `passengers` | `bigint` | 客流量 |
| `update_time` | `character varying(20)` | 修改时间 |
| `update_user` | `character varying(20)` | 修改用户 |

### `tbl_passenger_flow_od_date_real`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `text` |   |
| `end_station` | `text` |   |
| `passengers` | `bigint` |   |
| `date` | `text` |   |
| `update_time` | `text` |   |
| `update_user` | `text` |   |

### `tbl_passenger_flow_od_top_t30`
**描述**: 线网客流OD-粒度30分钟

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` | 开始站点 |
| `end_station` | `character varying(30)` | 结束站点 |
| `passengers` | `bigint` | 出行人次 |
| `t30` | `integer` | 时间戳/1800 |
| `date` | `character varying(8)` | 日期 |
| `update_time` | `character varying(20)` | 修改时间 |
| `update_user` | `character varying(20)` | 修改用户 |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202009`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202010`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202010_real`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `text` |   |
| `end_station` | `text` |   |
| `passengers` | `bigint` |   |
| `t30` | `bigint` |   |
| `date` | `text` |   |
| `update_time` | `text` |   |
| `update_user` | `text` |   |

### `tbl_passenger_flow_od_top_t30_202011`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202012`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202101`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202102`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202103`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202104`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202105`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202106`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202107`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202108`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202109`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202110`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202111`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202112`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202201`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202202`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202203`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202204`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202205`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202206`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202207`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202208`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202209`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202210`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202211`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202212`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202301`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202302`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202303`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202304`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202305`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202306`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202307`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202308`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202309`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202310`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202311`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202312`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202401`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202402`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202403`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202404`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202405`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202406`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202407`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202408`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202409`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202410`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202411`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202412`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202501`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202502`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_202503`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `passengers` | `bigint` |   |
| `t30` | `integer` |   |
| `date` | `character varying(8)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |
| `timestamp` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t30_real`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `text` |   |
| `end_station` | `text` |   |
| `passengers` | `bigint` |   |
| `t30` | `bigint` |   |
| `date` | `text` |   |
| `update_time` | `text` |   |
| `update_user` | `text` |   |

### `tbl_passenger_flow_od_top_t60`
**描述**: 线网客流OD-粒度60分钟

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202009`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202010`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202010_real`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `text` |   |
| `end_station` | `text` |   |
| `t60` | `bigint` |   |
| `passengers` | `bigint` |   |
| `date` | `text` |   |
| `update_time` | `text` |   |
| `update_user` | `text` |   |

### `tbl_passenger_flow_od_top_t60_202011`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202012`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202101`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202102`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202103`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202104`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202105`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202106`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202107`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202108`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202109`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202110`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202111`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202112`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202201`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202202`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202203`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202204`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202205`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202206`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202207`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202208`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202209`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202210`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202211`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202212`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202301`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202302`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202303`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202304`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202305`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202306`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202307`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202308`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202309`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202310`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202311`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202312`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202401`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202402`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202403`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202404`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202405`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202406`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202407`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202408`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202409`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202410`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202411`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202412`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202501`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202502`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_202503`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `character varying(30)` |   |
| `end_station` | `character varying(30)` |   |
| `date` | `character varying(8)` |   |
| `passengers` | `bigint` |   |
| `t60` | `integer` |   |
| `timestamp` | `character varying(20)` |   |
| `update_time` | `character varying(20)` |   |
| `update_user` | `character varying(20)` |   |

### `tbl_passenger_flow_od_top_t60_real`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `start_station` | `text` |   |
| `end_station` | `text` |   |
| `t60` | `bigint` |   |
| `passengers` | `bigint` |   |
| `date` | `text` |   |
| `update_time` | `text` |   |
| `update_user` | `text` |   |

### `tbl_passenger_flow_platform_plan`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `arrive_time` | `bigint` |   |
| `available` | `boolean` |   |
| `create_time` | `bigint` |   |
| `create_user_id` | `character varying(255)` |   |
| `platform_name` | `character varying(255)` |   |
| `station_platform_id` | `character varying(255)` |   |
| `to_date` | `bigint` |   |
| `update_time` | `character varying(255)` |   |
| `update_user_id` | `character varying(255)` |   |

### `tbl_passenger_flow_station_in_out`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `station_id` | `character varying(255)` |   |
| `date` | `character varying(255)` |   |
| `passenger_avginout` | `double precision` |   |
| `passenger_in` | `bigint` |   |
| `passenger_inout` | `bigint` |   |
| `passenger_out` | `bigint` |   |
| `t15` | `character varying(255)` |   |
| `t30` | `character varying(255)` |   |
| `t5` | `character varying(255)` |   |
| `t60` | `character varying(255)` |   |
| `timestamp` | `character varying(255)` |   |
| `update_time` | `character varying(255)` |   |

### `tbl_passenger_flow_station_in_out_date`
**描述**: 线网站点客流-进出站-客流量-日统计

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `station_id` | `character varying(20)` | 站点 |
| `date` | `character varying(8)` | 日期（格式yyyyMMdd） |
| `passenger_in` | `bigint` | 站点客流进站量 |
| `passenger_inout` | `bigint` | 站点客流进站+出站量 |
| `passenger_inouttrans` | `double precision` | 站点客流乘降量 |
| `passenger_out` | `bigint` | 站点客流出站量 |
| `passenger_trans` | `double precision` | 站点换乘量 |
| `update_time` | `character varying(20)` | 修改时间 |
| `update_user` | `character varying(20)` | 修改用户 |

### `tbl_passenger_flow_station_in_out_date_real`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `station_id` | `text` |   |
| `passenger_in` | `bigint` |   |
| `passenger_out` | `bigint` |   |
| `passenger_inout` | `bigint` |   |
| `passenger_trans` | `bigint` |   |
| `passenger_inouttrans` | `bigint` |   |
| `date` | `text` |   |
| `update_time` | `text` |   |
| `update_user` | `text` |   |

### `tbl_passenger_flow_station_in_out_max_t30_date`
**描述**: 线网站点客流-最大进出站-最大客流量-粒度30分钟

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `station_id` | `character varying(20)` | 站点 |
| `passenger_in` | `bigint` | 站点客流进站量 |
| `passenger_out` | `bigint` | 站点客流出站量 |
| `passenger_inout` | `bigint` | 站点客流进站+出站量 |
| `date` | `character varying(8)` | 日期（格式yyyyMMdd） |
| `update_time` | `character varying(20)` | 修改时间 |
| `update_user` | `character varying(20)` | 修改用户 |
| `passenger_intout` | `bigint` |   |

### `tbl_passenger_flow_station_in_out_max_t30_date_real`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `station_id` | `text` |   |
| `passenger_in` | `bigint` |   |
| `passenger_out` | `bigint` |   |
| `passenger_inout` | `bigint` |   |
| `date` | `text` |   |
| `update_time` | `text` |   |
| `update_user` | `text` |   |

### `tbl_passenger_flow_station_in_out_real`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `station_id` | `character varying(255)` |   |
| `date` | `character varying(255)` |   |
| `passenger_avginout` | `double precision` |   |
| `passenger_in` | `bigint` |   |
| `passenger_inout` | `bigint` |   |
| `passenger_out` | `bigint` |   |
| `t15` | `character varying(255)` |   |
| `t30` | `character varying(255)` |   |
| `t5` | `character varying(255)` |   |
| `t60` | `character varying(255)` |   |
| `timestamp` | `character varying(255)` |   |
| `update_time` | `character varying(255)` |   |

### `tbl_passenger_flow_station_in_out_t15`
**描述**: 线网站点客流-进出站-客流量

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `station_id` | `character varying(20)` | 站点 |
| `passenger_in` | `bigint` | 站点客流进站量 |
| `passenger_out` | `bigint` | 站点客流出站量 |
| `timestamp` | `bigint` | t15对应的时间戳 |
| `passenger_inout` | `bigint` | 站点客流进站+出站量 |
| `t15` | `character varying(20)` | 时间粒度为15分钟 |
| `passenger_avginout` | `double precision` | 站点客流平均进站+出站量 |
| `date` | `character varying(8)` | 日期（格式yyyyMMdd） |
| `update_time` | `character varying(20)` | 修改时间 |
| `update_user` | `character varying(20)` | 修改用户 |

### `tbl_passenger_flow_station_in_out_t15_real`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `station_id` | `text` |   |
| `t15` | `text` |   |
| `passenger_in` | `bigint` |   |
| `passenger_out` | `bigint` |   |
| `passenger_inout` | `bigint` |   |
| `date` | `text` |   |
| `update_time` | `text` |   |
| `update_user` | `text` |   |

### `tbl_passenger_flow_station_in_out_t30`
**描述**: 线网站点客流-进出站-客流量

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `station_id` | `character varying(20)` | 站点 |
| `passenger_in` | `bigint` | 站点客流进站量 |
| `passenger_out` | `bigint` | 站点客流出站量 |
| `timestamp` | `bigint` | t30对应的时间戳 |
| `passenger_inout` | `bigint` | 站点客流进站+出站量 |
| `t30` | `character varying(20)` | 时间粒度为30分钟 |
| `passenger_avginout` | `double precision` | 站点客流平均进站+出站量 |
| `date` | `character varying(8)` | 日期（格式yyyyMMdd） |
| `update_time` | `character varying(20)` | 修改时间 |
| `update_user` | `character varying(20)` | 修改用户 |
| `t15` | `character varying(20)` |   |

### `tbl_passenger_flow_station_in_out_t30_real`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `station_id` | `text` |   |
| `t30` | `text` |   |
| `passenger_in` | `bigint` |   |
| `passenger_out` | `bigint` |   |
| `passenger_inout` | `bigint` |   |
| `date` | `text` |   |
| `update_time` | `text` |   |
| `update_user` | `text` |   |

### `tbl_passenger_flow_station_in_out_t5`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `station_id` | `text` |   |
| `passenger_in` | `bigint` |   |
| `passenger_out` | `bigint` |   |
| `timestamp` | `bigint` |   |
| `passenger_inout` | `bigint` |   |
| `t5` | `text` |   |
| `passenger_avginout` | `double precision` |   |
| `date` | `text` |   |
| `update_time` | `text` |   |
| `update_user` | `text` |   |

### `tbl_passenger_flow_station_in_out_t5_real`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `station_id` | `text` |   |
| `passenger_in` | `bigint` |   |
| `passenger_out` | `bigint` |   |
| `timestamp` | `bigint` |   |
| `passenger_inout` | `bigint` |   |
| `t5` | `text` |   |
| `passenger_avginout` | `double precision` |   |
| `date` | `text` |   |
| `update_time` | `text` |   |
| `update_user` | `text` |   |

### `tbl_passenger_flow_station_in_out_t60`
**描述**: 线网站点客流-进出站-客流量

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `station_id` | `character varying(20)` | 站点 |
| `passenger_in` | `bigint` | 站点客流进站量 |
| `passenger_out` | `bigint` | 站点客流出站量 |
| `timestamp` | `bigint` | t60对应的时间戳 |
| `passenger_inout` | `bigint` | 站点客流进站+出站量 |
| `t60` | `character varying(20)` | 时间粒度为60分钟 |
| `passenger_avginout` | `double precision` | 站点客流平均进站+出站量 |
| `date` | `character varying(8)` | 日期（格式yyyyMMdd） |
| `update_time` | `character varying(20)` | 修改时间 |
| `update_user` | `character varying(20)` | 修改用户 |

### `tbl_passenger_flow_station_in_out_t60_real`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `station_id` | `text` |   |
| `t60` | `text` |   |
| `passenger_in` | `bigint` |   |
| `passenger_out` | `bigint` |   |
| `passenger_inout` | `bigint` |   |
| `date` | `text` |   |
| `update_time` | `text` |   |
| `update_user` | `text` |   |

### `tbl_passenger_flow_station_trans`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `station_id` | `character varying(255)` |   |
| `date` | `character varying(255)` |   |
| `passengers` | `double precision` |   |
| `update_time` | `character varying(255)` |   |
| `update_user` | `character varying(255)` |   |

### `tbl_passenger_flow_station_trans_real`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `station_id` | `text` |   |
| `passengers` | `bigint` |   |
| `date` | `text` |   |
| `update_time` | `text` |   |
| `update_user` | `text` |   |

### `tbl_passenger_flow_subway_station`
**描述**: 需要客流预警的地铁线路站点

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `subway_id` | `bigint` | 线路ID |
| `station_id` | `bigint` | 站点ID |
| `subway_code` | `character varying(32)` | 线路编码 |
| `station_code` | `character varying(32)` | 站点编码 |
| `subway_name` | `character varying(20)` | 线路名称 |
| `station_name` | `character varying(64)` | 站点名称 |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |

### `tbl_passenger_flow_total_in_out`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `date` | `character varying(255)` |   |
| `passenger_avginout` | `double precision` |   |
| `passenger_in` | `bigint` |   |
| `passenger_inout` | `bigint` |   |
| `passenger_out` | `bigint` |   |
| `t15` | `character varying(255)` |   |
| `t30` | `character varying(255)` |   |
| `t5` | `character varying(255)` |   |
| `t60` | `character varying(255)` |   |
| `timestamp` | `bigint` |   |
| `update_time` | `character varying(255)` |   |
| `update_user` | `character varying(255)` |   |

### `tbl_passenger_flow_total_in_out_date`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `date` | `character varying(255)` |   |
| `passenger_in` | `bigint` |   |
| `passenger_inout` | `bigint` |   |
| `passenger_inouttrans` | `bigint` |   |
| `passenger_out` | `bigint` |   |
| `passenger_trans` | `bigint` |   |
| `update_time` | `character varying(255)` |   |
| `update_user` | `character varying(255)` |   |

### `tbl_passenger_flow_total_in_out_date_real`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `passenger_in` | `bigint` |   |
| `passenger_out` | `bigint` |   |
| `passenger_inout` | `bigint` |   |
| `passenger_trans` | `bigint` |   |
| `passenger_inouttrans` | `bigint` |   |
| `date` | `text` |   |
| `update_time` | `text` |   |
| `update_user` | `text` |   |

### `tbl_passenger_flow_total_in_out_max_t30_date`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `date` | `character varying(255)` |   |
| `passenger_in` | `character varying(255)` |   |
| `passenger_inout` | `character varying(255)` |   |
| `passenger_out` | `character varying(255)` |   |
| `update_time` | `character varying(255)` |   |
| `update_user` | `character varying(255)` |   |

### `tbl_passenger_flow_total_in_out_max_t30_date_real`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `passenger_in` | `bigint` |   |
| `passenger_out` | `bigint` |   |
| `passenger_inout` | `bigint` |   |
| `date` | `text` |   |
| `update_time` | `text` |   |
| `update_user` | `text` |   |

### `tbl_passenger_flow_total_in_out_real`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `passenger_in` | `bigint` |   |
| `passenger_out` | `bigint` |   |
| `timestamp` | `bigint` |   |
| `passenger_inout` | `bigint` |   |
| `t5` | `text` |   |
| `t15` | `text` |   |
| `t30` | `text` |   |
| `t60` | `text` |   |
| `passenger_avginout` | `double precision` |   |
| `date` | `text` |   |
| `update_time` | `text` |   |
| `update_user` | `text` |   |

### `tbl_passenger_flow_yidong`
**描述**: 移动客流数据表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `station_id` | `bigint` | 站点ID |
| `station_code` | `character varying(32)` | 站点编号 |
| `station_name` | `character varying(64)` | 站点名称 |
| `passenger_num` | `bigint` | 客流量 |
| `flow_time` | `character varying(64)` | 客流时间 |

### `tbl_performance_file`
**描述**: 绩效文件表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `performance_item_id` | `bigint` | 绩效考核项id |
| `file_name` | `character varying(128)` | 文件名称 |
| `file_path` | `character varying(512)` | 文件路径 |
| `check_time` | `character varying(32)` | 考核时间 |

### `tbl_performance_form`
**描述**: 绩效填报表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `performance_item_id` | `bigint` | 一级考核项id |
| `check_time` | `character varying(32)` | 考核时间 |
| `status` | `integer` | 填报状态(0-未填报，1-已填报) |

### `tbl_performance_item`
**描述**: 绩效考核项表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `item_name` | `character varying(32)` | 考核项名称 |
| `parent_item_id` | `bigint` | 父考核项id |
| `check_org_id` | `bigint` | 考核单位 |
| `is_total` | `integer` | 是否计入总分(0-否，1-是) |
| `is_conversion` | `integer` | 是否需要折算(0-否，1-是) |
| `score` | `double precision` | 考核项满分分数 |
| `remark` | `character varying(512)` | 备注说明 |

### `tbl_performance_org`
**描述**: 被考核单位表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `performance_item_id` | `bigint` | 绩效考核项id |
| `org_id` | `bigint` | 被考核单位id |

### `tbl_performance_score`
**描述**: 绩效分数表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `performance_item_id` | `bigint` | 绩效考核项id |
| `score` | `double precision` | 考核分数 |
| `org_id` | `bigint` | 被考核单位id |
| `performance_form_id` | `bigint` | 绩效填报表id |

### `tbl_person_group`
**描述**: 人员分组表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `group_name` | `character varying(64)` | 分组名称 |

### `tbl_person_info`
**描述**: 分组人员信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `person_group_id` | `bigint` | 人员分组表id |
| `person_id` | `character varying(128)` | 人员id |
| `person_name` | `character varying(32)` | 人员姓名 |

### `tbl_personnel_attention`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `dispose_time` | `bigint` | 处置时间 |
| `attention_type` | `smallint` | 关注方式 1(见面核查)、2(监控关注)、3(便衣贴靠)、4(出警跟防)、99(其他) |
| `warning_sources` | `smallint` | 预警来源 1(101预警)、2(票卡预警)、3(盘查)、4(其他) |
| `personnel_type` | `smallint` | 人员类型  1(在苏新疆人)、2(涉恐人员)、3(精神病肇事肇祸)、4(个人扬言极端) 、99(其他) |
| `police_org_id` | `bigint` | 处置单位ID |
| `police_org_name` | `character varying(64)` | 处置单位名称 |
| `attention_num` | `integer` | 关注对象人数 |
| `in_station_code` | `character varying(32)` | 进站站点编号 |
| `in_station_name` | `character varying(64)` | 进站站点名称 |
| `out_station_code` | `character varying(32)` | 出站站点编号 |
| `out_station_name` | `character varying(64)` | 出站站点名称 |
| `handover_police_org_id` | `bigint` | 交接单位ID |
| `handover_police_org_name` | `character varying(64)` | 交接单位名称 |
| `handover_station_code` | `character varying(32)` | 交接站点编号 |
| `handover_station_name` | `character varying(64)` | 交接站点名称 |
| `handover_time` | `bigint` | 交接时间 |
| `name` | `character varying(32)` | 姓名 |
| `id_no` | `character varying(18)` | 身份证 |
| `phone` | `character varying(32)` | 手机号 |
| `image_resource` | `text` | 现场图片 |
| `remark` | `character varying(255)` | 备注 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `in_subway_id` | `bigint` | 进站线路ID |
| `out_subway_id` | `bigint` | 出战线路ID |
| `handover_subway_id` | `bigint` | 交接线路ID |

### `tbl_personnel_captured`
**描述**: 人员抓捕情况

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `name` | `character varying(32)` | 抓获人员姓名 |
| `id_no` | `character varying(18)` | 抓获人员身份证 |
| `phone` | `character varying(32)` | 手机号 |
| `police_org_id` | `bigint` | 抓获单位ID |
| `police_org_name` | `character varying(64)` | 抓获单位名称 |
| `warning_sources` | `smallint` | 预警来源 1(101预警)、2(票卡预警)、3(盘查)、4(其他) |
| `capture_type` | `smallint` | 抓获类型 1(全国在逃)、2(公安临控)、3(其他) |
| `capture_site` | `character varying(32)` | 抓获地点 |
| `capture_date` | `bigint` | 抓获时间 |
| `process_result` | `smallint` | 处理结果  1(拘留)、2(移交) |
| `process_result_detail` | `text` | 处理结果详情 |
| `turn_over_org` | `character varying(64)` | 移交单位 |
| `post_process_result` | `smallint` | 后续处理 1(行政拘留)、2(刑事拘留)、3(取保候审)、4(排除嫌疑)，5(放行)、6(不予处罚)、99(其他) |
| `image_resource` | `text` | 现场图片 |
| `remark` | `character varying(255)` | 备注 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `co_organizer` | `character varying(255)` | 协助抓获单位 |

### `tbl_plan_dictionary`
**描述**: 预案模块——预案具体字段表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 唯一主键ID |
| `create_time` | `bigint` | 创建时间 |
| `update_time` | `bigint` | 更新时间 |
| `create_user_id` | `character varying(64)` | 创建人 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `available` | `boolean` | 是否有效 |
| `field_id` | `bigint` | 字段ID |
| `name` | `character varying(64)` | 名 |
| `sort` | `integer` | 排序 |
| `description` | `character varying(256)` | 描述 |
| `p_id` | `bigint` | 父ID |

### `tbl_plan_field`
**描述**: 预案模块——基础信息字段表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 唯一主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `name` | `character varying(64)` | 中文名 |
| `css_type` | `character varying(32)` | 单选o/多选m |

### `tbl_plan_info`
**描述**: 预案模块——预案信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 唯一主键ID |
| `create_time` | `bigint` | 创建时间 |
| `update_time` | `bigint` | 更新时间 |
| `create_user_id` | `character varying(64)` | 创建人 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `available` | `boolean` | 是否有效 |
| `name` | `character varying(100)` | 名称 |
| `kind_value` | `character varying(50)` | 预案类别值 |
| `level` | `character varying(50)` | 预案等级值 |
| `source_unit_id` | `character varying(70)` | 来源部门id |
| `source_unit_name` | `character varying(70)` | 来源部门名称 |
| `type_value` | `character varying(50)` | 预案类型值 |
| `create_user_name` | `character varying(50)` | 创建人用户名 |
| `alterable_content` | `text` | 内容字段json |
| `follow_person` | `text` | 关注人员json |
| `secret` | `boolean` | 是否加密 |
| `model_name` | `character varying(255)` | 模板名 |
| `kind_id` | `bigint` | 预案类别id |
| `type_id` | `bigint` | 预案类型id |
| `level_id` | `bigint` | 预案级别id |

### `tbl_plan_knowledge`
**描述**: 预案模块——知识库

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 唯一主键ID |
| `create_time` | `bigint` | 创建时间 |
| `update_time` | `bigint` | 更新时间 |
| `create_user_id` | `character varying(64)` | 创建人 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `available` | `boolean` | 是否有效 |
| `name` | `character varying(100)` | 知识名称 |
| `kind_value` | `character varying(50)` | 类别 |
| `type_value` | `character varying(50)` | 类型 |
| `source_unit_id` | `character varying(50)` | 来源部门id |
| `source_unit_name` | `character varying(50)` | 来源部门名称 |
| `content` | `text` | 内容 |
| `create_user_name` | `character varying(255)` | 创建人 |
| `kind_id` | `bigint` | 类别id |
| `type_id` | `bigint` | 类型id |

### `tbl_plan_model`
**描述**: 预案模块——模板

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 唯一主键ID |
| `create_time` | `bigint` | 创建时间 |
| `update_time` | `bigint` | 更新时间 |
| `create_user_id` | `character varying(64)` | 创建人 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `available` | `boolean` | 是否有效 |
| `name` | `character varying(128)` | 模板名称 |
| `source_unit_id` | `character varying(64)` | 来源部门id |
| `source_unit_name` | `character varying(64)` | 来源部门名称 |
| `create_user_name` | `character varying(64)` | 创建人 |
| `alterable_content` | `text` | 可变字段json |
| `plan_type` | `text` | 预案类型 |

### `tbl_police_criminal_running`
**描述**: 在逃人员

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 信息主键编号 |
| `relation_id` | `character varying(100)` | 关联ID |
| `criminal_accent` | `character varying(24)` | 口音 |
| `criminal_accent_cn` | `character varying(128)` | 口音(中文) |
| `criminal_age_max` | `double precision` | 年龄上限 |
| `criminal_age_min` | `double precision` | 年龄下限 |
| `criminal_alias` | `character varying(100)` | 曾用名 |
| `criminal_approve_emp` | `character varying(50)` | 在逃审批人 |
| `criminal_arrest_code` | `character varying(45)` | 通缉令编号 |
| `criminal_arrest_level` | `character varying(4)` | 通缉级别代码 |
| `criminal_arrest_level_cn` | `character varying(128)` | 通缉级别代码(中文) |
| `criminal_birthdate` | `bigint` | 出生日期 |
| `criminal_body_flag` | `character varying(200)` | 体表标记描述 |
| `criminal_bu_du_bu_flag` | `character varying(2)` | 部督捕判断标识 |
| `criminal_bu_du_bu_flag_cn` | `character varying(128)` | 部督捕判断标识(中文) |
| `criminal_code` | `character varying(23)` | 在逃人员编号 |
| `criminal_common_identity_type` | `character varying(6)` | 常用证件代码 |
| `criminal_common_identity_type_cn` | `character varying(128)` | 常用证件代码(中文) |
| `criminal_dead_time` | `bigint` | 死亡时间 |
| `criminal_dna` | `character varying(23)` | 在逃人员_DNA编号 |
| `criminal_domicile_place` | `character varying(150)` | 户籍地址_地址名称 |
| `criminal_domicile_place_district` | `character varying(24)` | 户籍地址_行政区划代码 |
| `criminal_domicile_place_district_cn` | `character varying(128)` | 户籍地址_行政区划代码(中文) |
| `criminal_domicile_place_police` | `character varying(24)` | 户籍地公安机关机构代码 |
| `criminal_domicile_place_police_cn` | `character varying(128)` | 户籍地公安机关机构代码(中文) |
| `criminal_domicile_place_province` | `character varying(24)` | 籍贯省市县代码 |
| `criminal_domicile_place_province_cn` | `character varying(128)` | 籍贯省市县代码(中文) |
| `criminal_fingerprint_code` | `character varying(35)` | 十指指纹编号 |
| `criminal_hand_over_flag` | `character varying(2)` | 移交标识 |
| `criminal_hand_over_flag_cn` | `character varying(128)` | 移交标识(中文) |
| `criminal_height_max` | `double precision` | 身高上限 |
| `criminal_height_min` | `double precision` | 身高下限 |
| `criminal_id_card` | `character varying(30)` | 证件号码 |
| `criminal_name` | `character varying(50)` | 姓名 |
| `criminal_nation` | `character varying(4)` | 民族代码 |
| `criminal_nation_cn` | `character varying(128)` | 民族代码(中文) |
| `criminal_nationality_code` | `character varying(6)` | 国籍代码 |
| `criminal_nationality_code_cn` | `character varying(128)` | 国籍代码(中文) |
| `criminal_nick_name` | `character varying(50)` | 别名、绰号 |
| `criminal_present_address` | `character varying(150)` | 现住址_地址名称 |
| `criminal_present_address_district` | `character varying(24)` | 现住址_行政区划代码 |
| `criminal_present_address_district_cn` | `character varying(128)` | 现住址_行政区划代码(中文) |
| `criminal_profession` | `character varying(6)` | 职业类别代码 |
| `criminal_profession_cn` | `character varying(128)` | 职业类别代码(中文) |
| `criminal_run_direction` | `character varying(500)` | 逃跑方向_简要情况 |
| `criminal_run_time` | `bigint` | 逃跑时间 |
| `criminal_sex` | `character varying(2)` | 性别代码 |
| `criminal_sex_cn` | `character varying(128)` | 性别代码(中文) |
| `criminal_status` | `character varying(2)` | 人员状态 |
| `criminal_status_cn` | `character varying(128)` | 人员状态(中文) |
| `criminal_traits` | `character varying(200)` | 体貌特征描述 |
| `criminal_type` | `character varying(4)` | 在逃人员类型代码 |
| `criminal_type_cn` | `character varying(128)` | 在逃人员类型代码(中文) |
| `criminal_update_time` | `bigint` | 在逃修改时间 |
| `register_approve_emp_name` | `character varying(50)` | 登记审批人_姓名 |
| `register_approve_id_card` | `character varying(18)` | 登记审批人_公民身份号码 |
| `register_approve_org` | `character varying(24)` | 登记审批单位_公安机关机构代码 |
| `register_approve_org_cn` | `character varying(100)` | 登记审批单位_公安机关名称 |
| `register_approve_phone` | `character varying(18)` | 登记审批人_联系电话 |
| `register_approve_time` | `bigint` | 登记审批_审批时间 |
| `arrest_address` | `character varying(150)` | 抓获地点_地址名称 |
| `arrest_address_district` | `character varying(24)` | 抓获地点_行政区划代码 |
| `arrest_address_district_cn` | `character varying(128)` | 抓获地点_行政区划代码（中文） |
| `arrest_bonus` | `double precision` | 抓逃奖金 |
| `arrest_bonus_memos` | `character varying(500)` | 抓逃奖金兑现_简要情况 |
| `arrest_criminal_flag` | `character varying(2)` | 抓获犯罪嫌疑人_判断标识 |
| `arrest_criminal_flag_cn` | `character varying(128)` | 抓获犯罪嫌疑人_判断标识(中文) |
| `arrest_method` | `character varying(4)` | 抓获方式代码 |
| `arrest_method_cn` | `character varying(128)` | 抓获方式代码(中文) |
| `arrest_police_org` | `character varying(24)` | 抓获单位_公安机关机构代码 |
| `arrest_police_org_cn` | `character varying(150)` | 抓获单位_公安机关名称 |
| `arrest_police_org_type` | `character varying(4)` | 抓获单位分类 |
| `arrest_police_org_type_cn` | `character varying(128)` | 抓获单位分类_代码(中文) |
| `arrest_time` | `bigint` | 抓获日期 |
| `cancel_approve_emp_name` | `character varying(50)` | 撤销审批人_姓名 |
| `cancel_approve_id_card` | `character varying(18)` | 撤销审批人_公民身份号码 |
| `cancel_approve_org_cn` | `character varying(128)` | 撤销审批单位_公安机关名称 |
| `cancel_approve_phone` | `character varying(18)` | 撤销审批人_联系电话 |
| `cancel_approve_org` | `character varying(24)` | 撤销审批单位_公安机关机构代码 |
| `cancel_approve_time` | `bigint` | 撤销审批_审批时间 |
| `cancel_org` | `character varying(24)` | 撤销单位_公安机关机构代码 |
| `cancel_org_cn` | `character varying(100)` | 撤销单位_公安机关名称 |
| `cancel_police_emp_cn` | `character varying(100)` | 撤销人姓名 |
| `cancel_time` | `bigint` | 撤销时间 |
| `cancel_update_time` | `bigint` | 撤销修改时间 |
| `case_assist_police_org_type` | `character varying(4)` | 协助单位分类 |
| `case_assist_police_org_type_cn` | `character varying(100)` | 协助单位分类_代码补充描述 |
| `case_code` | `character varying(23)` | 案事件编号 |
| `case_content` | `text` | 简要案情 |
| `case_criminal_status` | `character varying(2)` | 犯罪嫌疑人到案状态代码 |
| `case_criminal_status_cn` | `character varying(128)` | 犯罪嫌疑人到案状态代码(中文) |
| `case_handing_emp` | `character varying(75)` | 主办人_姓名 |
| `case_handing_emp_id_card` | `character varying(18)` | 主办人_公民身份号码 |
| `case_handing_emp_phone` | `character varying(200)` | 主办人_联系电话 |
| `case_handing_police_org` | `character varying(24)` | 主办单位_公安机关机构代码 |
| `case_handing_police_org_cn` | `character varying(150)` | 主办单位_公安机关名称 |
| `case_handing_police_org_phone` | `character varying(18)` | 主办单位联系电话 |
| `case_handing_police_org_type` | `character varying(4)` | 主办单位分类 |
| `case_handing_police_org_type_cn` | `character varying(128)` | 主办单位分类(中文) |
| `case_loss_value` | `double precision` | 损失价值 |
| `case_oversee_grade` | `character varying(4)` | 督办级别 |
| `case_oversee_grade_cn` | `character varying(128)` | 督办级别(中文) |
| `case_police_org` | `character varying(24)` | 立案单位_公安机关机构代码 |
| `case_police_org_cn` | `character varying(150)` | 立案单位_公安机关名称 |
| `case_police_org_type` | `character varying(4)` | 立案单位分类 |
| `case_police_org_type_cn` | `character varying(128)` | 立案单位分类(中文) |
| `case_time` | `bigint` | 立案日期 |
| `case_type` | `character varying(90)` | 案件类别代码 |
| `case_type_cn` | `character varying(128)` | 案件类别代码(中文) |
| `memos` | `text` | 备注 |
| `record_create_time` | `bigint` | 数据入库时间 |
| `record_update_time` | `bigint` | 更新时间 |
| `send_police_time` | `bigint` | 信息入部库时间 |
| `source_data_desc` | `character varying(50)` | 信息来源描述 |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `arrest_address_district_des` | `character varying(128)` |   |
| `arrest_police_org_type_desc` | `character varying(128)` |   |

### `tbl_police_emp_extend`
**描述**: 人员拓展信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `emp_id` | `bigint` | 人员ID |
| `political_status` | `character varying(64)` | 政治面貌 |
| `education` | `character varying(64)` | 学历 |
| `entry_time` | `bigint` | 入职时间 |
| `responsible_police_id` | `bigint` | 责任民警 |
| `in_charge_leader_id` | `bigint` | 分管领导 |
| `main_leader_id` | `bigint` | 主要领导 |
| `family_member` | `character varying(2048)` | 家庭成员 |
| `be_helped` | `boolean` | 是否为帮助关爱对象 |
| `risk_type` | `character varying(64)` | 风险类型 |
| `risk_profile` | `character varying(1024)` | 风险状况 |

### `tbl_police_emp_help_record`
**描述**: 人员帮助记录表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `emp_id` | `bigint` | 人员ID |
| `police_org_id` | `bigint` | 组织ID |
| `helper_id` | `bigint` | 实施帮助人员ID |
| `help_time` | `bigint` | 帮助时间 |
| `help_measure` | `character varying(1024)` | 帮助措施 |

### `tbl_police_emp_talking_attachment`
**描述**: 人员谈话附件表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | id |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `talking_id` | `bigint` | 谈话ID |
| `file_name` | `character varying(128)` | 文件名称 |
| `file_url` | `character varying(128)` | 文件地址 |

### `tbl_police_emp_talking_record`
**描述**: 人员谈话记录表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `emp_id` | `bigint` | 被谈话人ID |
| `police_org_id` | `bigint` | 被谈话人单位ID |
| `talking_category` | `character varying(64)` | 谈话类别 |
| `talking_type` | `character varying(64)` | 谈话类型 |
| `talking_address` | `character varying(256)` | 谈话地址 |
| `talking_time` | `bigint` | 谈话时间 |
| `talking_content` | `character varying(1024)` | 谈话内容 |
| `talking_result` | `character varying(1024)` | 谈话结果 |
| `main_suggestion` | `character varying(1024)` | 主要建议 |
| `rectification_suggestion` | `character varying(1024)` | 整改建议 |

### `tbl_police_info_emp`
**描述**: 治安信息员

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `code` | `character varying(255)` | 编号 |
| `involved_field` | `character varying(255)` | 涉及领域 |
| `usage_status` | `character varying(255)` | 使用状态 |
| `nationality` | `character varying(255)` | 国籍 |
| `certificate_type` | `character varying(255)` | 证件类型 |
| `certificate_no` | `character varying(255)` | 证件号码 |
| `name` | `character varying(255)` | 姓名 |
| `native_place` | `character varying(255)` | 籍贯 |
| `work_org` | `character varying(255)` | 工作单位 |
| `nation` | `character varying(255)` | 民族 |
| `level_of_culture` | `character varying(255)` | 文化程度 |
| `belief` | `character varying(255)` | 信仰 |
| `emp_type` | `character varying(255)` | 信息员类别 |
| `emp_type_subdivide` | `character varying(255)` | 信息员类别细类 |
| `info_build_time` | `bigint` | 物建时间 |
| `census_register` | `character varying(255)` | 户籍地区 |
| `census_register_org` | `character varying(255)` | 户籍地派出所 |
| `census_register_org_detail` | `character varying(255)` | 户籍地派出所详址 |
| `current_address` | `character varying(255)` | 现居住地区 |
| `current_address_org` | `character varying(255)` | 现居住地派出所 |
| `current_address_org_detail` | `character varying(255)` | 现居住地派出所详址 |
| `phone` | `character varying(255)` | 手机号码 |
| `group_cornets` | `character varying(255)` | 集团短号数组 |
| `charge_org` | `character varying(255)` | 主管单位 |
| `gender` | `character varying(8)` | 性别 |
| `politic_countenance` | `character varying(16)` | 政治面貌 |
| `enabled` | `boolean` | 是否生效 |
| `charge_org_id` | `bigint` | 主管单位id |

### `tbl_police_info_emp_bank`
**描述**: 治安信息员银行账户信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `info_emp_id` | `bigint` | 治安信息员ID |
| `bank_name` | `character varying(255)` | 银行开户行 |
| `card_no` | `character varying(255)` | 卡号 |

### `tbl_police_info_emp_changelog`
**描述**: 治安信息员变更记录

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `info_emp_id` | `bigint` | 治安信息员主键 |
| `original_status` | `boolean` | 变更前状态 |
| `current_status` | `boolean` | 变更后状态 |
| `change_time` | `bigint` | 变更时间 |
| `change_reason` | `text` | 变更原因 |

### `tbl_police_info_emp_man`
**描述**: 治安信息员管理信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `info_emp_id` | `bigint` | 治安信息员ID |
| `police_name` | `character varying(255)` | 联系民警 |
| `org_code` | `character varying(255)` | 单位编码 |
| `contact` | `character varying(255)` | 联系方式 |
| `police_emp_id` | `bigint` | 联系民警主键 |
| `police_emp_code` | `character varying(64)` | 联系民警编码 |
| `org_id` | `bigint` | 单位主键 |
| `org_name` | `character varying(64)` | 单位名称 |
| `police_emp_order` | `integer` | 联系民警顺位 |

### `tbl_police_info_emp_man_effect`
**描述**: 治安信息员管理信息发挥作用

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `info_emp_id` | `bigint` | 治安信息员ID |
| `time` | `bigint` | 发挥作用时间 |
| `type` | `character varying(255)` | 类型 |
| `number` | `integer` | 数量 |
| `remark` | `character varying(255)` | 备注 |

### `tbl_police_info_emp_man_reward_pun`
**描述**: 治安信息员管理信息奖惩

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `info_emp_id` | `bigint` | 治安信息员ID |
| `time` | `bigint` | 奖惩时间 |
| `type` | `character varying(255)` | 类型 |
| `content` | `character varying(255)` | 内容 |
| `remark` | `character varying(255)` | 备注 |

### `tbl_police_info_emp_relation`
**描述**: 治安信息员关联信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `info_emp_id` | `bigint` | 治安信息员ID |
| `relation_name` | `character varying(255)` | 关联人名称 |
| `certificate_no` | `character varying(255)` | 证件号码 |

### `tbl_police_info_emp_relation_con`
**描述**: 治安信息员关联矛盾

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `info_emp_id` | `bigint` | 治安信息员ID |
| `relation_con_name` | `character varying(255)` | 关联人矛盾名称 |
| `level` | `character varying(255)` | 级别 |

### `tbl_police_info_emp_talk`
**描述**: 治安信息员谈话

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `info_emp_id` | `bigint` | 治安信息员ID |
| `talker_name` | `character varying(255)` | 谈话人姓名 |
| `talked_name` | `character varying(255)` | 被谈话人姓名 |
| `talk_place` | `character varying(255)` | 谈话地点 |
| `time` | `bigint` | 谈话时间 |
| `talk_content` | `text` | 谈话内容及所提要求 |
| `talked_explain` | `text` | 被谈话人说明及表态 |
| `talker_emp_id` | `bigint` | 谈话人ID |
| `batch_id` | `character varying(64)` | 谈话标识  多个谈话人对一个人的谈话记录  使用同一个标识 |
| `attachment` | `text` | 附件 |
| `talker_emp_code` | `character varying(16)` | 谈话人编号 |

### `tbl_police_info_emp_talk_attach`
**描述**: 治安信息员谈话附件

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `talking_id` | `bigint` | 谈话ID |
| `file_name` | `character varying(255)` | 文件名称 |
| `file_url` | `character varying(255)` | 文件地址 |

### `tbl_police_risk`
**描述**: 风险信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 数据创建人 |
| `create_time` | `bigint` | 数据创建时间 |
| `update_user_id` | `character varying(32)` | 数据更新人 |
| `update_time` | `bigint` | 数据更新时间 |
| `available` | `boolean` | 是否有效 |
| `station_id` | `bigint` | 站点id |
| `discorver_time` | `bigint` | 风险采集时间 |
| `content` | `character varying(256)` | 风险描述 |
| `risk_url` | `character varying(128)` | 隐患图片 |
| `has_change` | `smallint` | 反馈状态（0未反馈，1已反馈） |
| `change_url` | `character varying(128)` | 整改后照片 |
| `type` | `character varying(64)` | 风险类型 |
| `level` | `character varying(64)` | 风险等级 |
| `has_end` | `smallint` | 告警状态（0未结束，1结束） |
| `has_urgency` | `smallint` | 是否紧急上报（0否，1是） |
| `fix_last_time` | `bigint` | 整改期限 |

### `tbl_police_risk_attachment`
**描述**: 风险信息附件表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `risk_id` | `bigint` | 风险信息id |
| `risk_log_id` | `bigint` | 风险信息操作日志id |
| `file_url` | `character varying(256)` | 附件地址 |
| `file_name` | `character varying(128)` | 附件名称 |

### `tbl_police_wish_report`
**描述**: 意愿上报

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `leader_id` | `bigint` | 接收领导userId |
| `wish_type` | `character varying(16)` | 意愿类型 1 工作情况反映 2 生活情况反映 key=POLICE_WISH_REPORT |
| `content` | `character varying(1024)` | 诉求内容 |
| `wish_status` | `integer` | 状态 0:未回复  1:已回复 |
| `reply_content` | `character varying(1024)` | 回复内容 |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `org_id` | `bigint` | 组织id |
| `org_name` | `character varying(64)` | 组织名称 |

### `tbl_query_config`
**描述**: 表配置表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `data_source_id` | `character varying(50)` | 数据源URL |
| `table_name` | `character varying(50)` | 表名 |
| `name` | `character varying(50)` |   |
| `data_source_url` | `character varying(100)` |   |
| `menu_id` | `bigint` | 菜单ID |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |

### `tbl_query_config_field`
**描述**: 表配置字段表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `config_id` | `bigint` | 配置表ID |
| `field_name` | `character varying(50)` | 字段英文名 |
| `field_descript` | `character varying(200)` | 字段描述 |
| `css_type` | `character varying(50)` | 字段前端样式 |
| `visible` | `boolean` | 是否可见 |
| `searchable` | `boolean` | 是否可查询 |
| `display_name` | `character varying(50)` | 字段中文名 |
| `clazz` | `character varying(100)` | 字段类型 |
| `match` | `integer` | 匹配规则 |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `formate_type` | `integer` |   |
| `formate` | `character varying(255)` |   |

### `tbl_query_data_source`
**描述**: 数据源表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `url` | `character varying(200)` | 数据源URL |
| `name` | `character varying(200)` | 数据源名 |
| `user_name` | `character varying(50)` | 用户名 |
| `pass_word` | `character varying(50)` | 密码 |
| `driver_class_name` | `character varying(50)` | 数据源驱动类 |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |

### `tbl_query_menu`
**描述**: 菜单分组表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `menu_name` | `character varying(200)` | 菜单名 |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |

### `tbl_re_emergency_report`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `police_station` | `character varying(100)` |   |
| `start_place` | `character varying(100)` |   |
| `participants_num` | `integer` |   |
| `training_content` | `text` |   |
| `training_time` | `real` |   |
| `start_time` | `timestamp(6) without time zone` |   |
| `available` | `boolean` |   |
| `create_user_id` | `character varying` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying` |   |
| `update_time` | `bigint` |   |
| `police_org_id` | `bigint` | 单位ID |

### `tbl_re_giant_activity`
**描述**: 大型活动信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间,unix时间戳,精确到毫秒 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间,unix时间戳,精确到毫秒 |
| `available` | `boolean` | 是否有效 |
| `start_time` | `bigint` | 活动开始时间,unix时间戳,精确到毫秒 |
| `end_time` | `bigint` | 活动结束时间,unix时间戳,精确到毫秒 |
| `activity_name` | `character varying(64)` | 活动名称 |
| `activity_place` | `character varying(64)` | 活动地点 |
| `participants_num` | `integer` | 志愿者数量 |
| `police_num` | `integer` | 出动警力 |
| `police_org_id` | `bigint` | 单位ID |

### `tbl_re_giant_activity_file`
**描述**: 大型活动附件信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间,unix时间戳,精确到毫秒 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间,unix时间戳,精确到毫秒 |
| `available` | `boolean` | 是否有效 |
| `giant_activity_id` | `bigint` | 大型活动填报主键ID |
| `file_type` | `character varying(64)` | 文件类型 |
| `file_name` | `character varying(64)` | 文件名称 |
| `file_url` | `character varying(1024)` | 文件URL |

### `tbl_re_giant_activity_report`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `police_station` | `character varying(100)` |   |
| `activity_place` | `character varying(100)` |   |
| `activity_name` | `character varying(100)` |   |
| `participants_num` | `integer` |   |
| `police_num` | `integer` |   |
| `id` | `bigint` |   |
| `activity_time` | `timestamp(0) without time zone` |   |
| `available` | `boolean` |   |
| `create_user_id` | `character varying` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying` |   |
| `update_time` | `bigint` |   |
| `police_org_id` | `bigint` | 单位ID |

### `tbl_re_participants`
**描述**: 志愿者信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间,unix时间戳,精确到毫秒 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间,unix时间戳,精确到毫秒 |
| `available` | `boolean` | 是否有效 |
| `name` | `character varying(64)` | 姓名 |
| `gender` | `character varying(32)` | 性别，字典：PARTICIPANTS_GENDER |
| `id_card` | `character varying(32)` | 身份证号 |
| `birth_date` | `bigint` | 出生日期,unix时间戳,精确到毫秒 |
| `nation` | `character varying(32)` | 民族，字典：SYSTEM_COMMON_NATION |
| `politics_status` | `character varying(32)` | 民族，字典：SYSTEM_COMMON_POLITICAL_STATUS |
| `health` | `character varying(32)` | 健康状况 |
| `phone` | `character varying(32)` | 手机号 |
| `mail` | `character varying(64)` | 邮箱 |
| `qq` | `character varying(64)` | QQ |
| `we_chat` | `character varying(64)` | 微信 |
| `registered_place` | `character varying(256)` | 户籍地 |
| `address` | `character varying(256)` | 现住址 |
| `education_level` | `character varying(32)` | 学历，字典：SYSTEM_COMMON_EDUCATION |
| `school` | `character varying(64)` | 学校 |
| `profession` | `character varying(64)` | 职业 |
| `first_aid_certificate` | `boolean` | 有无急救证，默认false |
| `volunteer_service` | `boolean` | 有无志愿服务经历，默认false |
| `memos` | `character varying(256)` | 备注 |
| `company` | `character varying(64)` | 公司 |
| `emergency_contact_phone` | `character varying(64)` | 紧急联系人电话 |

### `tbl_re_participants_activity`
**描述**: 志愿者活动信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间,unix时间戳,精确到毫秒 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间,unix时间戳,精确到毫秒 |
| `available` | `boolean` | 是否有效 |
| `start_time` | `bigint` | 活动开始时间,unix时间戳,精确到毫秒 |
| `end_time` | `bigint` | 活动结束时间,unix时间戳,精确到毫秒 |
| `activity_name` | `character varying(64)` | 活动名称 |
| `activity_place` | `character varying(64)` | 活动地点 |
| `participants_num` | `integer` | 志愿者数量 |
| `police_org_id` | `bigint` | 单位ID |
| `activity_duration` | `bigint` | 活动时长，精确到毫秒 |

### `tbl_re_participants_activity_file`
**描述**: 志愿者活动附件信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间,unix时间戳,精确到毫秒 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间,unix时间戳,精确到毫秒 |
| `available` | `boolean` | 是否有效 |
| `participants_activity_id` | `bigint` | 志愿者活动填报主键ID |
| `file_type` | `character varying(64)` | 文件类型，活动附件attachment/志愿者附件participants |
| `file_name` | `character varying(64)` | 文件名称 |
| `file_url` | `character varying(1024)` | 文件URL |

### `tbl_re_participants_activity_relation`
**描述**: 志愿者活动关系信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间,unix时间戳,精确到毫秒 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间,unix时间戳,精确到毫秒 |
| `available` | `boolean` | 是否有效 |
| `activity_id` | `bigint` | 志愿者活动主键ID |
| `participants_id` | `bigint` | 志愿者信息主键ID |

### `tbl_re_participants_file`
**描述**: 志愿者文件信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间,unix时间戳,精确到毫秒 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间,unix时间戳,精确到毫秒 |
| `available` | `boolean` | 是否有效 |
| `participants_id` | `bigint` | 志愿者主键ID |
| `file_name` | `character varying(32)` | 文件名称 |
| `file_type` | `character varying(32)` | 文件类型 |
| `file_url` | `character varying(1024)` | 文件URL |

### `tbl_re_participants_skill`
**描述**: 志愿者技能信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间,unix时间戳,精确到毫秒 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间,unix时间戳,精确到毫秒 |
| `available` | `boolean` | 是否有效 |
| `participants_id` | `bigint` | 志愿者主键ID |
| `skill_type` | `character varying(32)` | 技能类型，字典：PARTICIPANTS_SKILL_TYPE |

### `tbl_re_participants_work_time`
**描述**: 志愿者工作时间信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间,unix时间戳,精确到毫秒 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间,unix时间戳,精确到毫秒 |
| `available` | `boolean` | 是否有效 |
| `participants_id` | `bigint` | 志愿者主键ID |
| `period_type` | `character varying(32)` | 工作时间类型，工作日work_time、休息日day_off |
| `period_time` | `character varying(32)` | 工作时间，工作日字典：PARTICIPANTS_WORK_TIME，休息日字典：PARTICIPANTS_DAY_OFF |

### `tbl_re_participants_work_type`
**描述**: 志愿者工作类型信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间,unix时间戳,精确到毫秒 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间,unix时间戳,精确到毫秒 |
| `available` | `boolean` | 是否有效 |
| `participants_id` | `bigint` | 志愿者主键ID |
| `work_type` | `character varying(32)` | 工作类型,字典：PARTICIPANTS_WORK_TYPE |

### `tbl_re_prevention_treatment_report`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `police_station` | `character varying(100)` |   |
| `line_name` | `character varying(100)` |   |
| `specific_location` | `character varying(100)` |   |
| `participants_num` | `bigint` |   |
| `activity_duration` | `real` |   |
| `specification_project` | `text` |   |
| `remark` | `text` |   |
| `activity_time` | `timestamp(6) without time zone` |   |
| `available` | `boolean` |   |
| `create_user_id` | `character varying` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying` |   |
| `update_time` | `bigint` |   |
| `police_org_id` | `bigint` | 单位ID |
| `line_id` | `bigint` | 线路ID |

### `tbl_re_secret_interview_report`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `active_inspection` | `character varying(100)` |   |
| `inspected_part` | `character varying(100)` |   |
| `check_station` | `character varying(100)` |   |
| `door_way` | `character varying(100)` |   |
| `detected` | `character varying(100)` |   |
| `standardized` | `character varying(100)` |   |
| `cover_up` | `character varying(255)` |   |
| `contraband_carried` | `character varying(255)` |   |
| `remark` | `text` |   |
| `time` | `timestamp(6) without time zone` |   |
| `available` | `boolean` |   |
| `create_user_id` | `character varying` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying` |   |
| `update_time` | `bigint` |   |

### `tbl_research_report`
**描述**: 综合研判报告表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `report_name` | `character varying(256)` | 报告名称 |
| `report_url` | `character varying(256)` | 报告URL |
| `report_type` | `character varying(64)` | 报告类型, 字典：RESEARCH_REPORT_TYPE |
| `generation_type` | `character varying(64)` | 报告生成类型, 字典：RESEARCH_REPORT_GENERATION_TYPE |

### `tbl_retrieval_correlation`
**描述**: 布控特性信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `correlation_id` | `character varying(64)` | 特性主键ID |
| `correlation_content` | `character varying(1024)` | 特性内容 |
| `correlation_type` | `integer` | 特性类型,字典SYSTEM_KEY_PERSON_CORRELATION_TYPE |
| `relation_code` | `character varying(256)` |   |

### `tbl_risk_workflow_form`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `instance_id` | `character varying(70)` |   |
| `task_id` | `character varying(70)` |   |
| `form` | `text` |   |

### `tbl_schedule_job`
**描述**: 定时任务表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(64)` |   |
| `update_time` | `bigint` |   |
| `available` | `boolean` |   |
| `job_name` | `character varying(1024)` | 任务名称 |
| `cron` | `character varying(100)` | cron表达式 |
| `shard_enable` | `boolean` | 是否分片 |
| `shard_count` | `integer` | 分片数目 |
| `shard_parameter` | `character varying(1024)` | 分片参数 |
| `url` | `character varying(1024)` | http url |
| `body` | `character varying(1024)` | json body |
| `method` | `character varying(10)` | http method |
| `content_type` | `character varying(100)` | http content-type |
| `description` | `character varying(2048)` | 任务描述 |
| `job_status` | `integer` | 任务状态   1: 初始化  2: 运行中  3: 暂停  4: 停止 |

### `tbl_secret_investigation_plan`
**描述**: 暗访检查计划

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `plan_name` | `character varying(64)` | 计划名称 |
| `plan_type` | `integer` | 计划类型 1: 暗访检查 |
| `plan_start_day` | `character varying(32)` | 计划开始日期 |
| `plan_required_count` | `integer` | 检查任务完成次数 |
| `plan_status` | `integer` | 计划状态 1:未开始  2:进行中  3:已完成 |
| `round_rolling` | `boolean` | 是否重复 |
| `round_count` | `integer` | 重复次数 从1开始  1表示计划只生成一次任务 |
| `frequency` | `integer` | 频率 天数 |
| `detail` | `character varying(1024)` | 计划说明 |
| `remark` | `character varying(1024)` | 备注 |
| `extend_file` | `character varying(10240)` | 附件 |

### `tbl_secret_investigation_plan_org`
**描述**: 暗访检查计划关联派出所

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `plan_id` | `bigint` | 暗访检查计划主键 |
| `receive_org_id` | `bigint` | 接受任务单位主键 |
| `investigated_org_id` | `bigint` | 被检查单位主键 |

### `tbl_secret_investigation_task`
**描述**: 暗访检查任务

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `plan_id` | `bigint` | 计划主键 |
| `task_order` | `integer` | 任务重复次数序列  从 1 开始 |
| `receive_org_id` | `bigint` | 任务接收单位主键 |
| `investigated_org_id` | `bigint` | 被检查单位主键 |
| `start_day` | `character varying(32)` | 开始日期 |
| `end_day` | `character varying(32)` | 结束日期 |
| `task_status` | `integer` | 任务状态 1:待认领 2:待完成 3:已完成 4:未完成 |
| `handle_emp_id` | `bigint` | 处理人主键 |
| `required_count` | `integer` | 任务要求次数 |

### `tbl_secret_investigation_task_record`
**描述**: 暗访检查任务

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `task_id` | `bigint` | 任务主键 |
| `from_task` | `boolean` | 是否是任务驱动  如果不是则是主动检查 |
| `handle_emp_id` | `bigint` | 处理人员  如果是主动检查，手动输入  如果是计划的，则从任务认领人带过来 |
| `receive_org_id` | `bigint` | 检查单位（任务接受单位）主键 |
| `checked_org_id` | `bigint` | 被检查单位主键 |
| `checked_station_id` | `bigint` | 检查站点 |
| `checked_security_id` | `bigint` | 检查安检点 |
| `check_time` | `bigint` | 检查时间 |
| `veil` | `character varying(100)` | 掩饰物 |
| `security_danger_type` | `integer` | 违禁品类型 SYSTEM_SECURITY_DANGER_TYPE |
| `danger_info` | `character varying(100)` | 违禁品详情 |
| `checkedout` | `boolean` | 是否检出 |
| `process_standard` | `boolean` | 处理流程是否标准 |
| `security_check_emp` | `character varying(10240)` | 安检人员主键 逗号分隔 |
| `remark` | `character varying(1024)` | 备注 |
| `together_emp` | `character varying(10240)` | 随行警员主键 逗号分割 |
| `extend_file` | `character varying(10240)` | 附件 |

### `tbl_security_alarm`
**描述**: 安检-违禁品预警表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | id |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `line_id` | `bigint` | 线路id |
| `station_id` | `bigint` | 站点id |
| `entrance_id` | `bigint` | 出入口 |
| `alarm_time` | `bigint` | 预警时间 |
| `handle_status` | `character varying(16)` | 违禁品处置状态，默认未处置2 |
| `handle_type` | `character varying(16)` | 处置结果类型 |
| `handle_time` | `bigint` | 处置时间 |
| `device_id` | `bigint` | 设备id |
| `device_name` | `character varying(64)` | 设备名称 |
| `relation_id` | `character varying(128)` | 第三方数据id |
| `data_source` | `character varying(64)` | 数据来源 |
| `line_name` | `character varying(64)` | 线路名称 |
| `station_name` | `character varying(64)` | 站点名称 |
| `entrance_name` | `character varying(64)` | 出入口名称 |
| `check_emp_name` | `character varying(128)` | 安检员名称 |
| `get_data_method` | `character varying(32)` | 获取数据的方式 |
| `handle_voice` | `character varying(1024)` | 安检处置语音 |
| `approval_user_id` | `character varying(128)` | 审批人userId |
| `approval_status` | `integer` | 1-审批中，2-审批不通过，3-审批通过 |
| `false_positive_report_emp_id` | `bigint` | 误报/取消误报 人员主键 |
| `false_positive_report_time` | `bigint` | 误报/取消误报 操作时间 |

### `tbl_security_alarm_approval`
**描述**: 辅警违禁品审批状态表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `approval_status` | `integer` | 1-审批中，2-审批不通过，3-审批通过 |
| `approval_user_id` | `bigint` | 审批人id |
| `approval_opinion` | `character varying(512)` | 审批意见 |
| `alarm_id` | `bigint` | 违禁品预警id |

### `tbl_security_alarm_carry`
**描述**: 安检-处置人信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | id |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `alarm_id` | `bigint` | 违禁品预警id |
| `carry_name` | `character varying(64)` | 违带人名称 |
| `carry_id_card` | `character varying(64)` | 违带人身份证号码 |
| `carry_sex` | `character varying(32)` | 违带人性别 |
| `carry_phone` | `character varying(32)` | 违带人联系电话 |
| `carry_address` | `character varying(128)` | 违带人联系地址 |
| `carry_work_unit` | `character varying(256)` | 违带人工作单位 |
| `had_admin_penalty` | `boolean` | 是否受过行政处罚 |
| `first_carry_flag` | `boolean` | 是否首次携带 |

### `tbl_security_alarm_goods`
**描述**: 安检-违禁品预警关联物品表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | id |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `name` | `character varying(64)` | 违禁物品名称 |
| `type` | `character varying(32)` | 物品大类：违禁品/限贷品 |
| `number` | `integer` | 物品数量 |
| `alarm_id` | `bigint` | 违禁品所属的违禁品预警id |
| `handle_status` | `character varying(16)` | 违禁物品处置状态 |
| `handle_type` | `character varying(16)` | 违禁品处置方式 |
| `remark` | `character varying(150)` | 违禁品的详细说明 |
| `type_detail` | `character varying(32)` | 物品类型小类 |

### `tbl_security_alarm_handle`
**描述**: 安检-处置人信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | id |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `alarm_id` | `bigint` | 预警id |
| `handle_emp_name` | `character varying(64)` | 处置人姓名 |
| `handle_emp_phone` | `character varying(64)` | 处置人手机号码 |
| `handle_emp_code` | `character varying(64)` | 处置人编码 |
| `handle_emp_type` | `character varying(32)` | 处置人类型 |

### `tbl_security_alarm_live`
**描述**: 安检-违禁品预警现场情况表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | id |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `repeat_name` | `character varying(128)` | 反馈人名称 |
| `repeat_code` | `character varying(32)` | 反馈人编码 |
| `repeat_emp_type` | `character varying(8)` | 反馈人类型 |
| `repeat_content` | `character varying(512)` | 反馈情况 |
| `repeat_time` | `bigint` | 反馈时间 |
| `alarm_id` | `bigint` | 预警id |

### `tbl_security_attachment`
**描述**: 安检-附件表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | id |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `business_type` | `character varying(16)` | 业务类型 |
| `business_id` | `bigint` | 业务id |
| `file_name` | `character varying(128)` | 文件名称 |
| `file_url` | `character varying(128)` | 文件地址 |

### `tbl_security_attendance`
**描述**: 安检人员出勤信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `emp_id` | `bigint` | 安检人员ID |
| `subway_station_id` | `bigint` | 站点ID |
| `subway_station_code` | `character varying(64)` | 站点编号 |
| `subway_station_name` | `character varying(64)` | 站点名称 |
| `attendance_time` | `bigint` | 出勤日期 |
| `attendance_duration` | `integer` | 出勤时长，分钟 |
| `shift_type` | `character varying(64)` | 班次类型,字典， 01:早班, 02:晚班 |
| `sec_station_id` | `bigint` | 安检点ID |

### `tbl_security_check_danger_info`
**描述**: 地铁违禁品数据

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `station_id` | `bigint` | 所属站点id |
| `station_entrance_id` | `bigint` | 出入口id |
| `subway_id` | `bigint` | 所属线路id |
| `device_id` | `bigint` | 所属设备id |
| `check_img` | `character varying(256)` | 安检图片 |
| `open_package_img` | `character varying(256)` | 开包的违禁品拍照图片 |
| `owner_package_name` | `character varying(256)` | 违禁品携带者姓名 |
| `owner_package_id_card` | `character varying(256)` | 违禁品携带者身份证号码 |
| `disposal_type` | `character varying(128)` | 处置方式类型 |
| `relation_id` | `character varying(128)` | 数据源id |

### `tbl_security_check_danger_info_type`
**描述**: 地铁违禁品数据

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `danger_info_id` | `bigint` | 危险物品信息id |
| `danger_type` | `character varying(128)` | 危险物品类型 |

### `tbl_security_check_info`
**描述**: 地铁安检信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `station_id` | `bigint` | 所属站点id |
| `subway_id` | `bigint` | 所属线路id |
| `device_id` | `bigint` | 所属设备id |
| `check_img` | `character varying(256)` | 安检图片 |
| `station_entrance_id` | `bigint` | 出入口id |
| `relation_id` | `character varying(128)` | 数据源id |
| `alarm_type` | `integer` | 违带品报警标识 |
| `cbinfo` | `character varying(256)` | 违禁品信息 |
| `type` | `character varying(64)` | 安检图片类型 |

### `tbl_security_check_record`
**描述**: 安检人员核查记录表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `emp_id` | `bigint` | 安检人员ID |
| `checker_id` | `bigint` | 核查人员ID |
| `checker_name` | `character varying(64)` | 核查人员姓名 |
| `checking_time` | `bigint` | 核查时间 |
| `checker_code` | `character varying(64)` | 核查人员编号 |

### `tbl_security_check_statistics`
**描述**: 安检数据统计信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_time` | `bigint` | 创建时间 |
| `create_user_id` | `character varying(32)` | 创建人 |
| `update_time` | `bigint` | 更新时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `available` | `boolean` | 是否有效 |
| `data_sum` | `bigint` | 总数 |
| `record_date` | `character varying(16)` | 记录时间 |
| `type` | `character varying(32)` | 记录类型 |
| `station_id` | `bigint` | 对应的站点id |
| `entrance_id` | `bigint` | 出入口id |

### `tbl_security_emp`
**描述**: 安检人员基础信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `name` | `character varying(64)` | 姓名 |
| `id_card_no` | `character varying(20)` | 身份证号 |
| `phone` | `character varying(20)` | 联系电话 |
| `img_url` | `character varying(256)` | 图片地址 |
| `gender` | `character varying(64)` | 性别，字典 |
| `age` | `integer` | 年龄 |
| `nation` | `character varying(64)` | 民族，字典 |
| `education` | `character varying(64)` | 学历，字典 |
| `permanent_address` | `character varying(256)` | 户籍地址 |
| `residence_address` | `character varying(256)` | 居住地址 |
| `org_name` | `character varying(256)` | 单位名称 |
| `employment_status` | `character varying(64)` | 从业状态, 01:在职, 02:离职, 03:历史人员 |
| `job_number` | `character varying(20)` | 工号 |
| `job` | `character varying(256)` | 岗位 |
| `entry_time` | `bigint` | 入职时间 |
| `resignation_time` | `bigint` | 离职时间 |
| `subway_code` | `character varying(64)` | 地铁线路编号 |
| `subway_name` | `character varying(64)` | 地铁线路名称 |
| `subway_id` | `bigint` | 地铁线路ID |
| `safe_card_no` | `character varying(20)` | 保安证号 |
| `security_card_no` | `character varying(20)` | 安检证号 |

### `tbl_security_staff_active_daily`
**描述**: 从业人员

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `data_date` | `character varying(20)` | 数据日期 yyyy-MM-dd |
| `face` | `text` | 图片json |
| `name` | `character varying(50)` | 人员姓名 |
| `gender` | `integer` | 性别代码,字典SYSTEM_STAFF_EMP_GENDER_TYPE |
| `nation` | `character varying(32)` | 民族代码SYSTEM_COMMON_NATION |
| `id_type` | `integer` | 证件类型SYSTEM_STAFF_EMP_ID_TYPE_TYPE |
| `id_no` | `character varying(50)` | 证件号码 |
| `degree` | `integer` | 学历代码SYSTEM_STAFF_EMP_DEGREE_TYPE |
| `phone` | `character varying(20)` | 联系方式 |
| `residence_address` | `character varying(250)` | 户籍地址 |
| `current_address` | `character varying(250)` | 现住址 |
| `industry` | `integer` | 行业，出租，网约等SYSTEM_STAFF_EMP_INDUSTRY_TYPE |
| `company_id` | `bigint` | 公司ID |
| `company_name` | `character varying(200)` | 公司名 |
| `job_number` | `character varying(50)` |   |
| `post` | `integer` | 岗位字典键SYSTEM_STAFF_EMP_POST_TYPE |
| `focus_post` | `boolean` | 是否重点岗位 |
| `emergency_contact_name` | `character varying(20)` | 应急联系人 |
| `emergency_contact_phone` | `character varying(20)` | 紧急联系人联系方式 |
| `leave_reason` | `integer` | 离职原因 |
| `system_type` | `integer` | 编制类型编码SYSTEM_STAFF_EMP_SYSTEM_TYPE |
| `service_status` | `integer` | 在职状态编码SYSTEM_STAFF_EMP_SERVICE_STATUS_TYPE |
| `entry_date` | `character varying(20)` | 入职日期 |
| `leave_date` | `character varying(20)` | 离职日期 |
| `police_org_code` | `character varying(50)` | 管辖单位编码 |
| `police_org_name` | `character varying(50)` | 管辖单位名 |
| `police_emp_name` | `character varying(50)` | 负责民警名 |
| `police_emp_num` | `character varying(50)` | 负责民警警号 |
| `police_emp_phone` | `character varying(50)` | 负责民警手机号 |
| `extend_field` | `text` | 扩展字段json |
| `extend_content` | `text` | 扩展字段内容 |
| `examine_time` | `bigint` | 审查时间 |
| `examine_detail` | `text` | 审查详情SYSTEM_STAFF_EMP_EXAMINE_TAG_TYPE |
| `examine_status` | `integer` | 审查结果SYSTEM_STAFF_EMP_EXAMINE_STATUS_TYPE |
| `control_status` | `integer` | 管控状态SYSTEM_STAFF_EMP_CONTROL_STATUS_TYPE |
| `import_id` | `bigint` | 导入ID |
| `police_emp_id` | `bigint` |   |
| `police_org_id` | `bigint` |   |
| `control_time` | `bigint` | 管控调整时间 |
| `security_card_no` | `character varying(20)` | 安检证号 |
| `safe_card_no` | `character varying(20)` | 保安证号 |
| `post_cn` | `character varying(64)` | 岗位中文 |
| `has_train` | `boolean` | 是否培训 |

### `tbl_security_staff_active_month`
**描述**: 从业人员

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `data_date` | `character varying(20)` | 数据日期 yyyy-MM |
| `face` | `text` | 图片json |
| `name` | `character varying(50)` | 人员姓名 |
| `gender` | `integer` | 性别代码,字典SYSTEM_STAFF_EMP_GENDER_TYPE |
| `nation` | `character varying(32)` | 民族代码SYSTEM_COMMON_NATION |
| `id_type` | `integer` | 证件类型SYSTEM_STAFF_EMP_ID_TYPE_TYPE |
| `id_no` | `character varying(50)` | 证件号码 |
| `degree` | `integer` | 学历代码SYSTEM_STAFF_EMP_DEGREE_TYPE |
| `phone` | `character varying(20)` | 联系方式 |
| `residence_address` | `character varying(250)` | 户籍地址 |
| `current_address` | `character varying(250)` | 现住址 |
| `industry` | `integer` | 行业，出租，网约等SYSTEM_STAFF_EMP_INDUSTRY_TYPE |
| `company_id` | `bigint` | 公司ID |
| `company_name` | `character varying(200)` | 公司名 |
| `job_number` | `character varying(50)` |   |
| `post` | `integer` | 岗位字典键SYSTEM_STAFF_EMP_POST_TYPE |
| `focus_post` | `boolean` | 是否重点岗位 |
| `emergency_contact_name` | `character varying(20)` | 应急联系人 |
| `emergency_contact_phone` | `character varying(20)` | 紧急联系人联系方式 |
| `leave_reason` | `integer` | 离职原因 |
| `system_type` | `integer` | 编制类型编码SYSTEM_STAFF_EMP_SYSTEM_TYPE |
| `service_status` | `integer` | 在职状态编码SYSTEM_STAFF_EMP_SERVICE_STATUS_TYPE |
| `entry_date` | `character varying(20)` | 入职日期 |
| `leave_date` | `character varying(20)` | 离职日期 |
| `police_org_code` | `character varying(50)` | 管辖单位编码 |
| `police_org_name` | `character varying(50)` | 管辖单位名 |
| `police_emp_name` | `character varying(50)` | 负责民警名 |
| `police_emp_num` | `character varying(50)` | 负责民警警号 |
| `police_emp_phone` | `character varying(50)` | 负责民警手机号 |
| `extend_field` | `text` | 扩展字段json |
| `extend_content` | `text` | 扩展字段内容 |
| `examine_time` | `bigint` | 审查时间 |
| `examine_detail` | `text` | 审查详情SYSTEM_STAFF_EMP_EXAMINE_TAG_TYPE |
| `examine_status` | `integer` | 审查结果SYSTEM_STAFF_EMP_EXAMINE_STATUS_TYPE |
| `control_status` | `integer` | 管控状态SYSTEM_STAFF_EMP_CONTROL_STATUS_TYPE |
| `import_id` | `bigint` | 导入ID |
| `police_emp_id` | `bigint` |   |
| `police_org_id` | `bigint` |   |
| `control_time` | `bigint` | 管控调整时间 |
| `security_card_no` | `character varying(20)` | 安检证号 |
| `safe_card_no` | `character varying(20)` | 保安证号 |
| `post_cn` | `character varying(64)` | 岗位中文 |
| `has_train` | `boolean` |   |

### `tbl_security_staff_join_daily`
**描述**: 从业人员

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `data_date` | `character varying(20)` | 数据日期 yyyy-MM-dd |
| `face` | `text` | 图片json |
| `name` | `character varying(50)` | 人员姓名 |
| `gender` | `integer` | 性别代码,字典SYSTEM_STAFF_EMP_GENDER_TYPE |
| `nation` | `character varying(32)` | 民族代码SYSTEM_COMMON_NATION |
| `id_type` | `integer` | 证件类型SYSTEM_STAFF_EMP_ID_TYPE_TYPE |
| `id_no` | `character varying(50)` | 证件号码 |
| `degree` | `integer` | 学历代码SYSTEM_STAFF_EMP_DEGREE_TYPE |
| `phone` | `character varying(20)` | 联系方式 |
| `residence_address` | `character varying(250)` | 户籍地址 |
| `current_address` | `character varying(250)` | 现住址 |
| `industry` | `integer` | 行业，出租，网约等SYSTEM_STAFF_EMP_INDUSTRY_TYPE |
| `company_id` | `bigint` | 公司ID |
| `company_name` | `character varying(200)` | 公司名 |
| `job_number` | `character varying(50)` |   |
| `post` | `integer` | 岗位字典键SYSTEM_STAFF_EMP_POST_TYPE |
| `focus_post` | `boolean` | 是否重点岗位 |
| `emergency_contact_name` | `character varying(20)` | 应急联系人 |
| `emergency_contact_phone` | `character varying(20)` | 紧急联系人联系方式 |
| `leave_reason` | `integer` | 离职原因 |
| `system_type` | `integer` | 编制类型编码SYSTEM_STAFF_EMP_SYSTEM_TYPE |
| `service_status` | `integer` | 在职状态编码SYSTEM_STAFF_EMP_SERVICE_STATUS_TYPE |
| `entry_date` | `character varying(20)` | 入职日期 |
| `leave_date` | `character varying(20)` | 离职日期 |
| `police_org_code` | `character varying(50)` | 管辖单位编码 |
| `police_org_name` | `character varying(50)` | 管辖单位名 |
| `police_emp_name` | `character varying(50)` | 负责民警名 |
| `police_emp_num` | `character varying(50)` | 负责民警警号 |
| `police_emp_phone` | `character varying(50)` | 负责民警手机号 |
| `extend_field` | `text` | 扩展字段json |
| `extend_content` | `text` | 扩展字段内容 |
| `examine_time` | `bigint` | 审查时间 |
| `examine_detail` | `text` | 审查详情SYSTEM_STAFF_EMP_EXAMINE_TAG_TYPE |
| `examine_status` | `integer` | 审查结果SYSTEM_STAFF_EMP_EXAMINE_STATUS_TYPE |
| `control_status` | `integer` | 管控状态SYSTEM_STAFF_EMP_CONTROL_STATUS_TYPE |
| `import_id` | `bigint` | 导入ID |
| `police_emp_id` | `bigint` |   |
| `police_org_id` | `bigint` |   |
| `control_time` | `bigint` | 管控调整时间 |
| `security_card_no` | `character varying(20)` | 安检证号 |
| `safe_card_no` | `character varying(20)` | 保安证号 |
| `post_cn` | `character varying(64)` | 岗位中文 |
| `has_train` | `boolean` |   |

### `tbl_security_staff_join_month`
**描述**: 从业人员

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `data_date` | `character varying(20)` | 数据日期 yyyy-MM |
| `face` | `text` | 图片json |
| `name` | `character varying(50)` | 人员姓名 |
| `gender` | `integer` | 性别代码,字典SYSTEM_STAFF_EMP_GENDER_TYPE |
| `nation` | `character varying(32)` | 民族代码SYSTEM_COMMON_NATION |
| `id_type` | `integer` | 证件类型SYSTEM_STAFF_EMP_ID_TYPE_TYPE |
| `id_no` | `character varying(50)` | 证件号码 |
| `degree` | `integer` | 学历代码SYSTEM_STAFF_EMP_DEGREE_TYPE |
| `phone` | `character varying(20)` | 联系方式 |
| `residence_address` | `character varying(250)` | 户籍地址 |
| `current_address` | `character varying(250)` | 现住址 |
| `industry` | `integer` | 行业，出租，网约等SYSTEM_STAFF_EMP_INDUSTRY_TYPE |
| `company_id` | `bigint` | 公司ID |
| `company_name` | `character varying(200)` | 公司名 |
| `job_number` | `character varying(50)` |   |
| `post` | `integer` | 岗位字典键SYSTEM_STAFF_EMP_POST_TYPE |
| `focus_post` | `boolean` | 是否重点岗位 |
| `emergency_contact_name` | `character varying(20)` | 应急联系人 |
| `emergency_contact_phone` | `character varying(20)` | 紧急联系人联系方式 |
| `leave_reason` | `integer` | 离职原因 |
| `system_type` | `integer` | 编制类型编码SYSTEM_STAFF_EMP_SYSTEM_TYPE |
| `service_status` | `integer` | 在职状态编码SYSTEM_STAFF_EMP_SERVICE_STATUS_TYPE |
| `entry_date` | `character varying(20)` | 入职日期 |
| `leave_date` | `character varying(20)` | 离职日期 |
| `police_org_code` | `character varying(50)` | 管辖单位编码 |
| `police_org_name` | `character varying(50)` | 管辖单位名 |
| `police_emp_name` | `character varying(50)` | 负责民警名 |
| `police_emp_num` | `character varying(50)` | 负责民警警号 |
| `police_emp_phone` | `character varying(50)` | 负责民警手机号 |
| `extend_field` | `text` | 扩展字段json |
| `extend_content` | `text` | 扩展字段内容 |
| `examine_time` | `bigint` | 审查时间 |
| `examine_detail` | `text` | 审查详情SYSTEM_STAFF_EMP_EXAMINE_TAG_TYPE |
| `examine_status` | `integer` | 审查结果SYSTEM_STAFF_EMP_EXAMINE_STATUS_TYPE |
| `control_status` | `integer` | 管控状态SYSTEM_STAFF_EMP_CONTROL_STATUS_TYPE |
| `import_id` | `bigint` | 导入ID |
| `police_emp_id` | `bigint` |   |
| `police_org_id` | `bigint` |   |
| `control_time` | `bigint` | 管控调整时间 |
| `security_card_no` | `character varying(20)` | 安检证号 |
| `safe_card_no` | `character varying(20)` | 保安证号 |
| `post_cn` | `character varying(64)` | 岗位中文 |
| `has_train` | `boolean` | 是否培训过 |

### `tbl_security_staff_leave_daily`
**描述**: 从业人员

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `data_date` | `character varying(20)` | 数据日期 yyyy-MM-dd |
| `face` | `text` | 图片json |
| `name` | `character varying(50)` | 人员姓名 |
| `gender` | `integer` | 性别代码,字典SYSTEM_STAFF_EMP_GENDER_TYPE |
| `nation` | `character varying(32)` | 民族代码SYSTEM_COMMON_NATION |
| `id_type` | `integer` | 证件类型SYSTEM_STAFF_EMP_ID_TYPE_TYPE |
| `id_no` | `character varying(50)` | 证件号码 |
| `degree` | `integer` | 学历代码SYSTEM_STAFF_EMP_DEGREE_TYPE |
| `phone` | `character varying(20)` | 联系方式 |
| `residence_address` | `character varying(250)` | 户籍地址 |
| `current_address` | `character varying(250)` | 现住址 |
| `industry` | `integer` | 行业，出租，网约等SYSTEM_STAFF_EMP_INDUSTRY_TYPE |
| `company_id` | `bigint` | 公司ID |
| `company_name` | `character varying(200)` | 公司名 |
| `job_number` | `character varying(50)` |   |
| `post` | `integer` | 岗位字典键SYSTEM_STAFF_EMP_POST_TYPE |
| `focus_post` | `boolean` | 是否重点岗位 |
| `emergency_contact_name` | `character varying(20)` | 应急联系人 |
| `emergency_contact_phone` | `character varying(20)` | 紧急联系人联系方式 |
| `leave_reason` | `integer` | 离职原因 |
| `system_type` | `integer` | 编制类型编码SYSTEM_STAFF_EMP_SYSTEM_TYPE |
| `service_status` | `integer` | 在职状态编码SYSTEM_STAFF_EMP_SERVICE_STATUS_TYPE |
| `entry_date` | `character varying(20)` | 入职日期 |
| `leave_date` | `character varying(20)` | 离职日期 |
| `police_org_code` | `character varying(50)` | 管辖单位编码 |
| `police_org_name` | `character varying(50)` | 管辖单位名 |
| `police_emp_name` | `character varying(50)` | 负责民警名 |
| `police_emp_num` | `character varying(50)` | 负责民警警号 |
| `police_emp_phone` | `character varying(50)` | 负责民警手机号 |
| `extend_field` | `text` | 扩展字段json |
| `extend_content` | `text` | 扩展字段内容 |
| `examine_time` | `bigint` | 审查时间 |
| `examine_detail` | `text` | 审查详情SYSTEM_STAFF_EMP_EXAMINE_TAG_TYPE |
| `examine_status` | `integer` | 审查结果SYSTEM_STAFF_EMP_EXAMINE_STATUS_TYPE |
| `control_status` | `integer` | 管控状态SYSTEM_STAFF_EMP_CONTROL_STATUS_TYPE |
| `import_id` | `bigint` | 导入ID |
| `police_emp_id` | `bigint` |   |
| `police_org_id` | `bigint` |   |
| `control_time` | `bigint` | 管控调整时间 |
| `security_card_no` | `character varying(20)` | 安检证号 |
| `safe_card_no` | `character varying(20)` | 保安证号 |
| `post_cn` | `character varying(64)` | 岗位中文 |
| `has_train` | `boolean` | 是否培训 |

### `tbl_security_staff_leave_month`
**描述**: 从业人员

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `data_date` | `character varying(20)` | 数据日期 yyyy-MM |
| `face` | `text` | 图片json |
| `name` | `character varying(50)` | 人员姓名 |
| `gender` | `integer` | 性别代码,字典SYSTEM_STAFF_EMP_GENDER_TYPE |
| `nation` | `character varying(32)` | 民族代码SYSTEM_COMMON_NATION |
| `id_type` | `integer` | 证件类型SYSTEM_STAFF_EMP_ID_TYPE_TYPE |
| `id_no` | `character varying(50)` | 证件号码 |
| `degree` | `integer` | 学历代码SYSTEM_STAFF_EMP_DEGREE_TYPE |
| `phone` | `character varying(20)` | 联系方式 |
| `residence_address` | `character varying(250)` | 户籍地址 |
| `current_address` | `character varying(250)` | 现住址 |
| `industry` | `integer` | 行业，出租，网约等SYSTEM_STAFF_EMP_INDUSTRY_TYPE |
| `company_id` | `bigint` | 公司ID |
| `company_name` | `character varying(200)` | 公司名 |
| `job_number` | `character varying(50)` |   |
| `post` | `integer` | 岗位字典键SYSTEM_STAFF_EMP_POST_TYPE |
| `focus_post` | `boolean` | 是否重点岗位 |
| `emergency_contact_name` | `character varying(20)` | 应急联系人 |
| `emergency_contact_phone` | `character varying(20)` | 紧急联系人联系方式 |
| `leave_reason` | `integer` | 离职原因 |
| `system_type` | `integer` | 编制类型编码SYSTEM_STAFF_EMP_SYSTEM_TYPE |
| `service_status` | `integer` | 在职状态编码SYSTEM_STAFF_EMP_SERVICE_STATUS_TYPE |
| `entry_date` | `character varying(20)` | 入职日期 |
| `leave_date` | `character varying(20)` | 离职日期 |
| `police_org_code` | `character varying(50)` | 管辖单位编码 |
| `police_org_name` | `character varying(50)` | 管辖单位名 |
| `police_emp_name` | `character varying(50)` | 负责民警名 |
| `police_emp_num` | `character varying(50)` | 负责民警警号 |
| `police_emp_phone` | `character varying(50)` | 负责民警手机号 |
| `extend_field` | `text` | 扩展字段json |
| `extend_content` | `text` | 扩展字段内容 |
| `examine_time` | `bigint` | 审查时间 |
| `examine_detail` | `text` | 审查详情SYSTEM_STAFF_EMP_EXAMINE_TAG_TYPE |
| `examine_status` | `integer` | 审查结果SYSTEM_STAFF_EMP_EXAMINE_STATUS_TYPE |
| `control_status` | `integer` | 管控状态SYSTEM_STAFF_EMP_CONTROL_STATUS_TYPE |
| `import_id` | `bigint` | 导入ID |
| `police_emp_id` | `bigint` |   |
| `police_org_id` | `bigint` |   |
| `control_time` | `bigint` | 管控调整时间 |
| `security_card_no` | `character varying(20)` | 安检证号 |
| `safe_card_no` | `character varying(20)` | 保安证号 |
| `post_cn` | `character varying(64)` | 岗位中文 |
| `has_train` | `boolean` |   |

### `tbl_security_staff_statistic`
**描述**: 安检监督统计结果

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `data_date` | `character varying(20)` | 数据日期 yyyy-MM-dd |
| `data_month` | `character varying(20)` | 数据月份 yyyy-MM |
| `data_type` | `character varying(100)` | 数据类型 |
| `statistic_result` | `text` | 统计结果 |

### `tbl_security_station`
**描述**: 安检点位信息存储

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `name` | `character varying(32)` | 安检点位名称 |
| `subway_station_id` | `bigint` | 地点站点ID |
| `subway_station_name` | `character varying(128)` | 地铁站点名称 |
| `precinct_id` | `bigint` | 所属辖区ID--组织树，派出所类型的组织ID |
| `precinct` | `character varying(128)` | 所属辖区名称 |
| `subway_id` | `bigint` | 所属地铁ID |
| `subway_name` | `character varying(128)` | 所属地铁名称 |
| `company_id` | `character varying(128)` | 负责安检公司ID，字典配置的key(SECURITY_STATION_COMPANY) |
| `company_name` | `character varying(128)` | 负责安检公司名称 |
| `x_ray_machine_num` | `integer` | 通道式X关机数量 |
| `metal_detector_num` | `integer` | 手持式金属探测仪数量 |
| `liquid_detector_num` | `integer` | 危险液体探测仪数量 |
| `bomb_detector_num` | `integer` | 炸弹检测仪数量 |
| `emergency_baton_num` | `integer` | 应急棍数量 |
| `shield_num` | `integer` | 盾牌数量 |
| `exp_proof_blanket_num` | `integer` | 防爆毯数量 |
| `restraint_blanket_num` | `integer` | 约束毯数量 |
| `catch_fork_num` | `integer` | 抓捕叉数量 |
| `exp_proof_tank_num` | `integer` | 防爆罐数量 |
| `stab_resistant_cloth_num` | `integer` | 防刺服数量 |
| `exp_proof_helmet_num` | `integer` | 防爆头盔数量 |
| `sec_check_door_num` | `integer` | 安检门数量 |
| `sort` | `integer` | 排序-结合 importId 分批 |
| `import_id` | `bigint` | 导入ID |
| `site_place_relation_id` | `bigint` | 场所关联id |

### `tbl_security_sync_record`
**描述**: 安检预警同步记录时间戳表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `last_time` | `bigint` | 上次预警时间 |
| `create_time` | `bigint` | 创建时间 |
| `available` | `integer` | 是否有效  1生效  0不生效 |
| `update_time` | `bigint` | 更新时间 |
| `data_type` | `character varying(20)` | alarm 预警     packageNum 过包数     device 设备信息 |

### `tbl_sign_in`
**描述**: 民警签到表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `update_user_id` | `character varying(64)` |   |
| `available` | `boolean` |   |
| `police_emp_id` | `bigint` |   |
| `sign_time` | `bigint` |   |
| `location_relation_id` | `bigint` | 地点id tbl_sign_in_location_info.relation_id |
| `location_name` | `character varying(20)` | 签到地点名称 |
| `sign_type` | `integer` | 类型  1：上班  2：下班  3：签到 |
| `location_type` | `integer` | 定位类型  1：自动定位  2：手动定位 |
| `img_url` | `character varying(1024)` | 上下班/签到图片 |
| `remark` | `character varying(1024)` | 备注 |
| `location_info_type` | `integer` | 地点类型 1:站点 2:单位 |
| `location_code` | `character varying(64)` | 地点编码 |

### `tbl_sign_in_last_gps`
**描述**: APP最后一次的有效定位

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `lng` | `numeric(10,7)` | 经度 |
| `lat` | `numeric(10,7)` | 纬度 |
| `user_id` | `bigint` |   |
| `location_id` | `bigint` | 匹配到的位置id |
| `gps_time` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(64)` |   |
| `update_time` | `bigint` |   |
| `available` | `boolean` |   |
| `device_id` | `character varying(64)` |   |
| `mac` | `character varying(64)` |   |
| `meid` | `character varying(64)` |   |
| `location_code` | `character varying(64)` |   |
| `user_type` | `integer` |   |

### `tbl_sign_in_location`
**描述**: 签到定位地点表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `name` | `character varying(64)` | 名称 |
| `code` | `character varying(64)` | 编号，站点编号或其他地图元素编号 |
| `lng` | `numeric(10,7)` | 精度 |
| `lat` | `numeric(10,7)` | 纬度 |
| `sign_distance` | `integer` | 签到距离 |
| `available` | `boolean` |   |
| `create_user_id` | `character varying(64)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(64)` |   |
| `update_time` | `bigint` |   |

### `tbl_sign_in_location_info`
**描述**: 勤务管理-定位地点表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(64)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `location_name` | `character varying(64)` | 签到地点名称 |
| `relation_id` | `bigint` | 地点关联主键 |
| `location_code` | `character varying(64)` | 签到地点编码 |
| `lng` | `numeric(10,7)` | 经度 |
| `lat` | `numeric(10,7)` | 纬度 |
| `location_type` | `integer` | 地点类型 1:地铁站 2:单位 |
| `sign_distance` | `integer` | 签到距离限制 |

### `tbl_sign_in_relate_emp`
**描述**: 辅警签到历史关联人员表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(64)` |   |
| `update_time` | `bigint` |   |
| `available` | `boolean` |   |
| `source_police_emp_id` | `bigint` | 源警员主键 |
| `target_police_emp_id` | `bigint` | 关联警员主键 |
| `target_police_emp_code` | `character varying(64)` | 关联警员编码 |
| `target_police_emp_name` | `character varying(64)` | 关联警员姓名 |

### `tbl_site_checklist`
**描述**: 内保-检查表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `name` | `character varying(200)` |   |
| `checklist_type_id` | `bigint` | 检查单分类ID |
| `check_obj` | `character varying(1024)` | 检查对象，字符串数组 |

### `tbl_site_checklist_module`
**描述**: 内保-检查表详情

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `checklist_id` | `bigint` | 检查单ID |
| `module_cn` | `character varying(50)` | 检查类目名 |
| `area_type_no` | `character varying(20)` | 防护区域类型编码 |
| `area_type_cn` | `character varying(200)` | 防护区域类型名 |
| `region_no` | `character varying(20)` | 防护部位比编码 |
| `region_cn` | `character varying(200)` | 防护部位名 |
| `project` | `character varying(200)` | 检查项目 |
| `content` | `text` | 检查内容 |
| `module_no` | `character varying(20)` | 检查类目编码 |
| `form_type` | `integer` | 表单类型 |
| `items` | `character varying(500)` | 选项 |
| `module_sort` | `integer` | 模块排序 |
| `record_sort` | `integer` | 记录排序 |
| `checklist_name` | `character varying(256)` | 检查单名称 |

### `tbl_site_checklist_type`
**描述**: 内保-巡检检查单类型

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `type_name` | `character varying(255)` | 检查单类型名 |
| `sort` | `integer` | 排序 |

### `tbl_site_insepction_checklist`
**描述**: 内保-巡检检查表字段详情

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `module_cn` | `character varying(50)` | 检查类目名 |
| `area_type_no` | `character varying(20)` | 防护区域类型编码 |
| `area_type_cn` | `character varying(200)` | 防护区域类型名 |
| `region_no` | `character varying(20)` | 防护部位比编码 |
| `region_cn` | `character varying(200)` | 防护部位名 |
| `project` | `character varying(200)` | 检查项目 |
| `content` | `text` | 检查内容 |
| `risk_id` | `bigint` | 隐患信息 |
| `module_no` | `character varying(20)` | 检查类目编码 |
| `form_type` | `integer` | 表单类型 |
| `items` | `character varying(500)` | 选项 |
| `module_sort` | `integer` | 模块排序 |
| `record_sort` | `integer` | 记录排序 |
| `checklist_id` | `bigint` | 巡检检查单ID |
| `inspection_id` | `bigint` | 巡检计划ID |
| `checklist_type_id` | `bigint` | 检查单类型ID |
| `checklist_type_name` | `character varying(200)` | 检查单类型名 |
| `checklist_name` | `character varying(200)` | 检查单名称 |

### `tbl_site_inspection`
**描述**: 内保-巡检

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `name` | `character varying(200)` | 计划名称 |
| `executor_type` | `integer` | 执行主体类型 |
| `type` | `integer` | 巡检类型 |
| `start_time` | `bigint` | 开始时间 |
| `revolution_type` | `integer` | 周期类型，天/周/月 |
| `duration` | `bigint` | 单次计划持续时间 |
| `round_num` | `integer` | 循环次数 |
| `status` | `integer` | 执行状态 |
| `progress` | `double precision` | 进度 |
| `revolution_num` | `integer` | 自定义/周期次数 |
| `end_time` | `bigint` | 结束时间 |
| `is_revolution` | `boolean` | 是否周期计划 |
| `duration_type` | `integer` | 持续类型 |

### `tbl_site_inspection_executor`
**描述**: 内保-巡检执行人

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `inspection_id` | `bigint` | 巡检ID |
| `executor_type` | `integer` | 执行类型 |
| `police_emp_id` | `bigint` | 人员ID |
| `police_org_id` | `bigint` | 单位ID |
| `police_emp_tag` | `character varying(20)` | 人员标签 |
| `police_org_type` | `integer` | 单位类型 |

### `tbl_site_inspection_place`
**描述**: 内保-巡检场所

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `place_id` | `bigint` | 场所ID |
| `inspection_id` | `bigint` | 巡检计划ID |

### `tbl_site_inspection_subplan`
**描述**: 内保-巡检子计划

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `inspection_id` | `bigint` | 巡检ID |
| `start_time` | `bigint` | 开始时间 |
| `end_time` | `bigint` | 结束时间 |
| `name` | `character varying(200)` | 名字 |
| `status` | `integer` | 状态 |
| `progress` | `double precision` | 进度 |

### `tbl_site_place`
**描述**: 内保-场所

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_time` | `bigint` | 创建时间 |
| `update_time` | `bigint` | 更新时间 |
| `create_user_id` | `character varying(200)` | 创建人 |
| `update_user_id` | `character varying(200)` | 更新人 |
| `available` | `boolean` | 是否可用 |
| `name` | `character varying(200)` | 场所名称 |
| `phone` | `character varying(20)` | 场所电话 |
| `fenlei_no` | `character varying(20)` | 场所分类编码 |
| `fenlei_cn` | `character varying(200)` | 场所分类中文名 |
| `hangye_no` | `character varying(20)` | 行业编码 |
| `hangye_cn` | `character varying(200)` | 行业中文 |
| `hangye2_no` | `character varying(20)` | 二级行业编码 |
| `hangye2_cn` | `character varying(200)` | 二级行业中文 |
| `xingzhi_no` | `character varying(20)` | 性质编码 |
| `xingzhi_cn` | `character varying(200)` | 性质中文 |
| `xingzhi2_no` | `character varying(20)` | 性质小类编码 |
| `xingzhi2_cn` | `character varying(200)` | 性质小类中文 |
| `biaoqian` | `character varying(200)` | 场所标签 |
| `yingyezhuangtai_no` | `character varying(20)` | 营业状态编码 |
| `yingyezhuangtai_cn` | `character varying(20)` | 营业状态中文 |
| `jianzhucenshu` | `integer` | 建筑层数 |
| `jianzhumianji` | `double precision` | 建筑面积 |
| `shangyequyu` | `character varying(200)` | 商业区域 |
| `wifi` | `character varying(20)` | wifi |
| `shengshixian` | `character varying(200)` | 省市县 |
| `dizhi` | `character varying(500)` | 地址 |
| `lat` | `double precision` | 经度 |
| `lng` | `double precision` | 纬度 |
| `zhianfuzeren` | `character varying(50)` | 治安负责人 |
| `zhianshenfenzheng` | `character varying(20)` | 治安负责人身份证 |
| `zhianlianxidianhua` | `character varying(20)` | 治安负责人联系电话 |
| `zhianzhuzhi` | `character varying(500)` | 治安负责人住址 |
| `zerenqu` | `character varying(200)` | 责任区 |
| `shequ` | `character varying(200)` | 社区 |
| `police_org_id` | `bigint` | 所属派出所ID |
| `police_org_name` | `character varying(200)` | 所属派出所中文 |
| `neibaodengji_no` | `character varying(20)` | 内保登记编码 |
| `neibaodengji_cn` | `character varying(200)` | 内保登记中文 |
| `gssw_zuzhijigoudaima` | `character varying(200)` | 组织机构代码 |
| `gssw_yingyezhizhao` | `character varying(200)` | 营业执照 |
| `gssw_fazhaoriqi` | `character varying(200)` | 发照日期 |
| `gssw_nashuirenzhonglei` | `character varying(200)` | 纳税人种类 |
| `gssw_youwuzhengzhao_no` | `character varying(10)` | 有无证照 |
| `gssw_youwuzhengzhao_cn` | `character varying(10)` | 有无证照 |
| `gssw_zhuceziben` | `double precision` | 注册资本 |
| `gssw_youxiaoqi` | `character varying(20)` | 有效期 |
| `gssw_kaihuyinhang` | `character varying(200)` | 开户银行 |
| `gssw_jibenzhanghao` | `character varying(100)` | 基本账号 |
| `gssw_qitazhanghao` | `character varying(100)` | 其他账号 |
| `gssw_shuiwudengjihao` | `character varying(100)` | 税务登记号 |
| `gssw_dengjishijian` | `character varying(20)` | 登记时间 |
| `gssw_zhuceshijian` | `character varying(20)` | 注册时间 |
| `gssw_zhucedizhi` | `character varying(200)` | 注册地址 |
| `gssw_jingyingfanwei` | `character varying(500)` | 经营范围 |
| `gssw_beizhu` | `character varying(500)` | 备注 |
| `glxx_guanlibumen` | `character varying(200)` | 管理部门 |
| `glxx_fadingdaibiao` | `character varying(50)` | 法定代表人 |
| `glxx_fadingdaibiaoshenfenzheng` | `character varying(20)` | 法定代表身份证 |
| `glxx_fadingdaibiaolianxidianhua` | `character varying(20)` | 法定代表联系电话 |
| `glxx_fadingdaibiaoguojiadiqu` | `character varying(100)` | 法定代表国家地区 |
| `glxx_fadingdaibiaohuzhao` | `character varying(50)` | 法定代表护照 |
| `glxx_fadingdaibiaozhuzhi` | `character varying(200)` | 法定代表住址 |
| `glxx_shequguanzhuleibie` | `character varying(200)` | 社区关注类别 |
| `glxx_neibaoqiyehaodanweizhonglei` | `character varying(200)` | 内保企业号单位种类 |
| `rrzb_congyerenshu` | `integer` | 从业人数 |
| `rrzb_zhengshirenshu` | `integer` | 正式人数 |
| `rrzb_lizhituixiurenshu` | `integer` | 离退休人数 |
| `rrzb_linshirenshu` | `integer` | 临时工人数 |
| `rrzb_xiagangrenshu` | `integer` | 下岗人数 |
| `rrzb_waijirenshu` | `integer` | 外籍人数 |
| `rrzb_xinjiangrenshu` | `integer` | 新疆人数 |
| `rrzb_gangaotairenshu` | `integer` | 港澳台人数 |
| `rrzb_jingunshu` | `integer` | 警棍数 |
| `rrzb_diantaishu` | `integer` | 电台数 |
| `rrzb_qicheshu` | `integer` | 汽车数 |
| `rrzb_fanghushebeishu` | `character varying(200)` | 防护设备数 |
| `rrzb_yejianzhiban` | `character varying(200)` | 夜间值班 |
| `rwjf_qiandingzhianzerenshushijian` | `character varying(200)` | 签订治安责任书时间 |
| `rwjf_youwujifang_no` | `character varying(20)` | 有无技防 |
| `rwjf_youwujifang_cn` | `character varying(20)` | 有无技防 |
| `rwjf_youwujingwushi_no` | `character varying(20)` | 有无警务室 |
| `rwjf_youwujingwushi_cn` | `character varying(20)` | 有无警务室 |
| `rwjf_zhuanzhiminjingshu` | `integer` | 专职民警数 |
| `rwjf_jianzhiminjingshu` | `integer` | 兼职民警数 |
| `rwjf_zhuanzhifuzhushu` | `integer` | 专职辅助人数 |
| `rwjf_zhuanzhibaoweishu` | `integer` | 专职保卫人数 |
| `rwjf_jianzhibaoweishu` | `integer` | 兼职保卫人数 |
| `rwjf_baoweililiangshu` | `integer` | 保卫力量数 |
| `rwjf_baoanshu` | `integer` | 保安数 |
| `rwjf_huweiquanshu` | `integer` | 护卫犬数 |
| `rwjf_sui50baoanshu` | `integer` | 50岁保安人数 |
| `rwjf_gonganwangrenlianshexiangtou` | `character varying(20)` | 公安网联网人脸抓拍摄像头 |
| `rwjf_shexiangtoushu` | `integer` | 摄像头数 |
| `rwjf_neibaocongyerenyuan` | `character varying(200)` | 内保从业人员数 |
| `rwjf_shifoufankongzhongyaomubiao` | `character varying(20)` | 是否反恐重要目标 |
| `swdw_touzidanweixingzhi` | `character varying(200)` | 单位性质 |
| `swdw_touziguojia` | `text` | 投资国家 |
| `shxx_shenherenjinghao` | `character varying(20)` | 审核人警号 |
| `shxx_shenheriqi` | `character varying(20)` | 审核日期 |
| `suoshuqiye` | `character varying(200)` | 所属企业 |
| `column_102` | `integer` |   |
| `line` | `character varying(32)` | 线路 |
| `station_id` | `bigint` | 站点id |
| `subway_id` | `bigint` |   |
| `company_id` | `bigint` | 公司主键id |
| `zrmj` | `character varying(32)` | 责任民警 |
| `company_replica` | `boolean` | 公司副本 |

### `tbl_site_place_area`
**描述**: 内保-场所区域

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(20)` |   |
| `update_user_id` | `character varying(20)` |   |
| `available` | `boolean` |   |
| `place_id` | `bigint` | 场所ID |
| `area_type_no` | `character varying(20)` | 区域类型编码 |
| `area_type_cn` | `character varying(50)` | 区域类型名 |
| `area_name` | `character varying(200)` | 区域名称 |
| `region_no` | `character varying(20)` | 部位编码 |
| `region_cn` | `character varying(200)` | 部位名称 |
| `remark` | `character varying(200)` | 备注 |
| `sort` | `integer` | 排序 |

### `tbl_site_place_module`
**描述**: 内保-场所其他

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `type_name` | `character varying(255)` | 模块名 |
| `place_id` | `bigint` | 场所ID |
| `record` | `text` | 一条记录json |
| `type_sort` | `integer` | 模块排序 |

### `tbl_site_place_module_template`
**描述**: 内保-场所其他字段模板

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `type_name` | `character varying(200)` | 模块名 |
| `field_name` | `character varying(200)` | 字段名 |
| `field_sort` | `integer` | 字段排序 |
| `type_sort` | `integer` | 类型排序 |

### `tbl_site_task`
**描述**: 内保-填写的检查单

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `inspection_id` | `bigint` | 巡检ID |
| `subplan_id` | `bigint` | 检查单ID |
| `place_id` | `bigint` | 场所ID |
| `status` | `integer` | 检查单状态 0 待认领 1 待核查 2 为提交 3 已核查 4 缺核查 |
| `checklist_id` | `bigint` | 检查单ID |
| `fill_user_id` | `bigint` | 填表人 |
| `checklist_name` | `character varying(200)` | 检查单名称 |
| `subplan_name` | `character varying(200)` | 子计划名称 |
| `fill_time` | `bigint` | 填表时间 |
| `check_content` | `character varying(1024)` | 检查情况 |
| `check_img` | `character varying(2048)` | 现场图片 |
| `task_type` | `integer` | 任务类型，同巡检类型 |
| `finish_time` | `bigint` | 完成时间 |
| `risk_instance_id` | `character varying(256)` | 风险隐患工作流ID，整改复查任务时使用 |
| `start_time` | `bigint` | 任务开始时间 |
| `end_time` | `bigint` | 任务截止时间 |
| `get_task_time` | `bigint` | 领取任务时间 |

### `tbl_site_task_checklist`
**描述**: 内保-巡检任务检查单

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `task_id` | `bigint` | 任务ID |
| `subplan_id` | `bigint` | 巡检子计划ID |
| `subplan_name` | `character varying(256)` | 子计划名称 |
| `checklist_id` | `bigint` | 检查单ID |
| `checklist_name` | `character varying(200)` | 检查单名称 |
| `fill_user_id` | `bigint` | 填表人 |
| `fill_time` | `bigint` | 填表时间 |
| `status` | `integer` | 检查单状态 |

### `tbl_site_task_result`
**描述**: 内保-填写的检查单详情

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `task_id` | `bigint` | 巡检检查单ID |
| `result` | `text` | 填写结果 |
| `inspection_checklist_id` | `bigint` | 巡检检查单ID |
| `instance_id` | `character varying(64)` | 隐患ID |
| `risk_form` | `text` | 隐患表单 |
| `checklist_module_id` | `bigint` | 检查项ID |

### `tbl_situation_case`
**描述**: 案事件表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `report_area_code` | `character varying(64)` | 上报地行政区划代码 |
| `police_org_code` | `character varying(64)` | 公安机关机构代码 |
| `subway_station_code` | `character varying(64)` | 地铁站点编码 |
| `subway_station_name` | `character varying(64)` | 地铁站点名称 |
| `bus_route_code` | `character varying(64)` | 公交线路编码 |
| `bus_route_name` | `character varying(64)` | 公交公司名称 |
| `case_code` | `character varying(64)` | 案件编号 |
| `case_category` | `character varying(64)` | 案件类别 |
| `case_name` | `character varying(64)` | 案件名称 |
| `case_property` | `character varying(64)` | 案件属性 |
| `case_status` | `character varying(64)` | 案件状态 |
| `case_content` | `text` | 简要案情 |
| `case_summary` | `text` | 案情综述 |
| `case_source` | `character varying(64)` | 案件来源 |
| `case_theme` | `character varying(64)` | 案件主题词 |
| `case_processing_time` | `bigint` | 办理时间 |
| `case_cancel_time` | `bigint` | 销案时间 |
| `case_close_time` | `bigint` | 结案时间 |
| `case_solve_time` | `bigint` | 破案时间 |
| `case_solve_type` | `character varying(64)` | 破案类型 |
| `case_solve_brief_introduction` | `text` | 破案简况 |
| `happened_start_time` | `bigint` | 案事件发生开始时间 |
| `happened_end_time` | `bigint` | 案事件发生结束时间 |
| `happened_address_coordinate` | `character varying(64)` | 案发地点位置坐标系 |
| `happened_address_lat` | `numeric(10,7)` | 案发地点位置维度 |
| `happened_address_lng` | `numeric(10,7)` | 案发地点位置经度 |
| `happened_place` | `character varying(64)` | 案发场所 |
| `happened_location` | `character varying(64)` | 案发部位 |
| `happened_address` | `character varying(64)` | 案发地点 |
| `belong_police_org_code` | `character varying(64)` | 所属辖区编号 |
| `belong_police_org_name` | `character varying(64)` | 所属辖区名称 |
| `register_police_org_code` | `character varying(64)` | 立案单位编号 |
| `register_police_org_name` | `character varying(64)` | 立案单位名称 |
| `sponsor_police_org_code` | `character varying(64)` | 主办单位编号 |
| `sponsor_police_org_name` | `character varying(64)` | 主办单位名称 |
| `sponsor_police_org_type` | `character varying(64)` | 主办单位类型 |
| `sponsor_police_org_phone` | `character varying(64)` | 主办单位联系方式 |
| `sponsor_name` | `character varying(64)` | 主办人 |
| `sponsor1_phone` | `character varying(64)` | 主办人1联系方式 |
| `sponsor2_phone` | `character varying(64)` | 主办人2联系方式 |
| `accept_police_org_code` | `character varying(64)` | 受理单位编号 |
| `accept_police_org_name` | `character varying(64)` | 受理单位名称 |
| `accept_police_org_phone` | `character varying(64)` | 受理单位名称 |
| `accept_police_emp_code` | `character varying(64)` | 受理人编号 |
| `accept_police_emp_name` | `character varying(64)` | 受理人名称 |
| `accept_time` | `bigint` | 受理时间 |
| `suspect_property` | `character varying(64)` | 嫌疑人属性 |
| `suspect_accent` | `character varying(64)` | 嫌疑人口音 |
| `suspect_tag` | `character varying(64)` | 嫌疑人标示 |
| `suspect_real_situation` | `character varying(256)` | 嫌疑人现实情况 |
| `special_case_tag` | `character varying(64)` | 专案标志 |
| `crime_reason` | `character varying(256)` | 作案原因 |
| `preventable_case_type` | `character varying(64)` | 可防性案件类别 |
| `system_report_tag` | `boolean` | 系统上报标识 |
| `storage_time` | `bigint` | 数据入库时间 |
| `label_status` | `boolean` | 标注状态 |
| `expand_field1` | `character varying(1024)` | 拓展字段1 |
| `expand_field2` | `character varying(1024)` | 拓展字段2 |
| `expand_field3` | `character varying(1024)` | 拓展字段3 |
| `expand_field4` | `character varying(1024)` | 拓展字段4 |
| `expand_field5` | `character varying(1024)` | 拓展字段5 |
| `expand_field6` | `character varying(1024)` | 拓展字段6 |
| `expand_field7` | `character varying(1024)` | 拓展字段7 |
| `expand_field8` | `character varying(1024)` | 拓展字段8 |
| `expand_field9` | `character varying(1024)` | 拓展字段9 |
| `expand_field10` | `character varying(1024)` | 拓展字段10 |
| `expand_field11` | `character varying(1024)` | 拓展字段11 |
| `expand_field12` | `character varying(1024)` | 拓展字段12 |
| `expand_field13` | `character varying(1024)` | 拓展字段13 |
| `expand_field14` | `character varying(1024)` | 拓展字段14 |
| `expand_field15` | `character varying(1024)` | 拓展字段15 |
| `expand_field16` | `character varying(1024)` | 拓展字段16 |
| `expand_field17` | `character varying(1024)` | 拓展字段17 |
| `expand_field18` | `character varying(1024)` | 拓展字段18 |
| `expand_field19` | `character varying(1024)` | 拓展字段19 |
| `expand_field20` | `character varying(1024)` | 拓展字段20 |
| `case_type` | `character varying(64)` | 案件类型 |
| `case_sub_category` | `character varying(64)` | 案件副类别 |
| `informant_name` | `character varying(64)` | 报案人姓名 |
| `informant_sex` | `character varying(64)` | 报案人性别 |
| `informant_org_name` | `character varying(256)` | 报案人单位 |
| `informant_phone` | `character varying(256)` | 报案人联系方式 |
| `informant_time` | `bigint` | 报案时间 |
| `discovery_time` | `bigint` | 发现时间 |
| `case_belong_area_no` | `character varying(64)` | 案件所属区县编号 |
| `case_gate_detail_address` | `character varying(256)` | 案件门楼地址详情 |
| `case_belong_responsibility_org_name` | `character varying(256)` | 案件所属责任区 |
| `case_start_area_code` | `character varying(64)` | 案件发案地域代码 |
| `assist_police_emp_code` | `character varying(256)` | 协办人编号 |
| `assist_police_emp_name` | `character varying(256)` | 协办人名称 |
| `case_register_time` | `bigint` | 立案时间 |
| `register_approve_emp_code` | `character varying(256)` | 立案批准人编号 |
| `register_approve_emp_name` | `character varying(256)` | 立案批准人姓名 |
| `case_criminal_subject_type` | `character varying(256)` | 案件犯罪主体类型 |
| `case_involve_amount` | `numeric` | 案件涉案总金额 |
| `case_loss_amount` | `numeric` | 经济损失 |
| `case_check_in_time` | `bigint` | 案件登记时间 |
| `case_check_in_emp_code` | `character varying(256)` | 登记人编号 |
| `case_check_in_emp_name` | `character varying(256)` | 登记人姓名 |
| `case_check_in_org_name` | `character varying(256)` | 案件登记单位名称 |
| `relation_case_code` | `character varying(256)` | 关联案件编号 |
| `case_accept_type` | `character varying(64)` | 案件受理方式代码 |

### `tbl_situation_case_label`
**描述**: 警情标注表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `case_id` | `bigint` | 案件ID |
| `label_case_category` | `character varying(64)` | 案件类别 |
| `label_case_type` | `character varying(64)` | 确认案件类型 |
| `label_happened_subway_code` | `character varying(64)` | 发案地铁线路编号 |
| `label_happened_bus_route_code` | `character varying(64)` | 发案公交线路编号 |
| `label_happened_plate_no` | `character varying(64)` | 发案车辆车牌 |
| `label_happened_county` | `character varying(64)` | 发案地县区 |
| `label_happened_address` | `character varying(64)` | 发案地点 |
| `label_happened_time` | `bigint` | 发案时间 |
| `label_happened_subway_station_code` | `character varying(64)` | 发案地铁站点编号 |
| `label_happened_subway_name` | `character varying(64)` | 发案地铁线路名称 |
| `label_happened_subway_station_name` | `character varying(64)` | 发案地铁站点名称 |
| `label_happened_location` | `character varying(64)` | 部位 |
| `label_happened_bus_route_name` | `character varying(64)` | 发案公交线路名称 |
| `label_happened_bus_station_code` | `character varying(64)` | 发案公交站点编号 |
| `label_happened_bus_station_name` | `character varying(64)` | 发案公交站点名称 |
| `label_sponsor_police_org_code` | `character varying(64)` | 办案单位编号 |
| `label_sponsor_police_org_name` | `character varying(64)` | 办案单位名称 |
| `label_case_nature` | `character varying(64)` | 案发事件-性质 |
| `label_person_nature` | `character varying(64)` | 案发人物-性质 |
| `label_modus_operandi` | `character varying(64)` | 作案手法 |
| `label_remark` | `character varying(64)` | 备注 |
| `label_repeat` | `boolean` | 是否为重复案件 |
| `label_repeat_case_code` | `character varying(64)` | 标记的重复案件编号 |
| `label_expand_field1` | `character varying(1024)` | 拓展字段1 |
| `label_expand_field2` | `character varying(1024)` | 拓展字段2 |
| `label_expand_field3` | `character varying(1024)` | 拓展字段3 |
| `label_expand_field4` | `character varying(1024)` | 拓展字段4 |
| `label_expand_field5` | `character varying(1024)` | 拓展字段5 |
| `label_expand_field6` | `character varying(1024)` | 拓展字段6 |
| `label_expand_field7` | `character varying(1024)` | 拓展字段7 |
| `label_expand_field8` | `character varying(1024)` | 拓展字段8 |
| `label_expand_field9` | `character varying(1024)` | 拓展字段9 |
| `label_expand_field10` | `character varying(1024)` | 拓展字段10 |
| `label_expand_field11` | `character varying(1024)` | 拓展字段11 |
| `label_expand_field12` | `character varying(1024)` | 拓展字段12 |
| `label_expand_field13` | `character varying(1024)` | 拓展字段13 |
| `label_expand_field14` | `character varying(1024)` | 拓展字段14 |
| `label_expand_field15` | `character varying(1024)` | 拓展字段15 |
| `label_expand_field16` | `character varying(1024)` | 拓展字段16 |
| `label_expand_field17` | `character varying(1024)` | 拓展字段17 |
| `label_expand_field18` | `character varying(1024)` | 拓展字段18 |
| `label_expand_field19` | `character varying(1024)` | 拓展字段19 |
| `label_expand_field20` | `character varying(1024)` | 拓展字段20 |
| `label_handle_result` | `character varying(64)` | 打处结果 |
| `label_handle_info` | `character varying(1024)` | 处理信息 |

### `tbl_situation_event`
**描述**: 警情表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `report_area_code` | `character varying(64)` | 上报地行政区划代码 |
| `police_org_code` | `character varying(64)` | 公安机关机构代码 |
| `subway_station_code` | `character varying(64)` | 地铁站点代码 |
| `subway_station_name` | `character varying(64)` | 地铁站点名称 |
| `bus_route_code` | `character varying(64)` | 公交线路代码 |
| `bus_route_name` | `character varying(64)` | 公交线路名称 |
| `event_code` | `character varying(64)` | 警情编号 |
| `event_type` | `character varying(64)` | 警情类型 |
| `event_content` | `text` | 简要警情 |
| `event_property` | `character varying(64)` | 警情属性 |
| `event_approve_result` | `character varying(256)` | 警情审批结果 |
| `alarm_type` | `character varying(64)` | 报警方式 |
| `alarm_content` | `text` | 报警内容 |
| `alarm_phone` | `character varying(256)` | 报警电话 |
| `alarm_time` | `bigint` | 报警时间 |
| `alarm_person_name` | `character varying(64)` | 报警人_姓名 |
| `alarm_person_phone` | `character varying(256)` | 报警人_联系电话 |
| `alarm_person_gender` | `character varying(256)` | 报警人_性别代码 |
| `alarm_address` | `character varying(128)` | 警情报警地点 |
| `alarm_address_lng` | `numeric(10,7)` | 警情报警位置经度 |
| `alarm_address_lat` | `numeric(10,7)` | 警情报警位置纬度 |
| `alarm_address_coordinate` | `character varying(10)` | 警情报警位置坐标系 |
| `alarm_belong_police_org_code` | `character varying(64)` | 报警地所属辖区编号 |
| `alarm_belong_police_org_name` | `character varying(64)` | 报警第所属辖区名称 |
| `happened_belong_police_org_code` | `character varying(64)` | 案发地所属辖区编号 |
| `happened_belong_police_org_name` | `character varying(64)` | 案发地所属辖区名称 |
| `happened_address` | `character varying(128)` | 警情案发地点 |
| `happened_address_lng` | `numeric(10,7)` | 警情案发位置经度 |
| `happened_address_lat` | `numeric(10,7)` | 警情案发位置维度 |
| `happened_address_coordinate` | `character varying(10)` | 警情案发位置坐标系 |
| `happened_place` | `character varying(64)` | 事发场所 |
| `happened_location` | `character varying(64)` | 事发部位 |
| `happened_start_time` | `bigint` | 事发时间初值 |
| `happened_end_time` | `bigint` | 事发时间终值 |
| `happened_reason` | `character varying(256)` | 事发原因 |
| `receive_type` | `character varying(64)` | 接警类型 |
| `receive_time` | `bigint` | 接警时间 |
| `receive_police_org_code` | `character varying(64)` | 接警单位编号 |
| `receive_police_org_name` | `character varying(64)` | 接警单位名称 |
| `handle_tag` | `character varying(64)` | 处警标示 |
| `handle_type` | `character varying(64)` | 处警类别 |
| `handle_time` | `bigint` | 处警时间 |
| `handle_person_name` | `character varying(64)` | 处警人 |
| `handle_police_org_code` | `character varying(64)` | 处警单位编号 |
| `handle_police_org_name` | `character varying(64)` | 处警单位名称 |
| `handle_result` | `text` | 处警结果 |
| `process_result` | `text` | 处理结果 |
| `dangerous_item_type` | `character varying(64)` | 危险物质类型 |
| `relation_case_code` | `character varying(64)` | 关联案件编号 |
| `relation_case_status` | `character varying(64)` | 关联案件状态 |
| `label_status` | `boolean` | 标注状态 |
| `expand_field1` | `character varying(1024)` | 拓展字段1 |
| `expand_field2` | `text` | 拓展字段2 |
| `expand_field3` | `character varying(1024)` | 拓展字段3 |
| `expand_field4` | `character varying(1024)` | 拓展字段4 |
| `expand_field5` | `character varying(1024)` | 拓展字段5 |
| `expand_field6` | `character varying(1024)` | 拓展字段6 |
| `expand_field7` | `character varying(1024)` | 拓展字段7 |
| `expand_field8` | `character varying(1024)` | 拓展字段8 |
| `expand_field9` | `character varying(1024)` | 拓展字段9 |
| `expand_field10` | `character varying(1024)` | 拓展字段10 |
| `expand_field11` | `character varying(1024)` | 拓展字段11 |
| `expand_field12` | `character varying(1024)` | 拓展字段12 |
| `expand_field13` | `character varying(1024)` | 拓展字段13 |
| `expand_field14` | `character varying(1024)` | 拓展字段14 |
| `expand_field15` | `character varying(1024)` | 拓展字段15 |
| `expand_field16` | `character varying(1024)` | 拓展字段16 |
| `expand_field17` | `character varying(1024)` | 拓展字段17 |
| `expand_field18` | `character varying(1024)` | 拓展字段18 |
| `expand_field19` | `character varying(1024)` | 拓展字段19 |
| `expand_field20` | `character varying(1024)` | 拓展字段20 |
| `handle_person_code` | `character varying(64)` | 处警人编号 |
| `event_call_type_code` | `character varying(1024)` | 警情来话类别代码 |
| `event_phone_user_info` | `character varying(1024)` | 报警电话用户信息 |
| `event_phone_user_address` | `character varying(1024)` | 报警电话用户地址 |
| `record_org_code` | `character varying(1024)` | 登记单位编号 |
| `record_time` | `bigint` | 登记时间 |
| `record_name` | `character varying(1024)` | 登记人姓名 |
| `modify_name` | `character varying(1024)` | 修改人姓名 |
| `receive_name` | `character varying(1024)` | 接警人姓名 |
| `handle_detailed_address` | `character varying(1024)` | 处警详细地点 |
| `record_person_code` | `character varying(1024)` | 登记人编号 |
| `case_receiver` | `character varying(1024)` | 案件受理人 |
| `case_receive_org_code` | `character varying(1024)` | 案件受理单位编号 |
| `leader_handle_time` | `bigint` | 领导处理时间 |
| `handle_result_code` | `character varying(1024)` | 处警结果代码 |
| `handle_feedback_time` | `bigint` | 处警反馈时间 |
| `event_time_superior_limit` | `bigint` | 事发时间上限 |
| `event_time_low_limit` | `bigint` | 事发时间下限 |
| `extra_process_result` | `character varying(1024)` | 补充处理结果 |
| `handle_person_contact` | `character varying(1024)` | 处警人联系方式 |
| `detailed_address` | `character varying(1024)` | 详址 |
| `record_org_name` | `character varying(1024)` | 登记单位名称 |
| `dealwith_org_id` | `bigint` | 处警单位id |
| `dealwith_time` | `bigint` | 处警时间 |
| `dealwith_emp_name` | `character varying(128)` | 处警人 |
| `incident_station_name` | `character varying(128)` | 发生地点 |
| `dealwith_result` | `character varying(512)` | 处理结果 |
| `dealwith_emp_no` | `character varying(128)` | 处警人警号 |

### `tbl_situation_event_issue`
**描述**: 警情下发表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_user_id` | `character varying(32)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(32)` |   |
| `update_time` | `bigint` |   |
| `available` | `boolean` |   |
| `event_code` | `character varying(64)` | 警情编号 |
| `event_receive_time` | `bigint` | 接警时间 |
| `issue_time` | `bigint` | 处警时间  点击开始处警时的时间 |
| `issue_status` | `integer` | 记录状态 -1 已撤回 1 已下发  2 处警中  3 处警结束   99 已过期 超过接警时间一段时间后仍然没有被处理 |
| `issue_emp` | `character varying(5120)` | 下发人 json 数组 数据来自tbl_base_police_emp [{id, code, name}] |
| `handle_emp` | `bigint` | 处警人主键 |
| `video_status` | `integer` | 录像状态 0 初始状态未录像  1 录像中   2 录像结束 |
| `video_start_time` | `bigint` | 开始录像时间 |
| `video_stop_time` | `bigint` | 结束录像时间 |
| `video_url` | `character varying(1024)` | 录像地址 |

### `tbl_situation_event_label`
**描述**: 警情标注表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `event_id` | `bigint` | 警情Id |
| `label_event_category` | `character varying(64)` | 警情类别 |
| `label_happened_subway_code` | `character varying(64)` | 事发地铁线路编号 |
| `label_happened_subway_name` | `character varying(64)` | 事发地铁线路名称 |
| `label_happened_subway_station_code` | `character varying(64)` | 发案地铁站点编号 |
| `label_happened_subway_station_name` | `character varying(64)` | 发案地铁站点名称 |
| `label_happened_bus_route_code` | `character varying(64)` | 发案公交线路编号 |
| `label_happened_bus_route_name` | `character varying(64)` | 发案公交线路名称 |
| `label_happened_bus_station_code` | `character varying(64)` | 发案公交站点编号 |
| `label_happened_bus_station_name` | `character varying(64)` | 发案公交站点名称 |
| `label_happened_start_time` | `bigint` | 事发时间终值 |
| `label_happened_end_time` | `bigint` |   |
| `label_happened_address` | `character varying(64)` | 发案地点 |
| `label_happened_county` | `character varying(64)` | 发案地县区 |
| `label_happened_plate_no` | `character varying(64)` | 发案车辆车牌 |
| `label_happened_location` | `character varying(64)` | 部位 |
| `label_handle_police_org_code` | `character varying(64)` | 处警单位编号 |
| `label_handle_police_org_name` | `character varying(64)` | 处警单位名称 |
| `label_alarm_type` | `character varying(64)` | 报警方式 |
| `label_event_type` | `character varying(64)` | 确认警情类型 |
| `label_case_type_event` | `boolean` | 案件类警情 |
| `label_case_nature` | `character varying(64)` | 案发事件-性质 |
| `label_person_nature` | `character varying(64)` | 案发人物-性质 |
| `label_modus_operandi` | `character varying(64)` | 作案手法 |
| `label_not_event` | `character varying(64)` | 是否为违改非警情 |
| `label_return_visit_status` | `boolean` | 回访状态 |
| `label_return_visit_time` | `bigint` | 回访时间 |
| `label_return_visitor1_code` | `character varying(64)` | 回访人1编号 |
| `label_return_visitor1_name` | `character varying(64)` | 回访人1姓名 |
| `label_return_visitor2_code` | `character varying(64)` | 回访人2编号 |
| `label_return_visitor2_name` | `character varying(64)` | 回访人2姓名 |
| `label_remark` | `character varying(64)` | 备注 |
| `label_repeat` | `boolean` | 标记为重复警情 |
| `label_repeat_event_code` | `character varying(64)` | 标记的重复警情编号 |
| `label_expand_field1` | `character varying(1024)` | 拓展字段1 |
| `label_expand_field2` | `character varying(1024)` | 拓展字段2 |
| `label_expand_field3` | `character varying(1024)` | 拓展字段3 |
| `label_expand_field4` | `character varying(1024)` | 拓展字段4 |
| `label_expand_field5` | `character varying(1024)` | 拓展字段5 |
| `label_expand_field6` | `character varying(1024)` | 拓展字段6 |
| `label_expand_field7` | `character varying(1024)` | 拓展字段7 |
| `label_expand_field8` | `character varying(1024)` | 拓展字段8 |
| `label_expand_field9` | `character varying(1024)` | 拓展字段9 |
| `label_expand_field10` | `character varying(1024)` | 拓展字段10 |
| `label_expand_field11` | `character varying(1024)` | 拓展字段11 |
| `label_expand_field12` | `character varying(1024)` | 拓展字段12 |
| `label_expand_field13` | `character varying(1024)` | 拓展字段13 |
| `label_expand_field14` | `character varying(1024)` | 拓展字段14 |
| `label_expand_field15` | `character varying(1024)` | 拓展字段15 |
| `label_expand_field16` | `character varying(1024)` | 拓展字段16 |
| `label_expand_field17` | `character varying(1024)` | 拓展字段17 |
| `label_expand_field18` | `character varying(1024)` | 拓展字段18 |
| `label_expand_field19` | `character varying(1024)` | 拓展字段19 |
| `label_expand_field20` | `character varying(1024)` | 拓展字段20 |
| `label_case_event_type` | `character varying(64)` | 案件类警情类型,字典 |
| `label_handle_big_type` | `character varying(64)` | 处警大类 |
| `label_handle_middle_type` | `character varying(64)` | 处警中类 |
| `label_handle_small_type` | `character varying(64)` | 处警小类 |

### `tbl_situation_event_sync_record`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `event_code` | `character varying(64)` | 警情编号 |
| `status` | `integer` | 0未下发1已下发2已接受3已处警4已到场5已完成 |
| `issue_time` | `bigint` | 警情下发时间 |
| `alarm_x` | `character varying(32)` | 报警x坐标 |
| `alarm_y` | `character varying(32)` | 报警y坐标 |
| `receive_time` | `bigint` | 接警时间 |
| `receive_x` | `character varying(64)` | 接警x坐标 |
| `receive_y` | `character varying(64)` | 接警y坐标 |
| `handle_emp` | `bigint` | 处警人主键 |
| `handle_name` | `character varying(64)` | 处警人姓名 |
| `handle_code` | `character varying(32)` | 处警人编号 |
| `handle_police_org_code` | `character varying(32)` | 处警人所属组织编码 |
| `arrive_x` | `character varying(64)` | 到达x坐标 |
| `arrive_y` | `character varying(64)` | 到达y坐标 |
| `camera_num` | `character varying(64)` | 执法记录仪编号 |
| `video_start_time` | `bigint` | 开始录像时间 |
| `video_stop_time` | `bigint` | 结束录像时间 |
| `marked_x` | `character varying(64)` | 标注x坐标 |
| `marked_y` | `character varying(64)` | 标注y坐标 |
| `image_base64` | `text` | 反馈图片 |
| `available` | `boolean` | true |
| `create_user_id` | `character varying(32)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(32)` |   |
| `update_time` | `bigint` |   |
| `receive_alarm_no` | `character varying(64)` | 接警单号 |
| `responsible_department` | `character varying(16)` | 责任部门 |
| `department_id` | `character varying(32)` |   |
| `alarm_time` | `character varying(64)` | 报警时间 |
| `handle_police_org_name` | `character varying(32)` | 处警人所属组织名称 |

### `tbl_situation_field_config`
**描述**: 字段配置表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `table_name` | `character varying(64)` | 表名 |
| `field_name` | `character varying(64)` | 字段名，驼峰 |
| `field_name_cn` | `character varying(64)` | 字段中文名称 |
| `description` | `character varying(256)` | 描述 |
| `dict_type` | `character varying(64)` | 字典类型 |
| `default_type` | `character varying(64)` | 默认值类型, enter:人工输入, baseTable:基础信息表选取, dict:字典表选取 |
| `default_value` | `character varying(64)` | 默认值, 具体含义根据defaultType去判定 |
| `interaction_type` | `character varying(64)` | 交互方式 |
| `enable` | `boolean` | 是否启用 |
| `require` | `boolean` | 是否必填 |
| `system_field` | `boolean` | 是否是系统字段 |
| `sort` | `integer` | 排序 |

### `tbl_situation_issue_emp`
**描述**: 警情下发人员表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_user_id` | `character varying(32)` |   |
| `create_time` | `bigint` |   |
| `update_user_id` | `character varying(32)` |   |
| `update_time` | `bigint` |   |
| `available` | `boolean` |   |
| `event_code` | `character varying(64)` | 警情编号 |
| `event_receive_time` | `bigint` | 接警时间 |
| `issue_emp` | `bigint` | 下发人主键 |

### `tbl_situation_report`
**描述**: 报表记录表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `file_name` | `character varying(64)` | 文件名 |
| `file_url` | `character varying(256)` | 文件下载地址 |
| `generation_time` | `bigint` | 生成时间 |
| `data_type` | `character varying(64)` | 数据类型，event：警情报表，case：案件报表 |

### `tbl_smart_plan_command_role`
**描述**: 智能预案指挥体系角色信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(128)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(128)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识 |
| `role_name` | `character varying(64)` | 指挥体系模板名称 |
| `job_duty` | `character varying(512)` | 角色职责 |

### `tbl_smart_plan_command_template`
**描述**: 智能预案指挥体系模板

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(128)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(128)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识 |
| `smart_plan_id` | `bigint` | 智能预案id |
| `emp_id` | `bigint` | 人员id |
| `emp_name` | `character varying(64)` | 人员名称 |
| `role_name` | `character varying(64)` | 角色名称 |
| `job_duty` | `character varying(512)` | 角色职责 |

### `tbl_smart_plan_info`
**描述**: 智能预案模板信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(128)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(128)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识 |
| `name` | `character varying(128)` | 智能预案模板名称 |
| `plan_id` | `bigint` | 预案id |
| `event_type` | `character varying(64)` | 事件类别 |
| `event_level` | `character varying(64)` | 事件等级 |

### `tbl_smart_plan_rule`
**描述**: 智能触发规则表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(128)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(128)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识 |
| `rule_name` | `character varying(128)` | 触发规则名称 |
| `limit_time` | `bigint` | 触发规则限制 |
| `smart_plan_id` | `bigint` | 智能预案id |

### `tbl_smart_plan_rule_trigger`
**描述**: 智能触发规则和触发因子关联表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(128)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(128)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识 |
| `rule_id` | `bigint` | 触发规则id |
| `trigger_id` | `bigint` | 触发id |

### `tbl_smart_plan_trigger`
**描述**: 智能预案触发因子配置表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(128)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(128)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识 |
| `business_type` | `character varying(64)` | 消息——业务类型 |
| `trigger_class_name` | `character varying(200)` | 业务触发po类名 |
| `trigger_field` | `character varying(64)` | 业务触发属性名称 |
| `trigger_value` | `character varying(64)` | 业务触发值 |
| `trigger_field_name` | `character varying(64)` | 业务触发属性中文名称 |

### `tbl_smart_plan_trigger_log`
**描述**: 智能预案触发日志

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(128)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(128)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识 |
| `business_type` | `character varying(64)` | 消息业务类型 |
| `business_id` | `bigint` | 消息业务详情id |
| `trigger_location_code` | `character varying(64)` | 触发地点编码 |
| `trigger_time` | `bigint` | 触发时间 |
| `trigger_result` | `boolean` | 触发结果 |
| `trigger_id` | `bigint` | 触发因子id |
| `smart_plan_id` | `bigint` | 智能预案id |
| `smart_rule_id` | `bigint` | 智能预案触发规则id |

### `tbl_staff_emp`
**描述**: 从业人员

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `face` | `text` | 图片json |
| `name` | `character varying(50)` | 人员姓名 |
| `gender` | `integer` | 性别代码,字典SYSTEM_STAFF_EMP_GENDER_TYPE |
| `nation` | `character varying(32)` | 民族代码SYSTEM_COMMON_NATION |
| `id_type` | `integer` | 证件类型SYSTEM_STAFF_EMP_ID_TYPE_TYPE |
| `id_no` | `character varying(50)` | 证件号码 |
| `degree` | `integer` | 学历代码SYSTEM_STAFF_EMP_DEGREE_TYPE |
| `phone` | `character varying(64)` | 联系方式 |
| `residence_address` | `character varying(250)` | 户籍地址 |
| `current_address` | `character varying(250)` | 现住址 |
| `industry` | `integer` | 行业，出租，网约等SYSTEM_STAFF_EMP_INDUSTRY_TYPE |
| `company_id` | `bigint` | 公司ID |
| `company_name` | `character varying(200)` | 公司名 |
| `job_number` | `character varying(50)` |   |
| `post` | `integer` | 岗位字典键SYSTEM_STAFF_EMP_POST_TYPE |
| `focus_post` | `boolean` | 是否重点岗位 |
| `emergency_contact_name` | `character varying(20)` | 应急联系人 |
| `emergency_contact_phone` | `character varying(20)` | 紧急联系人联系方式 |
| `leave_reason` | `integer` | 离职原因 |
| `system_type` | `integer` | 编制类型编码SYSTEM_STAFF_EMP_SYSTEM_TYPE |
| `service_status` | `integer` | 在职状态编码SYSTEM_STAFF_EMP_SERVICE_STATUS_TYPE |
| `entry_date` | `character varying(20)` | 入职日期 |
| `leave_date` | `character varying(20)` | 离职日期 |
| `police_org_code` | `character varying(50)` | 管辖单位编码 |
| `police_org_name` | `character varying(50)` | 管辖单位名 |
| `police_emp_name` | `character varying(50)` | 负责民警名 |
| `police_emp_num` | `character varying(50)` | 负责民警警号 |
| `police_emp_phone` | `character varying(50)` | 负责民警手机号 |
| `extend_field` | `text` | 扩展字段json |
| `extend_content` | `text` | 扩展字段内容 |
| `examine_time` | `bigint` | 审查时间 |
| `examine_detail` | `text` | 审查详情SYSTEM_STAFF_EMP_EXAMINE_TAG_TYPE |
| `examine_status` | `integer` | 审查结果SYSTEM_STAFF_EMP_EXAMINE_STATUS_TYPE |
| `control_status` | `integer` | 管控状态SYSTEM_STAFF_EMP_CONTROL_STATUS_TYPE |
| `import_id` | `bigint` | 导入ID |
| `police_emp_id` | `bigint` |   |
| `police_org_id` | `bigint` |   |
| `control_time` | `bigint` | 管控调整时间 |
| `security_card_no` | `character varying(20)` | 安检证号 |
| `safe_card_no` | `character varying(20)` | 保安证号 |
| `post_cn` | `character varying(64)` | 岗位中文 |
| `has_train` | `boolean` | 是否有过培训 |
| `create_user_name` | `character varying(50)` | 创建人姓名 |
| `key_person` | `boolean` |   |

### `tbl_staff_emp_add_message`
**描述**: 从业人员新增信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `add_time` | `bigint` | 新增时间 |
| `add_num` | `bigint` | 新增数量 |
| `has_read` | `boolean` | 是否已读 |
| `type` | `integer` | 消息类型, 1:新增人员, 2:待审批消息, 3:审批完成消息 |

### `tbl_staff_emp_count`
**描述**: 每月人员统计

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `total` | `integer` | 从业人员总数 |
| `control` | `integer` | 列管总数 |
| `visit` | `integer` | 走访总数 |
| `date` | `integer` | 日期，yyyyMM |
| `industry` | `integer` | 行业 |

### `tbl_staff_emp_extend_template`
**描述**: 从业人员扩展字段模板

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying` |   |
| `update_user_id` | `character varying` |   |
| `available` | `boolean` |   |
| `template` | `character varying(2000)` | 模板值 |

### `tbl_staff_emp_tag`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying` |   |
| `update_user_id` | `character varying` |   |
| `available` | `boolean` |   |
| `tag_key` | `character varying(50)` | 标签键 |
| `tag_name` | `character varying(50)` | 标签名 |
| `emp_id` | `bigint` | 人员ID |

### `tbl_staff_examine_emp`
**描述**: 从业人员审查详情

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `emp_id` | `bigint` | 从业人员ID |
| `examine_record_id` | `bigint` | 审查记录ID |
| `unusual_new` | `boolean` | 是否新增异常 |
| `examine_change` | `integer` | 审查详情变更，是/否/首次SYSTEM_STAFF_EMP_EXAMINE_CHANGE_TYPE |
| `examine_status` | `integer` | 审查结果SYSTEM_STAFF_EMP_EXAMINE_STATUS_TYPE |
| `examine_detail` | `text` | 审查详情SYSTEM_STAFF_EMP_EXAMINE_TAG_TYPE |
| `examine_time` | `bigint` | 审查时间 |
| `control_status` | `integer` | 人员管控状态 |
| `key_person` | `boolean` |   |

### `tbl_staff_examine_message`
**描述**: 背景审查用户消息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `user_id` | `character varying(50)` | 用户ID |
| `examine_record_id` | `bigint` | 背景审查记录ID |

### `tbl_staff_examine_record`
**描述**: 从业人员背景审查发起记录

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `start_time` | `bigint` | 审查开始时间 |
| `end_time` | `bigint` | 审查结束时间 |
| `run_type` | `integer` | 发起类型，手动/自动SYSTEM_STAFF_EMP_EXAMINE_RUN_TYPE |
| `police_emp_name` | `character varying(50)` | 发起人姓名 |
| `police_emp_num` | `character varying(50)` | 发起人警号 |
| `police_emp_id` | `bigint` | 发起人用户ID |
| `police_org_id` | `bigint` | 警员ID |
| `police_org_name` | `character varying(50)` | 单位名 |
| `police_org_code` | `character varying(50)` | 单位编码 |
| `schedule_status` | `integer` | 任务运行状态SYSTEM_STAFF_EMP_EXAMINE_SCHEDULE_STATUS_TYPE |
| `third_examine_id` | `character varying(256)` | 第三方背审ID |

### `tbl_staff_operate_annex`
**描述**: 从业人员操作记录附件

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `operate_type` | `integer` | 类型SYSTEM_STAFF_EMP_OPERATE_TYPE |
| `operate_id` | `bigint` | 操作ID |
| `path` | `character varying(255)` | 路径 |
| `name` | `character varying(255)` | 文件名 |
| `file_type` | `integer` | 文件类型 |
| `file_size` | `bigint` | 文件大小 |

### `tbl_staff_operate_control`
**描述**: 从业人员管控记录操作

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `control_status` | `integer` | 现在的管控状态SYSTEM_STAFF_EMP_CONTROL_STATUS_TYPE |
| `control_content` | `text` | 操作理由 |
| `police_emp_id` | `bigint` | 警员ID |
| `police_emp_num` | `character varying(50)` | 警号 |
| `police_emp_name` | `character varying(50)` | 警员姓名 |
| `control_time` | `bigint` |   |
| `police_emp_phone` | `character varying(20)` |   |

### `tbl_staff_operate_index`
**描述**: 从业人员操作记录

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `emp_id` | `bigint` | 人员ID |
| `operate_time` | `bigint` | 操作时间 |
| `operate_type` | `integer` | 操作类型SYSTEM_STAFF_EMP_OPERATE_TYPE |
| `operate_id` | `bigint` | 操作ID |
| `operate_detail_type` | `integer` | 操作类型详情，根据operate_type变化 |

### `tbl_staff_operate_visit`
**描述**: 从业人员走访记录

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `emp_id` | `bigint` | 人员ID |
| `visit_time` | `bigint` | 访问时间 |
| `visit_content` | `text` | 访问内容 |
| `police_emp_id` | `bigint` | 警员ID |
| `police_emp_num` | `character varying(50)` | 警员警号 |
| `police_emp_name` | `character varying(50)` | 警员姓名 |
| `police_emp_phone` | `character varying(20)` |   |

### `tbl_station_risk_assessment`
**描述**: 站点风险评估表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `station_id` | `bigint` | 站点ID |
| `cal_time` | `bigint` | 评估时间 |
| `risk_points` | `character varying(64)` | 风险值 |

### `tbl_station_risk_assessment_detail`
**描述**: 站点风险评估详情表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `risk_assessment_id` | `bigint` | 风险评估ID |
| `item_key` | `character varying(64)` | 数据项key |
| `item_name` | `character varying(64)` | 数据项名称 |
| `item_cal_points` | `character varying(64)` | 计算分值 |
| `item_origin_points` | `character varying(64)` | 原始分值 |
| `parent_item_key` | `character varying(64)` | 父级数据项key |
| `start_time` | `bigint` | 数据开始时间 |
| `end_time` | `bigint` | 数据结束时间 |

### `tbl_station_risk_item_config`
**描述**: 站点风险评估数据项配置表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `item_key` | `character varying(64)` | 数据项key |
| `item_name` | `character varying(64)` | 数据项名称 |
| `item_level` | `integer` | 数据项等级, 1,2,3 |
| `weight` | `character varying(64)` | 权重 |
| `cal_type` | `character varying(64)` | 计算类型, 1:等差赋值, 2:阶梯赋值 |
| `cal_rule` | `character varying(1024)` | 计算规则,json格式 |
| `parent_item_key` | `character varying(64)` | 父节点数据项 |

### `tbl_station_ue`
**描述**: 5G定位设备表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(64)` |   |
| `update_user_id` | `character varying(64)` |   |
| `available` | `boolean` |   |
| `ue_id` | `character varying(64)` | 设备UE号 |

### `tbl_statistics_check_point`
**描述**: 安检点统计表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间 |
| `available` | `boolean` | 是否有效 |
| `station_id` | `bigint` | 站点ID |
| `device_id` | `character varying(64)` | 安检设备ID |
| `security_check` | `integer` | 安检包裹数 |
| `statistics_time` | `bigint` | 统计日期 |

### `tbl_statistics_compre`
**描述**: 综合统计表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间 |
| `available` | `boolean` | 是否有效 |
| `police_org_id` | `bigint` | 单位ID |
| `key_person_warning` | `integer` | 预警统计 - 重点人员预警次数 |
| `passenger_flow_warning` | `integer` | 预警统计 - 客流预警次数 |
| `security_check_warning` | `integer` | 预警统计 - 安检违禁品预警数 |
| `police` | `integer` | 出动警力 - 民警数 |
| `auxiliary_police` | `integer` | 出动警力 - 辅警数 |
| `prevention_treatment` | `integer` | 出动警力 - 群防群治 |
| `police_communication` | `integer` | 身份查验情况 - 警务通 |
| `blue_letter` | `integer` | 身份查验情况 - 蓝信 |
| `pda` | `integer` | 身份查验情况 - PDA |
| `investigation` | `integer` | 身份查验情况 - 盘查抓获 |
| `drug_record` | `integer` | 身份查验情况 - 吸毒前科 |
| `other_violations` | `integer` | 身份查验情况 - 其他违法 |
| `people_inquiries` | `integer` | 服务群众 - 接受群众问询 |
| `pick_up` | `integer` | 服务群众 - 捡拾物品（个） |
| `masses_other` | `integer` | 服务群众 - 其他 |
| `distribution` | `integer` | 101情况 - 下发数 |
| `checks_num` | `integer` | 101情况 - 核查数 |
| `police_temp_control` | `integer` | 101情况 - 公安临控 |
| `court_temp_control` | `integer` | 101情况 - 法院临控 |
| `three_escapes` | `integer` | 101情况 - 三逃 |
| `drill_times` | `integer` | 演练次数 |
| `clue_arrangement` | `text` | 扫黑除恶 - 线索排摸 |
| `handling_cases` | `text` | 扫黑除恶 - 案件侦办 |
| `mobilization` | `text` | 扫黑除恶 - 宣传动员 |
| `supervision` | `text` | 扫黑除恶 - 检查督导 |
| `inspections_sum` | `integer` | 核查疫区人员情况 - 核查总数 |
| `epidemic_check` | `integer` | 核查疫区人员情况 - 疫区检查数 |
| `dissuade` | `integer` | 核查疫区人员情况 - 劝离 |
| `yellow_code` | `integer` | 核查疫区人员情况 - 黄码 |
| `red_code` | `integer` | 核查疫区人员情况 - 红码 |
| `temperature_check` | `integer` | 体温检测情况 - 体测人数 |
| `abnormal` | `integer` | 体温检测情况 - 异常人数 |
| `station_disinfection` | `integer` | 站点消毒杀菌情况 - 站点消毒杀菌情况 |
| `train_disinfection` | `integer` | 站点消毒杀菌情况 - 列车消毒杀菌情况 |
| `volunteers` | `integer` | 志愿者数 |
| `remark` | `text` | 备注 |
| `statistics_time` | `bigint` | 统计日期 |
| `arrival` | `integer` | 进站客流 |
| `departure` | `integer` | 出站客流 |
| `transfer` | `integer` | 换乘客流 |
| `security_check` | `integer` | 安检包裹数 |
| `contraband` | `integer` | 违禁品数 |

### `tbl_statistics_daily_patrol`
**描述**: 综合统计-巡逻情况

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间,unix时间戳,精确到毫秒 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间,unix时间戳,精确到毫秒 |
| `available` | `boolean` | 是否有效 |
| `form_time` | `bigint` | 填报时间,unix时间戳,精确到毫秒 |
| `police_org_id` | `bigint` | 单位ID |
| `call` | `character varying(32)` | 巡逻车呼号,最大长度32 |
| `vehicle` | `character varying(32)` | 车牌号,最大长度32 |
| `area` | `character varying(32)` |  巡逻区域,最大长度32 |
| `memos` | `character varying(256)` | 备注,最大长度256 |

### `tbl_statistics_daily_patrol_period`
**描述**: 综合统计-巡逻情况-时段

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间,unix时间戳,精确到毫秒 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间,unix时间戳,精确到毫秒 |
| `available` | `boolean` | 是否有效 |
| `daily_patrol_id` | `bigint` | 巡逻情况主表ID |
| `start_time` | `bigint` | 巡逻时间段开始 |
| `end_time` | `bigint` | 巡逻时间段结束 |
| `police_name` | `character varying(32)` | 民警姓名,最大长度32 |
| `police_phone` | `character varying(32)` | 民警电话,最大长度32 |
| `police_channel` | `character varying(32)` | 民警值守频道,最大长度32 |
| `strength_police` | `integer` | 警力-民警数量 |
| `strength_auxiliary_police` | `integer` | 警力-辅警数量 |
| `strength_armed_police` | `integer` | 警力-武警数量 |
| `strength_other` | `integer` | 警力-其他数量 |
| `equipment_gun` | `integer` | 装备-枪支数量 |
| `equipment_gun_msg` | `character varying(128)` | 装备-枪支情况,最大长度128 |
| `equipment_gps_msg` | `character varying(128)` | 装备-GPS/北斗,最大长度128 |
| `equipment_img_msg` | `character varying(128)` | 装备-图像传输设备,最大长度128 |

### `tbl_statistics_daily_report`
**描述**: 综合统计-每日报备

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间,unix时间戳,精确到毫秒 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间,unix时间戳,精确到毫秒 |
| `available` | `boolean` | 是否有效 |
| `form_time` | `bigint` | 填报时间,unix时间戳,精确到毫秒 |
| `police_org_id` | `bigint` | 单位ID |
| `responsible_name` | `character varying(32)` | 负责人姓名,最大长度32 |
| `responsible_position` | `character varying(32)` | 负责人岗位,最大长度32 |
| `responsible_phone` | `character varying(32)` |  负责人电话,最大长度32 |
| `responsible_channel` | `character varying(32)` | 负责人值守频道,最大长度32 |
| `strength_police` | `integer` | 警力-民警数量 |
| `strength_auxiliary_police` | `integer` | 警力-辅警数量 |
| `strength_armed_police` | `integer` | 警力-武警数量 |
| `strength_other` | `integer` | 警力-其他数量 |
| `equipment_gun` | `integer` | 装备-枪支数量 |
| `equipment_gun_msg` | `character varying(128)` | 装备-枪支情况,最大长度128 |
| `equipment_gps_msg` | `character varying(128)` | 装备-GPS/北斗,最大长度128 |
| `equipment_img_msg` | `character varying(128)` | 装备-图像传输设备,最大长度128 |
| `vehicle_motorbike` | `integer` | 车辆-摩托车 |
| `vehicle_electric_car` | `integer` | 车辆-电动车 |
| `patrol_vehicle` | `integer` | 巡防投入-车辆 |
| `patrol_police_communication` | `integer` | 巡防投入-警务通 |
| `patrol_pda` | `integer` | 巡防投入-PDA |
| `patrol_question_vehicle` | `integer` | 巡防投入-盘查车辆 |
| `patrol_arrest_emp` | `integer` | 巡防投入-抓获犯罪人员 |
| `important_part` | `integer` | 重点部位投入_部位数量 |
| `important_police` | `integer` | 重点部位投入_民警数量 |
| `important_auxiliary_police` | `integer` | 重点部位投入_辅警数量 |
| `important_armed_police` | `integer` | 重点部位投入_武警数量 |
| `important_vehicle` | `integer` | 重点部位投入_车辆数量 |
| `important_weapon` | `integer` | 重点部位投入_武器数量 |
| `memos` | `character varying(256)` | 备注,最大长度256 |

### `tbl_statistics_investigation`
**描述**: 综合统计-盘查前科情况

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间,unix时间戳,精确到毫秒 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间,unix时间戳,精确到毫秒 |
| `available` | `boolean` | 是否有效 |
| `time` | `bigint` | 盘查时间,,unix时间戳,精确到毫秒 |
| `police_name` | `character varying(64)` | 盘查民警,最大长度64 |
| `police_org_id` | `bigint` | 盘查单位ID |
| `person_name` | `character varying(32)` | 被盘查人姓名,最大长度32 |
| `person_id_card` | `character varying(32)` | 被盘查人身份证号,最大长度32 |
| `person_tag` | `character varying(256)` | 前科类型,最大长度256,多个类型以英文逗号分隔拼接 |
| `memos` | `character varying(256)` | 备注,最大长度256 |

### `tbl_statistics_investigation_img`
**描述**: 综合统计-盘查前科情况相关图片

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间,unix时间戳,精确到毫秒 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间,unix时间戳,精确到毫秒 |
| `available` | `boolean` | 是否有效 |
| `investigation_id` | `bigint` | 盘查前科情况主表ID |
| `img_url` | `character varying(1024)` | 图片链接,最大长度1024 |

### `tbl_statistics_station`
**描述**: 站点统计表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间 |
| `available` | `boolean` | 是否有效 |
| `police_org_id` | `bigint` | 单位ID |
| `station_id` | `bigint` | 站点ID |
| `arrival` | `integer` | 进站客流 |
| `departure` | `integer` | 出站客流 |
| `transfer` | `integer` | 换乘客流 |
| `security_check` | `integer` | 安检包裹数 |
| `contraband` | `integer` | 违禁品数 |
| `statistics_time` | `bigint` | 统计日期 |

### `tbl_statistics_trace`
**描述**: 综合统计-跟防情况

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间,unix时间戳,精确到毫秒 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间,unix时间戳,精确到毫秒 |
| `available` | `boolean` | 是否有效 |
| `form_time` | `bigint` | 填报时间,unix时间戳,精确到毫秒 |
| `police_org_id` | `bigint` | 单位ID |
| `person_num` | `integer` | 人数 |
| `in_station_id` | `bigint` | 进站ID |
| `in_station_time` | `bigint` | 进站时间,unix时间戳,精确到毫秒 |
| `out_station_id` | `bigint` | 出站ID |
| `out_station_time` | `bigint` | 出站时间,unix时间戳,精确到毫秒 |
| `handover_org_id` | `bigint` | 交接单位ID |
| `handover_station_id` | `bigint` | 交接站点ID |
| `handover_time` | `bigint` | 交接时间,unix时间戳,精确到毫秒 |
| `memos` | `character varying(256)` | 备注,最大长度256 |

### `tbl_statistics_trace_img`
**描述**: 综合统计-跟防情况相关图片

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键id |
| `create_user_id` | `character varying(64)` | 创建人id |
| `create_time` | `bigint` | 创建时间,unix时间戳,精确到毫秒 |
| `update_user_id` | `character varying(64)` | 修改人id |
| `update_time` | `bigint` | 修改时间,unix时间戳,精确到毫秒 |
| `available` | `boolean` | 是否有效 |
| `trace_id` | `bigint` | 跟防情况主表ID |
| `img_url` | `character varying(1024)` | 图片链接,最大长度1024 |

### `tbl_subway_camera`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `gb_code` | `character varying(64)` | 国标码 |
| `subway_id` | `bigint` | 线路ID |
| `station_id` | `bigint` | 站点ID |
| `subway_code` | `character varying(32)` | 线路编码 |
| `station_code` | `character varying(32)` | 站点编码 |
| `subway_name` | `character varying(20)` | 线路名称 |
| `station_name` | `character varying(64)` | 站点名称 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `name` | `character varying(32)` | 设备名称 |

### `tbl_supervise_handle`
**描述**: 督办信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_time` | `bigint` | 创建时间 |
| `update_time` | `bigint` | 更新时间 |
| `create_user_id` | `character varying(50)` | 创建者 |
| `update_user_id` | `character varying(50)` | 更新者 |
| `available` | `boolean` | 是否有效 |
| `title` | `character varying(100)` | 督办标题 |
| `sign_org_id` | `bigint` | 签发单位主键 |
| `sign_org_name` | `character varying(100)` | 签发单位名称 |
| `content` | `text` | 图片信息 |
| `img_url` | `text` |   |
| `extend_file` | `text` | 附件 |

### `tbl_supervise_handle_delivery`
**描述**: 督办信息下发

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_time` | `bigint` | 创建时间 |
| `update_time` | `bigint` | 更新时间 |
| `create_user_id` | `character varying(50)` | 创建者 |
| `update_user_id` | `character varying(50)` | 更新者 |
| `available` | `boolean` | 是否有效 |
| `supervision_id` | `bigint` | 督办表主键 |
| `receiver_id` | `bigint` | 督办接收人主键 |
| `receiver_name` | `character varying(100)` | 督办接收人姓名 |
| `receiver_org_id` | `bigint` | 督办接收人单位主键 |
| `receiver_org_name` | `character varying(100)` | 督办接收人单位名称 |
| `handle_content` | `text` | 反馈内容 |
| `handle_extend_file` | `text` | 反馈附件 |
| `handle_status` | `integer` | 处理状态 1: 未读  2: 已查收  3: 已反馈 |

### `tbl_temporary_booth_emp`
**描述**: 临时展位工作人员信息导入表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建人 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 有效标识,TRUE:有效,FALSE:无效 |
| `name` | `character varying(32)` | 工作人员姓名 |
| `phone` | `character varying(32)` | 工作人员手机号码（联系方式） |
| `id_card_no` | `character varying(128)` | 工作人员身份证号码 |
| `sort` | `integer` | execle 序号（导入序号） |
| `import_id` | `bigint` | 导入ID |
| `error_flag` | `character varying(64)` | 是否异常-完全根据导入字段内容填充 |
| `remark` | `character varying(256)` | 备注信息 |

### `tbl_test_device_id_2021_0413`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `device_id` | `character varying(64)` |   |

### `tbl_test_five`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `station_name` | `text` |   |
| `is_transfer` | `integer` |   |
| `station_code` | `text` |   |
| `police_org_id` | `numeric` |   |
| `police_org_name` | `text` |   |

### `tbl_third_alarm_101`
**描述**: 市局101平台原始预警

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `alarm_data_id` | `bigint` | 预警id |
| `face_image` | `character varying(256)` | 抓拍照url |
| `time_stamp_begin` | `character varying(64)` | 抓拍时间 |
| `time_stamp_end` | `character varying(64)` | 离开摄像头时间 |
| `picture_image` | `character varying(256)` | 场景图url |
| `similar_face_image` | `character varying(256)` | 底库图url |
| `similar_score` | `numeric` | 匹配度 |
| `person_name` | `character varying(64)` | 姓名 |
| `id_card` | `character varying(20)` | 身份证号 |
| `code` | `character varying(32)` | 人员编号 |
| `collection_id` | `integer` | 底库编号 |
| `collection_name` | `character varying(256)` | 底库名称 |
| `address` | `character varying(256)` | 抓拍地址 |
| `camera_gbid` | `character varying(64)` | 设备国标id |
| `lab_id` | `integer` | 底库id |
| `sqrdwmc` | `character varying(256)` | sqrdwmc |
| `czcs` | `character varying(256)` | 处置措施 |
| `bksy` | `character varying(512)` | 布控事由 |
| `color` | `character varying(32)` | 颜色 |

### `tbl_third_alarm_101_lab`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `lab_id` | `integer` | 库id |
| `collection_id` | `integer` |   |
| `collection_name` | `character varying(64)` | 库名称 |
| `color` | `character varying(32)` | 颜色 |
| `task_id` | `bigint` | 对应的布控任务id |

### `tbl_third_alarm_tongfang`
**描述**: 同方威视安检机预警处置

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `device_id` | `character varying(256)` | 设备id |
| `alarm_id` | `character varying(256)` | 预警id |
| `alarm_time` | `bigint` | 预警时间，毫秒时间戳 |
| `alarm_image_base64` | `text` | 预警图片base64格式 |
| `contraband_type` | `character varying(128)` | 违禁品类型 |
| `station_name` | `character varying(128)` | 站点名称 |
| `route_name` | `character varying(128)` | 线路名称 |
| `gate_name` | `character varying(128)` | 出入口名称 |
| `alarm_status` | `character varying(32)` | 预警状态 |
| `alarm_result` | `character varying(256)` | 处置结果(放行，没收等) |
| `handle_time` | `bigint` | 处置时间 |
| `receive_time` | `bigint` | 数据接收时间 |

### `tbl_third_device_tongfang`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `device_code` | `character varying(128)` | 设备编号 |
| `station_name` | `character varying(64)` | 站点名称 |
| `gate_name` | `character varying(32)` | 出入口名称 |
| `station_id` | `bigint` | 站点id |
| `station_code` | `character varying(32)` | 站点code |
| `entrance_id` | `bigint` | 出入口id |
| `entrance_code` | `character varying(32)` | 出入口code |
| `device_id` | `bigint` | tbl_base_device.id |
| `subway_id` | `bigint` | tbl_base_subway.id |
| `subway_name` | `character varying(32)` | 线路名称 |

### `tbl_third_package_num_tongfang`
**描述**: 同方威视安检机过包数量信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `device_id` | `character varying(128)` | 设备id |
| `package_count` | `integer` | 过包数量 |
| `time_start` | `bigint` | 统计开始时间，毫秒时间戳 |
| `time_end` | `bigint` | 统计结束时间，毫秒时间戳 |
| `receive_time` | `bigint` | 数据接收时间 |

### `tbl_third_station_match`
**描述**: 第三方站点匹配表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `third_station_name` | `character varying(32)` | 第三方站点名称 |
| `third_station_code` | `character varying(32)` | 第三方站点编码 |
| `station_id` | `bigint` | tbl_base_station.id |
| `station_name` | `character varying(32)` | tbl_base_station.name |
| `station_code` | `character varying(32)` | tbl_base_station.station_code |
| `source` | `character varying(32)` | 第三方来源 |
| `lat` | `numeric` | 纬度 |
| `lng` | `numeric` | 经度 |

### `tbl_ticket_judge`
**描述**: 异常票卡数据

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(50)` |   |
| `update_user_id` | `character varying(50)` |   |
| `available` | `boolean` |   |
| `ticket_number` | `character varying(128)` | 票卡号 |
| `situation_desc` | `character varying(1024)` | 情况说明 |
| `img_file` | `text` | 图片json |
| `extend_file` | `text` | 附件json |
| `police_emp_id` | `bigint` | 发布警官id |
| `police_org_id` | `bigint` | 发布警官所属组织id |

### `tbl_training_attachment`
**描述**: 培训演练附件表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `training_id` | `bigint` | 培训记录ID |
| `file_name` | `character varying(128)` | 文件名 |
| `file_url` | `character varying(256)` | 文件地址 |

### `tbl_training_emp`
**描述**: 培训演练参与人信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `training_id` | `bigint` | 培训演练主键ID |
| `emp_id` | `bigint` | 参与人员主键ID |
| `join_time` | `bigint` | 参与时间 |

### `tbl_training_img`
**描述**: 培训演练参与人信息

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `training_id` | `bigint` | 培训演练主键ID |
| `img_url` | `character varying(1024)` | 图片链接 |

### `tbl_training_record`
**描述**: 培训演练信息表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键ID |
| `create_user_id` | `character varying(32)` | 创建者 |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新者 |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `training_type` | `integer` | 项目类型，1-培训，2-演练 |
| `training_kind` | `integer` | 培训演练类别 |
| `training_name` | `character varying(256)` | 名称 |
| `start_time` | `bigint` | 开始时间 |
| `end_time` | `bigint` | 结束时间 |
| `location` | `character varying(256)` | 地点名称 |
| `hours` | `integer` | 课时 |
| `sponsor_org_id` | `bigint` | 主办单位ID |
| `sponsor_emp_id` | `bigint` | 主办人ID |
| `join_emp_num` | `integer` | 参与人数 |
| `issue` | `character varying(2048)` | 针对问题 |
| `measures` | `character varying(2048)` | 对策措施 |
| `memos` | `character varying(2048)` | 备注 |
| `join_emp_type` | `character varying(64)` | 参与人员类型，1:安检人员, 2:组织内部人员 |
| `training_keyword` | `character varying(256)` | 培训关键字 |
| `sponsor_org_name` | `character varying(64)` | 主办单位名称 |
| `training_item` | `character varying(64)` | 培训项目, 字典：TRAINING_ITEM |
| `emp_file_url` | `character varying(512)` | 人员名单文件url |
| `emp_file_name` | `character varying(256)` | 人员文件名 |

### `tbl_vacation_quota`
**描述**: 假期余额表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `vacation_type_id` | `bigint` | 假期类型表id |
| `quota` | `integer` | 假期余额 |
| `user_id` | `bigint` | 人员user_id |

### `tbl_vacation_record`
**描述**: 假期使用记录表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `change_day` | `integer` | 假期变化天数(负数为减少，正数为增加) |
| `operator` | `bigint` | 操作人user_id |
| `reason` | `character varying(64)` | 操作理由 |
| `operator_type` | `integer` | 操作人类型(1-自己，2-其他人，3-系统) |
| `vacation_quota_id` | `bigint` | 假期余额表id |

### `tbl_vacation_rule`
**描述**: 额度配置规则表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `vocation_type_id` | `bigint` | 假期类型表id |
| `quota` | `integer` | 额度 |
| `work_age` | `integer` | 工龄 |

### `tbl_vacation_type`
**描述**: 假期类型表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `create_user_id` | `character varying(32)` | 创建人id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 更新人id |
| `update_time` | `bigint` | 更新时间 |
| `available` | `boolean` | 是否有效 |
| `vacation_name` | `character varying(16)` | 假期名称 |
| `is_limit` | `integer` | 是否限额(0-否，1-是) |
| `provide_way` | `integer` | 发放方式(0-按年发放，1-手动发放) |
| `provide_time` | `character varying(16)` | 发放时间("999"代表每年入职日发放) |
| `config_rule` | `integer` | 额度配置规则(0-固定额度，1-按工龄配额) |
| `quota` | `integer` | 额度配置规则为固定额度 |
| `valid_time` | `integer` | 有效期(0-长期有效，1-年底失效) |
| `time_unit` | `character varying(16)` | 时长单位(固定为"天") |
| `calculate_way` | `character varying(16)` | 计算方式(固定为"工作日") |

### `tbl_video_real_playing`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(200)` |   |
| `update_user_id` | `character varying(200)` |   |
| `play_id` | `character varying(200)` | 播放ID |
| `gb_code` | `character varying(255)` | 国标码 |
| `available` | `boolean` |   |
| `channel_id` | `character varying(200)` | 播放视频的ID |
| `vcn_id` | `character varying(200)` | VCNID |

### `tbl_video_supervision`
**描述**: 视频督察管理模块 - 视频督察表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `receive_user_id` | `bigint` | 接收人id |
| `misconduct` | `character varying(512)` | 不良行为 |
| `supervise_notify_content` | `text` | 督察提醒内容 |
| `status` | `smallint` | 状态，取值：0-已结束，1-进行中 |
| `available` | `boolean` | 是否有限 |
| `create_user_id` | `character varying(32)` | 创建者id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 修改人id |
| `update_time` | `bigint` | 修改时间 |

### `tbl_video_supervision_attachment`
**描述**: 视频督察管理模块 - 视频督察附件表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` | 主键 |
| `video_supervision_id` | `bigint` | 视频督察id |
| `file_name` | `character varying(255)` | 文件名 |
| `file_url` | `character varying(1024)` | 文件路径 |
| `available` | `boolean` | 是否有限 |
| `create_user_id` | `character varying(32)` | 创建者id |
| `create_time` | `bigint` | 创建时间 |
| `update_user_id` | `character varying(32)` | 修改人id |
| `update_time` | `bigint` | 修改时间 |

### `tbl_video_vcn_device`
**描述**: 视频设备对应表

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `id` | `bigint` |   |
| `create_time` | `bigint` |   |
| `update_time` | `bigint` |   |
| `create_user_id` | `character varying(200)` |   |
| `update_user_id` | `character varying(200)` |   |
| `available` | `boolean` |   |
| `channel_id` | `character varying(200)` | 调取视频的ID |
| `vcn_id` | `character varying(255)` | 华为VCNID |
| `device_id` | `bigint` | 设备表ID |
| `gb_code` | `character varying(255)` | 设备国标码 |

### `test111`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `idcard` | `character varying(50)` |   |
| `key` | `character varying(50)` |   |
| `value` | `character varying(50)` |   |

### `test_ticket_export`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `passive_id` | `character varying(64)` |   |
| `name` | `character varying(64)` |   |
| `data_time` | `character varying(64)` |   |
| `station_id` | `bigint` |   |

### `tmp_device`
**描述**: 暂无描述

| 字段名 | 数据类型 | 注释 |
|--------|----------|------|
| `station_name` | `character varying(100)` |   |
| `gate_name` | `character varying(100)` |   |
| `sn` | `character varying(100)` |   |
| `ip` | `character varying(100)` |   |
| `code` | `character varying(100)` |   |

