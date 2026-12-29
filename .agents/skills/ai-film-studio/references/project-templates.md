# 工作室标准模板

## 项目立项
project_id / episode_id / title / type(realistic, comic, film) / target_duration / aspect_ratio / resolution / fps / audio_language / subtitle_languages / platform / asset_rights / generation_provider / verified_free_quota / cost_permission / approver / approved_version。

## 资产锁定
asset_id | type | version | canonical_file | approved | identity / geometry / material / voice_id | narrative_day | permitted_changes | source_and_rights。
角色需要正侧面和表情参考，服化需按剧情日锁定；场景需平面基准；关键道具记录归属与状态。

## 单镜头卡
shot_id | scene_id | start_frame | end_frame（不含） | fps | asset_ids | dramatic_goal | shot_size | camera_position | lens_intent | camera_motion | light | initial_state | action_beats | dialogue_with_time | reaction | end_state | diegetic_sound | generation_prompt | negative_constraints | status | media_path | version。
动作节拍用秒或帧标注。一个动作不可能在时长内自然完成时拆镜；不得用提示词要求剪辑代替明确时间线。

## 镜头生成记录
shot_id | attempt | provider | model_verified | references | parameters | free_quota_before | charged_units | media_path | issue_ids | decision (retain, post-fix, regenerate) | evidence。

## 声音事件表
shot_id | in | out | category(dialogue, ambience, foley, music) | event | speaker/voice_id | placement | intensity_intent | source_rights | status。

## 连戏检查
prev_shot | next_shot | actor_position | eyeline | wardrobe | prop_state | lighting | movement | allowed_change | evidence | result。

## 缺陷记录
issue_id | severity(P0/P1/P2) | shot_id | timecode | observed | expected | evidence | owner | repair | status(open/closed) | retest_evidence。

## 交付单
文件名 | 内容 | 版本 | 技术规格 | 实测结果 | 审批记录 | 已知限制。成片之外按需包含分轨、SRT、封面、宣发文案、剪辑决策表和验收报告。

## 镜头变更的最小交接

仅填发生变化的字段。每镜同时保存**源素材区间**和**成片区间**，镜内动作位置按成片绝对帧减去入帧计算。源片有变速或非恒定帧率时另存映射。JSON 使用 [台账字段](manifest.md)，各列表中的 id 分别对应 asset_id、shot_id、issue_id。

| 交接项 | 《雨夜面馆重逢》的假设改动 |
|---|---|
| 目标与版本 | E01-S002 v1 → v2 草案。第二碗面提前 8 帧停稳，切点不变 |
| 保持项 | C02、P02、L01 各 v1。成片 [72,192)，第一碗在画右 |
| 变化 | 若起推仍为 f112，滑动由 40 帧变 32 帧。核对减速与离手，瓷声结束从 f152 联动至 f144 |
| 关联 | 复查该条声音提示的阅读时间、f191/192 的落点、取帧候选。第三镜及全片时长不平移 |
| 证据与决定 | 无实物，仅为方案。待动作、声音与场记复核，旧版保留 |

## 声音与字幕交接

画面版本 / 轨道名与授权 / 角色或声源 / 成片区间 / 镜内动作或可见发音点 / 录音条次与源区间 / 声画偏差及方向 / 字幕类型和时基 / 处理前后证据 / 未检范围。仅有剧本时明写估时，用户自配音时保留对白时间窗。
