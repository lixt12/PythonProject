# 数据库字段文档

*生成时间*: 2025-03-28 13:43

## std_evt_stsjgl_t_xz_ztry - 在逃人员

| 字段名 | 数据类型 | 约束 | 注释 |
|--------|----------|------|------|
| ztrybh | character varying(100) |  | - ztrybh：唯一标识 |
| ztrylxdm | character varying(100) |  | - ztrylxdm：人员类型：1-在逃，2-协查 |
| asjbh | character varying(100) |  | ajlbdm - 案件类别代码 |
| lasj | character varying(100) |  | ladwfldm [varchar(100)] 立案单位分类 |
| ladw_gajgjgdm | character varying(100) |  | ky [varchar(100)] 所属库域 |
| ladw_gajgmc | character varying(200) |  | ladw_gajgjgdm [varchar(100)] 立案机构代码 |
| ajlbdm | character varying(180) |  | ``` |
| jyaq | character varying(5000) |  | jwzbxzdw_dwmc [varchar(200)] 管辖单位名称 |
| tjlbh | character varying(900) |  | tjjbdm         统计级别代码 |
| tjjbdm | character varying(100) |  | tbbjms         特别标记描述 |
| bdb_pdbz | character varying(100) |  | asjswry_rs - 涉案人数 |
| ztjj | character varying(100) |  | - ztjj：专项基金标识 |
| tpsj | character varying(100) |  | tpfx_jyqk      图片分析结果 |
| jnwqxdm | character varying(100) |  | jgssxbh [varchar(100)] 所属上下级编号 |
| rycjqryj | character varying(1000) |  | nlxx [varchar(100)] 年龄下限 |
| tpfx_jyqk | character varying(100) |  | tmtzms         条码特征描述 |
| zjcjsj | character varying(100) |  | - zjcjsj：创建时间 |
| bik_kssj | character varying(100) |  | bik_jssj - 闭库结束时间 |
| bik_jssj | character varying(100) |  | bdb_pdbz - 督办判定结果 |
| hstbhm | character varying(100) |  | hstbdqrq [varchar(100)] 退办到期日 |
| hstbdqrq | character varying(100) |  | hjdz_xzqhbh [varchar(100)] 户籍区划代码 |
| fzxyrdaztdm | character varying(100) |  | etl_job [varchar(100)] ETL任务名 |
| ssjzrmby | character varying(100) |  | sqxgywztdm     申请修改原状态码 |
| whjz | character varying(100) |  | tpsj           图片时间 |
| xm | character varying(100) |  | xbdm           性别代码 |
| cym | character varying(100) |  | cxyrdw_pdbz - 单位判定结果 |
| bmch | character varying(100) |  | bik_kssj - 闭库开始时间 |
| cyzjdm | character varying(100) |  | cym - 曾用名 |
| zjhm | character varying(100) |  | - zjhm：证件号码 |
| csrq | character varying(100) |  | bz - 备注 |
| xbdm | character varying(100) |  | whjz           文化程度 |
| gjdm | character varying(100) |  | fzxyrdaztdm [varchar(100)] 嫌疑人档案状态 |
| jgssxbh | character varying(100) |  | hstbhm [varchar(100)] 退办回执号 |
| mzdm | character varying(100) |  | lasj [varchar(100)] 立案时间 |
| hjdz_xzqhbh | character varying(100) |  | hjdz_dzmc [varchar(300)] 户籍地址名称 |
| hjdz_dzmc | character varying(300) |  | hjdszd_gajgjgbh [varchar(100)] 户籍地机构编号 |
| xzz_xzqhbh | character varying(100) |  | 11. xzz_dzmc [现住址名称] |
| xzz_dzmc | character varying(300) |  | 10. xzdwfldm_dmbcms [单位代码名称] |
| sgxx | character varying(100) |  | sgsx           事故属性 |
| sgsx | character varying(100) |  | sfcxtjl_pdbz   是否需提交记录 |
| tmtzms | character varying(400) |  | tjlbh          统计类别号 |
| tbbjms | character varying(400) |  | szzwbh         所在职位编号 |
| zylbdm | character varying(100) |  | - zylbdm：专业类别代码 |
| szzwbh | character varying(100) |  | swsj           死亡时间 |
| bz | character varying(1000) |  | bmch - 部门称呼 |
| swsj | character varying(100) |  | stxgsj         修改时间 |
| ztjjdx_jyqk | character varying(1000) |  | - ztjjdx_jyqk：经营情况详情 |
| zhfzxyr_pdbz | character varying(100) |  | - zhfzxyr_pdbz：是否评定通过：0-否，1-是 |
| zhrq | character varying(100) |  | - zhrq：支付日期 |
| zhdd_xzqhbh | character varying(100) |  | 24. zhdd_dzmc [驻点地址名称] |
| zhdd_dzmc | character varying(300) |  | 23. zbr_xm [主办人姓名] |
| zhdw_gajgjgbh | character varying(100) |  | 26. zhdd_xzqhdm_dmbcms [驻点区划名称] |
| zhdw_gajgmc | character varying(120) |  | 27. zhdw_gajgjgbh [驻点单位编号] |
| jwzbxzdw_dwmc | character varying(200) |  | jnwqxdm [varchar(100)] 技能权限代码 |
| zhfsdm | character varying(100) |  | - zhfsdm：支付方式类型 |
| cxdw_gajgjgbh | character varying(100) |  | csrq - 出生日期 |
| cxdw_gajgmc | character varying(120) |  | cxdw_gajgjgbh - 机构编号 |
| cxsj | character varying(100) |  | cxrxm - 查询人姓名 |
| djspsftg_pdbz | character varying(100) |  | djspr_xm [varchar(100)] 审批人姓名 |
| djspyj_jyqk | character varying(2000) |  | djspsftg_pdbz [varchar(100)] 是否通过：0-否，1-是 |
| djspdw_gajgjgbh | character varying(100) |  | 以下是符合要求的字段注释： |
| djspdw_gajgmc | character varying(120) |  | djspdw_gajgjgbh [varchar(100)] *单位机构编号 |
| djspr_xm | character varying(100) |  | djspr_lxdh [varchar(100)] 审批人联系电话 |
| djspr_gmsfhm | character varying(100) |  | djspdw_gajgmc [varchar(120)] *单位机构名称 |
| djspr_lxdh | character varying(100) |  | djspr_gmsfhm [varchar(100)] 审批人身份证号 |
| djsp_spsj | character varying(100) |  | djsj - 登记时间 |
| cxspsftg_pdbz | character varying(100) |  | cxspr_xm - 审批人姓名 |
| cxspyj_jyqk | character varying(2000) |  | cxspsftg_pdbz - 是否通过:0-否,1-是 |
| cxspdw_gajgjgbh | character varying(100) |  | cxsp_spsj - 审批时间 |
| cxspdw_gajgmc | character varying(120) |  | cxspdw_gajgjgbh - 审批机构编号 |
| cxspr_xm | character varying(100) |  | cxspr_lxdh - 审批人电话 |
| cxspr_gmsfhm | character varying(100) |  | cxspr - 审批人工号 |
| cxspr_lxdh | character varying(100) |  | cxspr_gmsfhm - 审批人身份证号 |
| cxsp_spsj | character varying(100) |  | cxsj - 查询时间 |
| xxsc_pdbz | character varying(100) |  | 6. xxrsksj_rqsj [上报日期] |
| xxdjdw_gajgjgbh | character varying(100) |  | xxczry_xm      创建人姓名 |
| xxdjdw_gajgmc | character varying(300) |  | xxdjdw_gajgjgbh 登记机构编号 |
| xxdjry_xm | character varying(100) |  | 2. xxdjry_lxdh [联系电话] |
| xxdjry_gmsfhm | character varying(100) |  | 根据字段命名特征和业务场景推断，生成符合规范的注释说明： |
| xxdjry_lxdh | character varying(100) |  | 1. xxdjry_gmsfhm [身份证号] |
| djsj | character varying(100) |  | del_flag - 是否删除:0-否,1-是 |
| xxczdw_gajgjgbh | character varying(100) |  | xm             *姓名 |
| xxczdw_gajgmc | character varying(300) |  | xxczdw_gajgjgbh 创建机构编号 |
| xxczry_xm | character varying(100) |  | xxczry_gmsfhm  创建人身份证号 |
| xxczry_gmsfhm | character varying(100) |  | xxczdw_gajgmc  创建机构名称 |
| gxsj | character varying(100) |  | gjdm [varchar(100)] 国籍代码 |
| xxlyms | character varying(200) |  | 3. xxdjry_xm [姓名] |
| xxrsksj_rqsj | character varying(100) |  | 5. xxrbksj_rqsj [入库日期] |
| xxrbksj_rqsj | character varying(100) |  | 4. xxlyms [信息来源] |
| ywztdm | character varying(100) |  | 15. ywzt_x [业务状态] |
| ryztdm | character varying(100) |  | ryzt_x         人员形态 |
| yjmm | character varying(100) |  | 13. yjbz [邮件标志] |
| yjbz | character varying(100) |  | 12. xzz_xzqhbh [现行政区编号] |
| nlsx | character varying(100) |  | mzdm [varchar(100)] 民族代码 |
| nlxx | character varying(100) |  | nlsx [varchar(100)] 年龄上限 |
| spwtgyy | character varying(400) |  | sgxx           事故详情 |
| zbdw_gajgjgbh | character varying(100) |  | 16. ywztdm [业务状态码] |
| zbdw_gajgmc | character varying(120) |  | 17. zbdw_gajgjgbh [主办单位编号] |
| zbr_xm | character varying(100) |  | 22. zbr_lxdh [主办人电话] |
| zbr_gmsfhm | character varying(100) |  | 20. zbdwfldm [主办单位代码] |
| zbr_lxdh | character varying(400) |  | 21. zbr_gmsfhm [主办人身份证号] |
| ztry_dnabh | character varying(100) |  | - ztry_dnabh：DNA编号 |
| ztry_glxxzjbh | character varying(100) |  | - ztry_glxxzjbh：关联证件编号 |
| sfcxtjl_pdbz | character varying(100) |  | scsy           所处世系 |
| ladwfldm | character varying(100) |  | ladw_gajgmc [varchar(200)] 立案机构名称 |
| zhdwfldm | character varying(100) |  | 28. zhdw_gajgmc [驻点单位名称] |
| asjswry_rs | character varying(100) |  | asjbh - 案件编号 |
| xzdwfldm | character varying(100) |  | 8. xxzjbh [信息主编号] |
| cxrxm | character varying(100) |  | cxdw_gajgmc - 机构名称 |
| zhdd_xzqhdm_dmbcms | character varying(200) |  | 25. zhdd_xzqhbh [驻点行政区号] |
| zhdwfldm_dmbcms | character varying(200) |  | 29. zhdwfldm [驻点单位代码] |
| xzdwfldm_dmbcms | character varying(200) |  | 9. xzdwfldm [行政单位代码] |
| xxzjbh | character varying(100) |  | 7. xxsc_pdbz [是否删除：0-否1-是] |
| ryzt_x | character varying(100) |  | 根据要求生成标准化注释（字段顺序保持不变）： |
| ywzt_x | character varying(100) |  | 14. yjmm [邮件密码] |
| sqxgbh | character varying(100) |  | spwtgyy        审批问题原因 |
| sqxgywztdm | character varying(100) |  | sqxgbh         申请修改编号 |
| zbdwfldm | character varying(100) |  | 19. zbdw_lxdh [主办单位电话] |
| ztsprxm | character varying(100) |  | - ztsprxm：审批人姓名 |
| ky | character varying(100) |  | jyaq [varchar(5000)] 简要案情 |
| zbdw_lxdh | character varying(100) |  | 18. zbdw_gajgmc [主办单位名称] |
| scsy | character varying(100) |  | ryztdm         *人员状态代码 |
| cxspr | character varying(100) |  | cxspdw_gajgmc - 审批机构名称 |
| cxxgsj | character varying(100) |  | cxspyj_jyqk - 审批意见详情 |
| cxyrdw_pdbz | character varying(100) |  | cxxgsj - 信息修改时间 |
| ztxgsj | character varying(100) |  | - ztxgsj：更新时间 |
| dbjb | character varying(100) |  | cyzjdm - 证件类型代码 |
| hjdszd_gajgjgbh | character varying(100) |  | gxsj [varchar(100)] 更新时间 |
| strksj | character varying(100) |  | start_dt       开始时间 |
| stxgsj | character varying(100) |  | strksj         入库时间 |
| start_dt | character varying(100) |  | ssjzrmby       实际居住人密保钥 |
| end_dt | character varying(100) |  | djspyj_jyqk [varchar(2000)] 审批意见摘要 |
| del_flag | character varying(100) |  | dbjb - 代办级别 |
| etl_job | character varying(100) |  | end_dt [varchar(100)] 截止时间 |

## ods_rt_yjyd_ipc_device_distinct - 一机一档设备信息(去重)

| 字段名 | 数据类型 | 约束 | 注释 |
|--------|----------|------|------|
| approvalstatus | character varying(10485760) |  | 以下是按您的要求生成的数据库字段注释说明： |
| businesscode | character varying(10485760) |  | ```plaintext |
| civilcode | character varying(10485760) |  | approvalstatus      #状态：0-无效，1-有效 |
| departmentcode | character varying(10485760) |  | civilcode           #行政区划代码 |
| gbid | character varying(10485760) |  | current_ts          #操作时间 |
| ipv4 | character varying(10485760) |  | ipc_street [character varying(10485760)] []  -- 设备所在街道 |
| ipv6 | character varying(10485760) |  | ipv4 [character varying(10485760)] []  -- IPv4地址 |
| latitude | character varying(10485760) |  | ipv6 [character varying(10485760)] []  -- IPv6地址 |
| lifestatus | character varying(10485760) |  | latitude [character varying(10485760)] []  -- 纬度坐标 |
| longitude | character varying(10485760) |  | lifestatus [character varying(10485760)] []  -- 在线状态：0-否，1-是 |
| mac | character varying(10485760) |  | longitude [character varying(10485760)] []  -- 经度坐标 |
| manufactorcode | character varying(10485760) |  | mac [character varying(10485760)] []  -- MAC地址 |
| model | character varying(10485760) |  | manufactorcode [character varying(10485760)] []  -- 厂商编码 |
| name | character varying(10485760) |  | model [character varying(10485760)] []  -- 设备型号 |
| networkflg | character varying(10485760) |  | name [character varying(10485760)] []  -- 设备名称 |
| status | character varying(10485760) |  | networkflg [character varying(10485760)] []  -- 网络连通标记：0-否，1-是 |
| typecode | character varying(10485760) |  | status [character varying(10485760)] []  -- 状态：0-无效，1-有效 |
| updatetime | bigint |  | typecode [character varying(10485760)] []  -- 设备类型编码 |
| ipc_adminunit | character varying(10485760) |  | departmentcode      #部门编码 |
| ipc_adminunitcontact | character varying(10485760) |  | gbid                #国标唯一标识 |
| ipc_alarmsend | character varying(10485760) |  | ipc_adminunit       #管理单位名称 |
| ipc_applicationtype | character varying(10485760) |  | ipc_adminunitcontact#联系方式 |
| ipc_assemblyline | character varying(10485760) |  | ipc_alarmsend       #是否发送警报：0-否，1-是 |
| ipc_belongtotype | character varying(10485760) |  | ipc_applicationtype #应用类型 |
| ipc_cameraability | character varying(10485760) |  | ipc_assemblyline    #所属生产线 |
| ipc_channelnumber | character varying(10485760) |  | ipc_belongtotype    #所属类型 |
| ipc_childgbid | character varying(10485760) |  | ipc_cameraability   #摄像头能力 |
| ipc_deptbusiness | character varying(10485760) |  | ipc_channelnumber   #通道编号 |
| ipc_devicefunctiontype | character varying(10485760) |  | ipc_childgbid       #子设备ID |
| ipc_deviceport | character varying(10485760) |  | ipc_deptbusiness    #部门业务类型 |
| ipc_deviceptztype | character varying(10485760) |  | ipc_devicefunctiontype#设备功能类型 |
| ipc_devicesupplylighttype | character varying(10485760) |  | ipc_deviceport      #设备端口号 |
| ipc_dirtype | character varying(10485760) |  | ipc_deviceptztype   #云台类型 |
| ipc_doorplateaddr | character varying(10485760) |  | ipc_devicesupplylighttype#补光类型 |
| ipc_doorplatenum | character varying(10485760) |  | ipc_dirtype         #方向类型 |
| ipc_doorplatesuffix | character varying(10485760) |  | ipc_doorplateaddr   #门牌地址 |
| ipc_encodingformat | character varying(10485760) |  | ipc_doorplatenum    #门牌号码 |
| ipc_erectionheight | character varying(10485760) |  | ipc_doorplatesuffix #门牌后缀 |
| ipc_installtime | character varying(10485760) |  | ipc_encodingformat  #编码格式 |
| ipc_keeptime | character varying(10485760) |  | ipc_erectionheight  #安装高度 |
| ipc_monitortype | character varying(10485760) |  | ipc_installtime     #安装时间 |
| ipc_networkattr | character varying(10485760) |  | ipc_keeptime        #存储时长 |
| ipc_organcode | character varying(10485760) |  | ```sql |
| ipc_pointalias | character varying(10485760) |  | ipc_organcode [character varying(10485760)] []  -- 机构代码 |
| ipc_positiontypes | character varying(10485760) |  | ipc_pointalias [character varying(10485760)] []  -- 监控点别名 |
| ipc_projectname | character varying(10485760) |  | ipc_positiontypes [character varying(10485760)] []  -- 位置类型集合 |
| ipc_relateddevice | character varying(10485760) |  | ipc_projectname [character varying(10485760)] []  -- 所属项目名称 |
| ipc_repaireunit | character varying(10485760) |  | ipc_relateddevice [character varying(10485760)] []  -- 关联设备编号 |
| ipc_resolution | character varying(10485760) |  | ipc_repaireunit [character varying(10485760)] []  -- 维保单位名称 |
| ipc_storagedeviceip | character varying(10485760) |  | ipc_resolution [character varying(10485760)] []  -- 视频分辨率 |
| ipc_street | character varying(10485760) |  | ipc_storagedeviceip [character varying(10485760)] []  -- 存储设备IP |
| current_ts | character varying(10485760) |  | businesscode        #业务编码 |

## tbl_base_device_keda - 设备信息表keda

| 字段名 | 数据类型 | 约束 | 注释 |
|--------|----------|------|------|
| id | bigint | NOT NULL | 坐标系类型 |
| name | character varying(256) |  | model [character varying(10485760)] []  -- 设备型号 |
| gb_code | character varying(256) |  | 连接协议类型 |
| code | character varying(256) |  | build_type [integer] [] |
| status | integer |  | networkflg [character varying(10485760)] []  -- 网络连通标记：0-否，1-是 |
| sn | character varying(32) |  | *唯一标识 |
| type | integer |  | transport_protocol [integer] [] |
| mac | character varying(32) |  | longitude [character varying(10485760)] []  -- 经度坐标 |
| network_type | integer |  | district_code [character varying(32)] [] |
| address | character varying(256) |  | address [character varying(256)] [] |
| hardware_version | character varying(128) |  | coordinate_system [character varying(32)] [] |
| manufacturer | bigint |  | direction [integer] [] |
| create_user_id | character varying(32) |  | code [character varying(256)] [] |
| create_time | bigint |  | 摄像机类型：1-A，2-B |
| update_user_id | character varying(32) |  | type [integer] [] |
| update_time | bigint |  | '*传输协议类型：1-TCP,2-UDP' |
| available | boolean |  | *详细地理位置 |
| lat | numeric(10,7) |  | create_user_id [character varying(32)] [] |
| lng | numeric(10,7) |  | 创建人ID |
| camera_type | integer |  | 是否可用：0-否，1-是 |
| user_name | character varying(32) |  | '*业务类型：1-A,2-B' |
| port | integer |  | hardware_version [character varying(128)] [] |
| password | character varying(32) |  | gb_code [character varying(256)] [] |
| transport_protocol | integer |  | 根据字段业务含义及规范要求生成的注释如下： |
| connection_protocol | integer |  | 建筑类型：1-A，2-B |
| install_time | bigint |  | create_time [bigint] [] |
| platform_control | integer |  | 国标编码 |
| origin_device_id | character varying(32) |  | 行政区划编码 |
| build_type | integer |  | available [boolean] [] |
| direction | integer |  | *设备编码 |
| district_code | character varying(32) |  | connection_protocol [integer] [] |
| manufacturer_name | character varying(32) |  | 方向：0-北，1-东 |
| project_source | character varying(128) |  | 硬件版本号 |
| remark | character varying(1024) |  | id [bigint] [NOT NULL] |
| ip_address | character varying(256) |  | 创建时间 |
| coordinate_system | character varying(32) |  | camera_type [integer] [] |

## tbl_base_device_backup - 设备信息表backup

| 字段名 | 数据类型 | 约束 | 注释 |
|--------|----------|------|------|
| id | bigint |  | 坐标系类型 |
| name | character varying(256) |  | model [character varying(10485760)] []  -- 设备型号 |
| gb_code | character varying(256) |  | 连接协议类型 |
| code | character varying(256) |  | build_type [integer] [] |
| status | integer |  | networkflg [character varying(10485760)] []  -- 网络连通标记：0-否，1-是 |
| sn | character varying(32) |  | *唯一标识 |
| type | integer |  | transport_protocol [integer] [] |
| mac | character varying(32) |  | longitude [character varying(10485760)] []  -- 经度坐标 |
| network_type | integer |  | district_code [character varying(32)] [] |
| address | character varying(256) |  | address [character varying(256)] [] |
| hardware_version | character varying(128) |  | coordinate_system [character varying(32)] [] |
| manufacturer | bigint |  | direction [integer] [] |
| create_user_id | character varying(32) |  | code [character varying(256)] [] |
| create_time | bigint |  | 摄像机类型：1-A，2-B |
| update_user_id | character varying(32) |  | type [integer] [] |
| update_time | bigint |  | '*传输协议类型：1-TCP,2-UDP' |
| available | boolean |  | *详细地理位置 |
| lat | numeric(10,7) |  | create_user_id [character varying(32)] [] |
| lng | numeric(10,7) |  | 创建人ID |
| camera_type | integer |  | 是否可用：0-否，1-是 |
| user_name | character varying(32) |  | '*业务类型：1-A,2-B' |
| port | integer |  | hardware_version [character varying(128)] [] |
| password | character varying(32) |  | gb_code [character varying(256)] [] |
| transport_protocol | integer |  | 根据字段业务含义及规范要求生成的注释如下： |
| connection_protocol | integer |  | 建筑类型：1-A，2-B |
| install_time | bigint |  | create_time [bigint] [] |
| platform_control | integer |  | 国标编码 |
| origin_device_id | character varying(32) |  | 行政区划编码 |
| build_type | integer |  | available [boolean] [] |
| direction | integer |  | *设备编码 |
| district_code | character varying(32) |  | connection_protocol [integer] [] |
| manufacturer_name | character varying(32) |  | 方向：0-北，1-东 |
| project_source | character varying(128) |  | 硬件版本号 |
| remark | character varying(1024) |  | id [bigint] [NOT NULL] |
| ip_address | character varying(256) |  | 创建时间 |
| coordinate_system | character varying(32) |  | camera_type [integer] [] |

## tbl_base_device_ipc - 设备信息表-一机一档

| 字段名 | 数据类型 | 约束 | 注释 |
|--------|----------|------|------|
| id | bigint |  | 坐标系类型 |
| name | character varying(256) |  | model [character varying(10485760)] []  -- 设备型号 |
| gb_code | character varying(256) |  | 连接协议类型 |
| code | character varying(256) |  | build_type [integer] [] |
| status | integer |  | networkflg [character varying(10485760)] []  -- 网络连通标记：0-否，1-是 |
| sn | character varying(32) |  | *唯一标识 |
| type | integer |  | transport_protocol [integer] [] |
| mac | character varying(32) |  | longitude [character varying(10485760)] []  -- 经度坐标 |
| network_type | integer |  | district_code [character varying(32)] [] |
| address | character varying(256) |  | address [character varying(256)] [] |
| hardware_version | character varying(128) |  | coordinate_system [character varying(32)] [] |
| manufacturer | bigint |  | direction [integer] [] |
| create_user_id | character varying(32) |  | code [character varying(256)] [] |
| create_time | bigint |  | 摄像机类型：1-A，2-B |
| update_user_id | character varying(32) |  | type [integer] [] |
| update_time | bigint |  | '*传输协议类型：1-TCP,2-UDP' |
| available | boolean |  | *详细地理位置 |
| lat | numeric(10,7) |  | create_user_id [character varying(32)] [] |
| lng | numeric(10,7) |  | 创建人ID |
| camera_type | integer |  | 是否可用：0-否，1-是 |
| user_name | character varying(32) |  | '*业务类型：1-A,2-B' |
| port | integer |  | hardware_version [character varying(128)] [] |
| password | character varying(32) |  | gb_code [character varying(256)] [] |
| transport_protocol | integer |  | 根据字段业务含义及规范要求生成的注释如下： |
| connection_protocol | integer |  | 建筑类型：1-A，2-B |
| install_time | bigint |  | create_time [bigint] [] |
| platform_control | integer |  | 国标编码 |
| origin_device_id | character varying(32) |  | 行政区划编码 |
| build_type | integer |  | available [boolean] [] |
| direction | integer |  | *设备编码 |
| district_code | character varying(32) |  | connection_protocol [integer] [] |
| manufacturer_name | character varying(32) |  | 方向：0-北，1-东 |
| project_source | character varying(128) |  | 硬件版本号 |
| remark | character varying(1024) |  | id [bigint] [NOT NULL] |
| ip_address | character varying(256) |  | 创建时间 |
| coordinate_system | character varying(32) |  | camera_type [integer] [] |

