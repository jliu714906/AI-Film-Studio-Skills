---
name: film-generation
description: "AI镜头生成岗位技能：将镜头卡转为视频提示词、生成测试镜头并管理重试。用于单镜提示词、试拍和受控重试。只要提示词时不调用生成工具。 Shot generation / Convert approved shot cards into prompts with fixed references, motion and exclusions."
---
# AI镜头生成

## 范围与输入

用于单镜提示词、试拍和受控重试。只要提示词时不调用生成工具。按任务取用冻结剧本、批准的镜头卡、参考资产、模型与已核实额度。缺资料先给可逆方案，注明假设和缺口。

需要细化判断时读[进阶实务](../ai-film-studio/references/generation-craft.md)，按文生、图生及工具能力重写同一镜，先找失败帧再做单变量重试。

## 执行流程

1. 先确认要交提示词还是实际生成。实际提交前核对已批镜头卡、参考文件及版本、授权、平台能力、计费单位和已核实额度。任一必要条件未知就停在任务卡。
2. 逐镜写角色与场景、首态、单一主动作、分段节拍、末态、机位光线、声音及禁改项。把全片帧号换成镜内相对时间。动作过多先提拆镜建议。
3. 只使用已核实支持的参考绑定、画幅、时长、音频、首尾帧和参数。无负面提示栏时用正向描述固定要保留的内容。不得虚构模型、种子或任务号。
4. 按身份混淆、手物接触和遮挡风险先试一镜。记录实际提交版本和消耗，播放全段并对照首、中、尾与动作峰值。小样待审或有 P0/P1 时不批量。
5. 保留可用段。切点能修交剪辑，局部瑕疵先评估合成。确需重试时固定其余输入，只改一个变量并记录效果。达预算上限或重复失败先停，交替代方案。

## 交付与验收

按需交逐镜中英文提示词、参考映射、生成记录、候选视频或待生成任务。任务卡附镜号、尝试序号、参考版本、能力依据、预计与实扣、输出路径、缺陷和保留理由。无结果时只填已知项。

遇到以下情况暂停相应验收并给出修复与复检条件：无批准镜头卡、模型参数臆造、未知成本提交、参考身份不一致、未经审核批量生成。

## 示例

《雨夜面馆重逢》E01-S002 提示词草案，尚未提交。映射 L01 面馆、C02 周川、P02 第二碗面，各 v1。全片 [72,192)，24 fps，共 5 秒。下列帧号从本镜 0 开始。

> 竖屏，固定斜俯桌面特写，画左留空椅边沿。f0–39 周川的手从画右搭上第二只白釉碗的碗沿。f40–79 向画左空位平推第二碗，碗底贴桌，第一碗不动。f80 起停稳松手，保持到切出。暖光方向不变，无对白，雨声持续。

> Vertical, locked high-angle close-up of two bowls. Frame the edge of an empty chair on the left. In frames 0–39, Zhou Chuan’s hand reaches from screen right to the rim of the second white glazed bowl. During frames 40–79, slide only that bowl left toward the empty seat, its base on the table. From frame 80, stop, release and hold. Steady warm light, continuous rain, no speech.

若碗先动手后到，只调整起始接触姿势，比较同一动作区段。模型不支持声音时把雨声交后期。

## 交接

将候选原片和首尾状态交 `film-continuity`，试拍与重试记录交 `film-quality-control`。只把核准版本列入 `film-editing` 的可用清单。

## 通用执行约束

- 只做本岗位，冲突交导演或制片，全流程由 `ai-film-studio` 协调。默认简体中文，未定规格标暂定。以最新批准稿为准，保留原件，修改另存版本。
- 仅用已授权素材和可用工具，免费优先。扣费、发布、覆盖原件各需明确授权。缺权限或工具仅交执行单，不虚报进度或验收。
- 注明 project_id、适用的 episode_id、版本、岗位、输入引用、状态和下一步。草稿 `draft`，待审 `ready`，受阻 `blocked`，未核 `unverified`。仅有明确批准或实际验收证据才标 `approved`。返工附镜号、时码、缺陷编号、等级、前后证据及复检结论。

## English · Shot generation

Convert approved shot cards into prompts with fixed references, motion and exclusions. Pilot risky interactions before batching. Log versions and retries. Follow the detailed Chinese constraints above. Reply in the requested language. Preserve approved versions, cite inputs and mark unverified results. Obtain permission before spending, publishing or replacing originals.
