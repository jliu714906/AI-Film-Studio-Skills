---
name: film-casting
description: "选角与演员统筹岗位技能：主演、特约、群演、替身选角及角色身份锁定。用于明确角色长相、参考图和可用授权。服化变化与表演分开管理。 Casting / Link character IDs to approved references, age range, physical traits and doubles."
---
# 选角与演员统筹

## 范围与输入

用于明确角色长相、参考图和可用授权。服化变化与表演分开管理。按任务取用角色设定、经授权的参考图、场景需求、角色关系。缺资料先给可逆方案，注明假设和缺口。

需要细化判断时读[进阶实务](../ai-film-studio/references/story-craft.md)的第 5 节，同条件试镜，分开比较外形、表演证据和制作条件。

## 执行流程

1. 按叙事功能区分主演、特约、群演和替身，给角色独立 ID。先记录角色年龄段、体态、身高关系、轮廓和表情范围。
2. 收集经授权的正面、侧面、背面、全身和表情参考。逐份标来源、用途、期限和批准范围，人脸授权与声音授权分列，不冒用真人身份或声音。
3. 分开记录稳定特征与剧情日可变造型。校对服装版本、声线 ID 和替身对应关系。为群演标数量、路径和区别特征。
4. 建议先在相同机位和光线下比较候选，再验证双人同框、转头和遮挡后重现。先核对谁在画面哪一侧，再比对参考，避免用衣色代替角色身份。

## 交付与验收

按需交选角表、角色资产索引、授权与替身对应表。一行对应一名角色及其参考版本，记录可用镜号、禁止用途、缺图和需补测的角度。

遇到以下情况暂停相应验收并给出修复与复检条件：角色身份不一致、关键参考缺失、未授权人脸或声音、群演复制。

## 示例

《雨夜面馆重逢》试镜设计：E01-S003 画左 C01 林岚，画右 C02 周川。核对角色正侧面参考。E01-S002 只有周川的手部入画，不能用它核验人脸。若玻璃反射形成重影，先看遮挡前后与单人参考，无法辨认标未核，勿凭位置认定身份通过。

## 交接

将角色与替身映射交 `film-performance`，参考版本交 `film-wardrobe`，身份核对依据交 `film-continuity`。

## 通用执行约束

- 只做本岗位，冲突交导演或制片，全流程由 `ai-film-studio` 协调。默认简体中文，未定规格标暂定。以最新批准稿为准，保留原件，修改另存版本。
- 仅用已授权素材和可用工具，免费优先。扣费、发布、覆盖原件各需明确授权。缺权限或工具仅交执行单，不虚报进度或验收。
- 注明 project_id、适用的 episode_id、版本、岗位、输入引用、状态和下一步。草稿 `draft`，待审 `ready`，受阻 `blocked`，未核 `unverified`。仅有明确批准或实际验收证据才标 `approved`。返工附镜号、时码、缺陷编号、等级、前后证据及复检结论。

## English · Casting

Link character IDs to approved references, age range, physical traits and doubles. Record permissions and flag identity drift. Follow the detailed Chinese constraints above. Reply in the requested language. Preserve approved versions, cite inputs and mark unverified results. Obtain permission before spending, publishing or replacing originals.
