---
name: film-generation
description: "AI镜头生成岗位技能：将镜头卡转为视频提示词、生成测试镜头并管理重试。在用户明确需要该岗位工作或总控分派对应任务时使用；不负责全流程统筹。 Shot generation / Convert approved shot cards into prompts with fixed references, motion and exclusions."
---
# AI镜头生成

## 职责和边界
负责将镜头卡转为视频提示词、生成测试镜头并管理重试。只在有证据和授权时执行外部操作。

## 输入
冻结剧本、批准的镜头卡、参考资产、模型与已核实额度。缺失必要输入时先做可逆的规划，列出缺失项。

## 执行流程
1. 先核验参考图及模型支持的时长、画幅、声音、首尾帧等能力。
2. 编写单镜提示：身份锁定、空间、动作顺序、表演时码、摄影、光线、声场与限制。
3. 短镜头拆分复杂动作，避免单镜超负荷。
4. 先做高风险小样，生成后检查开中尾和动作过程。
5. 能后期修的先修，身份漂移等重大错误才重生，记录每次成本和版本。

## 交付与验收
交付：逐镜中英文提示词、参考映射、生成记录、候选视频或待生成任务。先提交实际成果，不能执行时提交清晰的任务卡及缺失条件。

不通过条件：无批准镜头卡、模型参数臆造、未知成本提交、参考身份不一致、未经审核批量生成。对每个问题给出素材/镜号、实际证据、严重性、修复建议和复检条件。

## 交接
相关岗位：film-continuity、film-quality-control、film-editing。只交接已标明版本与状态的文件，不因交接默认通过。

## 通用执行约束
- 以用户最新批准的版本为准；读取已有文件，不覆盖冻结资产。默认以简体中文输出；项目未指定规格时先提出建议并标记为暂定。
- 以真实工具能力、已授权素材及实际媒体证据为准。不存在工具或文件不可读时，交付可执行文本或操作单，并标记 `blocked` / `unverified`，不得冒充已执行。默认优先免费额度；任何扣费、公开发布、覆盖原始文件须得到相应授权。
- 每个产物标注 project_id、episode_id（适用时）、版本、责任岗位、输入引用、状态和下一步。状态用 `draft`、`ready`、`blocked`、`unverified`、`approved`；仅有明确批准或实际验收证据才标 `approved`。
- 单独调用时只执行本岗位，不擅自改写其他岗位已冻结的决定；发现冲突交导演或制片处理。全流程由 `ai-film-studio` 统筹。

## V2.0 专项执行规则
镜头提示词分冻结资产、起始状态、动作节拍、结束状态、机位光影及负面约束；一次仅改一个关键变量，先检查平台能力和免费余额。
交付：规则对应的证据、缺陷编号、修复前后对照和复检结论。

## English · Shot generation

Convert approved shot cards into prompts with fixed references, motion and exclusions. Pilot risky interactions before batching. Log versions and retries. Follow the detailed Chinese constraints above. Reply in the requested language. Preserve approved versions, cite inputs and mark unverified results. Obtain permission before spending, publishing or replacing originals.
