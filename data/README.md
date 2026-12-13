# 数据说明 / Data guide

[目录 · Home](../README.md) · [catalog.json](catalog.json) · [links.csv](links.csv)

JSON 按作品组织。CSV 按入口组织，共 942 行数据，对应 881 个不同网址。按 id 统计作品，按 url 统计唯一地址。清单的试玩和源码数量按有相应普通入口的不同游戏计算，二者可能重叠。

JSON has one object per entry. CSV has 942 link rows for 881 distinct URLs. Count entries by id and destinations by url. The play and code counts use distinct games with eligible links, and the two sets overlap.

| 字段 / Field | 含义 / Meaning |
| --- | --- |
| id, title, alias | 作品标识、标题和可选别名 / Entry identifier, title and optional alternate title |
| kind | game 游戏、collection 社区合集、post 演示帖 / Game, collection or creator post |
| section, otherSection | 主分组和可选的另一分组，对应 JSON 的 groups / Group keys in the JSON groups map |
| zh, en | 可选的一句话介绍 / Optional short descriptions in Chinese and English |
| links | JSON 的入口列表，在 CSV 中逐行展开 / Link objects, flattened into CSV rows |
| type, status, url, note | 入口类型、访问状态、原地址及可选的版本或场景标记 / Link type, state, original URL and optional label |

## 入口类型 / Link types

- play、site、store、project、release — 试玩、作者站、商店、项目主页、发行页 / Play, creator site, store, project and release pages.
- code、prompt、notes、update、record — 源码、提示词、说明、更新、游戏介绍 / Code, prompts, references, updates and articles.
- scene、classic、version — 场景、原版、某一版本 / Scene, original and alternate version.
- collection、post — 合集与演示帖 / Collections and creator posts.
- file — 原始文件地址，仅留档。请自行查看发行说明与作者授权。 / File reference only. Review the release page and the creator’s terms before use.

## 访问状态 / Link states

| 值 / Value | 解释 / Interpretation |
| --- | --- |
| responded | 核对时收到响应，未保证可玩 / A response was received. Playability can vary. |
| listed | 已收录，未确认当前可用性 / Listed without a current availability check |
| unconfirmed | 暂时无法确认 / The check was inconclusive |
| region | 当前地区无法访问 / Unavailable in the region checked |
| restricted | 访问受限 / Access restricted |
| missing | 未找到相应页面 / Page not found |
| mismatch | 页面内容与条目不符 / Destination did not match the entry |

分类页只链接 responded 和 listed 两种状态，并隐藏文件直链。导入其他产品时请沿用这个区分。模型分组取自作品线索，不能据此推断制作全程仅用了某个模型。

Only responded and listed links appear in the reading lists. File URLs stay in the data. Preserve these distinctions when reusing the index. A model grouping does not mean that only one model was used.

CSV 使用 UTF-8 BOM。可能触发表格公式的文本以单引号开头。程序处理请优先使用 JSON。  
CSV uses UTF-8 with a BOM and prefixes formula-like cells with an apostrophe. Prefer JSON for programmatic use.

离线校验 / Local check

~~~sh
python3 tools/check.py
~~~
