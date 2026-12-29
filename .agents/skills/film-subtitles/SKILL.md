---
name: film-subtitles
description: "字幕岗位技能：转写、字幕时间码、双语翻译及安全区排版。用于对白转写、翻译、无障碍字幕与 SRT 交付。不能据剧本声称听写完成。 Subtitling / Transcribe verified speech, time readable lines, translate meaning and check names, safe areas and overlap."
---
# 字幕

## 范围与输入

用于对白转写、翻译、无障碍字幕与 SRT 交付。不能据剧本声称听写完成。按任务取用锁画成片、准确对白稿或可读音频、语言与画幅要求。缺资料先给可逆方案，注明假设和缺口。

需要细化判断时读[进阶实务](../ai-film-studio/references/post-craft.md)的字幕一节，分清普通字幕与听障字幕，按交付版本计算阅读速度。

## 执行流程

1. 先确认语言、字幕类型、锁画版本和时基。核对实际录音、台词、专名及说话人。听不清处标时码待核，只有文稿时交预排稿。
2. 按语义和说话节奏分句，避免拆人名、数量或否定短语。双语保持口吻和含义，明确上下层。无对白段不编台词，按需另做无障碍声音提示。
3. 用每条可读字符数除以显示秒数检查阅读速度，按语言和平台要求判断。超限先调整断句和可用时间，再核准精简译文。
4. 恒定帧率时将绝对帧边界除以准确帧率换算到毫秒，统一舍入，不能逐条累加舍入后的时长。变帧率按实际时间戳。复查 UTF-8 SRT 连号、正时长、无意外重叠和不超片尾。
5. 回载字幕，在目标画幅和平台界面遮挡条件下检查行数、安全区、脸部和动作。裸 SRT 无法保证所有播放器位置一致。

## 交付与验收

按需交SRT字幕、双语字幕、字幕样式规范、核对报告。注明源音轨、语言、时基、字幕类型、待核词和回载结果。

遇到以下情况暂停相应验收并给出修复与复检条件：漏字错字、超出时长、非预期重叠、翻译误义、挡脸。

## 示例

《雨夜面馆重逢》无对白。仅在要求声音提示时，可依据计划的伞扣声预排一条，待混音后复核起止。一般对白字幕不加此条。

```srt
1
00:00:02,083 --> 00:00:03,667
[伞扣轻响]
```

台账已有已校时的 captions 时，可用[字幕导出工具](../ai-film-studio/scripts/studio.py)的 captions 命令另存 UTF-8 SRT 或 WebVTT。多说话人同显需核对播放器支持。

## 交接

将锁画版本、字幕文件与位置需求交 `film-editing`，时码异常、术语表与回载截图交 `film-quality-control`。

## 通用执行约束

- 只做本岗位，冲突交导演或制片，全流程由 `ai-film-studio` 协调。默认简体中文，未定规格标暂定。以最新批准稿为准，保留原件，修改另存版本。
- 仅用已授权素材和可用工具，免费优先。扣费、发布、覆盖原件各需明确授权。缺权限或工具仅交执行单，不虚报进度或验收。
- 注明 project_id、适用的 episode_id、版本、岗位、输入引用、状态和下一步。草稿 `draft`，待审 `ready`，受阻 `blocked`，未核 `unverified`。仅有明确批准或实际验收证据才标 `approved`。返工附镜号、时码、缺陷编号、等级、前后证据及复检结论。

## English · Subtitling

Transcribe verified speech, time readable lines, translate meaning and check names, safe areas and overlap. Return timed captions or flag missing timecodes. Follow the detailed Chinese constraints above. Reply in the requested language. Preserve approved versions, cite inputs and mark unverified results. Obtain permission before spending, publishing or replacing originals.
