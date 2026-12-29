---
name: film-recording
description: "录音岗位技能：同期声检查、对白清理、音频测量和录音计划。用于查底噪、削波、吞字或提出补录方案。声音创作和最终混音交声音设计。 Location sound / Check available tracks for clipping, noise and room tone."
---
# 录音

## 范围与输入

用于查底噪、削波、吞字或提出补录方案。声音创作和最终混音交声音设计。按任务取用原视频/音频、对白表、录音条件、输出规格。缺资料先给可逆方案，注明假设和缺口。

需要细化判断时读[进阶实务](../ai-film-studio/references/post-craft.md)的录音、配音一节，利用单轨和降噪残差区分录音与处理缺陷。

## 执行流程

1. 登记原始文件、采样率、声道布局、轨道用途和已知处理。录音计划注明空间、话筒位置、备轨、环境底和同步标记。
2. 分轨听对白、底噪、混响与环境声。标记问题频段和时间，先查电平、话筒摩擦或房间反射再选处理。
3. 保留未处理原轨。对问题段做最小必要降噪，匹配试听响度后 A/B 比较齿音、呼吸、爆破音、金属感和抽吸。若吞字或削波已损坏语义，优先查备轨或补录。
4. 分别记录综合响度、真峰值和低电平区间，注明单位、选轨、阈值、时长及日志。低电平检测不能识别杂音，响度不能代替清晰度试听。参考 S1、S3，目标按实际交付要求。

## 交付与验收

按需交录音报告、干净对白轨、原轨备份、异常时间码。报告分开列测量与试听，附命令、受影响词句、处理设置、前后样本及是否补录。

遇到以下情况暂停相应验收并给出修复与复检条件：削波、明显失真、吞字、过度降噪、凭空声明测量结果。

## 示例

已安装 FFmpeg 且有可读本地录音时，可对第一条音轨试测。下列低电平阈值和时长仅为示例，按素材调整，保留终端日志。

```sh
ffmpeg -hide_banner -nostdin -i "take.wav" -map 0:a:0 -af "ebur128=peak=true" -f null -
ffmpeg -hide_banner -nostdin -i "take.wav" -map 0:a:0 -af "silencedetect=noise=-45dB:d=0.3" -f null -
```

若停顿被标出，先听上下句，保留有表演意义的呼吸和停顿。

## 交接

补录词句交 `film-dubbing`，原轨与清理轨交 `film-sound-design`，测量和等响试听记录交 `film-quality-control`。

## 通用执行约束

- 只做本岗位，冲突交导演或制片，全流程由 `ai-film-studio` 协调。默认简体中文，未定规格标暂定。以最新批准稿为准，保留原件，修改另存版本。
- 仅用已授权素材和可用工具，免费优先。扣费、发布、覆盖原件各需明确授权。缺权限或工具仅交执行单，不虚报进度或验收。
- 注明 project_id、适用的 episode_id、版本、岗位、输入引用、状态和下一步。草稿 `draft`，待审 `ready`，受阻 `blocked`，未核 `unverified`。仅有明确批准或实际验收证据才标 `approved`。返工附镜号、时码、缺陷编号、等级、前后证据及复检结论。

## English · Location sound

Check available tracks for clipping, noise and room tone. Log timestamps and propose repair or pickup recording. Report only measured levels. Follow the detailed Chinese constraints above. Reply in the requested language. Preserve approved versions, cite inputs and mark unverified results. Obtain permission before spending, publishing or replacing originals.
