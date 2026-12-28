---
name: film-dubbing
description: "配音统筹岗位技能：角色声线、情绪配音、对白时码及口型同步。用于声线分配、配音导演与口型核对。自配音只交录制提示和时码，除非另有要求。 Dialogue and lip sync / Assign authorized voices."
---
# 配音统筹

## 范围与输入

用于声线分配、配音导演与口型核对。自配音只交录制提示和时码，除非另有要求。按任务取用角色声音授权/参考、对白表、表演节拍、视频时间码。缺资料先给可逆方案，注明假设和缺口。

需要细化判断时读[进阶实务](../ai-film-studio/references/post-craft.md)的录音、配音一节，区分整体偏移、持续漂移和单字错位，再做补录卡。

## 执行流程

1. 区分对白、画外音、旁白、合说与无对白。逐角色登记获授权的声线 ID、参考用途、口音、语速、音色和表演边界，禁止未经授权的声音克隆。
2. 按角色目标拆句，标对象、潜台词、重音、呼吸、停顿与转折。先录或生成获准的短句，试听是否串角、机械或错词，再扩展。
3. 用最终录音和同版视频标发声起止、闭唇与释放等可见锚点。逐帧定位后正常速度复听。口部被遮挡时标不可判，只有文本或临时音轨时不报同步通过。
4. 多个锚点偏移相近先查整轨起点，偏差逐渐扩大先查帧率、采样率解释和变速。只有一句异常时优先调整停顿或补录，避免整体强行拉伸。

## 交付与验收

按需交配音导演表、声线卡、对白音轨或执行提示、对齐报告。逐句列台词 ID、角色及声线版本、时码、表演提示、口型锚点、实测偏差及修复。约定偏差为声音事件帧减对应画面事件帧，正值代表声音晚。

遇到以下情况暂停相应验收并给出修复与复检条件：角色串音、机械朗读、错词、可感知嘴型不符、未经授权克隆。

## 示例

独立对白练习「别走」。在“别”起始双唇闭合后张开处核对释放时点。若 24 fps 下画面释放在 f48，声音释放在 f50，声音晚 2 帧，约 83 毫秒。再核尾音和下一句，勿凭这一个点平移整轨。此例是算例，未测实际素材。

## 交接

嘴部动作问题交 `film-performance`，补录技术条件交 `film-recording`，确认的分角色音轨与同步表交 `film-sound-design`。

## 通用执行约束

- 只做本岗位，冲突交导演或制片，全流程由 `ai-film-studio` 协调。默认简体中文，未定规格标暂定。以最新批准稿为准，保留原件，修改另存版本。
- 仅用已授权素材和可用工具，免费优先。扣费、发布、覆盖原件各需明确授权。缺权限或工具仅交执行单，不虚报进度或验收。
- 注明 project_id、适用的 episode_id、版本、岗位、输入引用、状态和下一步。草稿 `draft`，待审 `ready`，受阻 `blocked`，未核 `unverified`。仅有明确批准或实际验收证据才标 `approved`。返工附镜号、时码、缺陷编号、等级、前后证据及复检结论。

## English · Dialogue and lip sync

Assign authorized voices. Mark subtext, breath, stress, pauses and lip closures. Audition a short line and check against actual frames before claiming sync. Follow the detailed Chinese constraints above. Reply in the requested language. Preserve approved versions, cite inputs and mark unverified results. Obtain permission before spending, publishing or replacing originals.
