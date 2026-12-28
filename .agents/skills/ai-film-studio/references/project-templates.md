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
