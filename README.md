<p align="center">
  <img src="./assets/logo.svg" alt="inkstone 标志" width="112" />
</p>

<h1 align="center">inkstone</h1>

<p align="center">
  <strong>让 AI 写出的文档，像资深架构师写的那样：一张图讲清机制，几句话交代取舍与边界。</strong><br>
  工具无关的文档写作 Skill · 10 类模板与共享规则 · 配图与高保真原型规范 · 可执行自检脚本
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Agent%20Skill-SKILL.md-3b82f6?style=flat-square" alt="Agent Skill" />
  <img src="https://img.shields.io/badge/Node.js-18%2B-3c873a?style=flat-square" alt="Node.js 18+" />
  <img src="https://img.shields.io/badge/Python-3.9%2B%20stdlib-22c55e?style=flat-square" alt="Python 3.9+ stdlib only" />
</p>

<p align="center">
  <a href="#快速开始"><strong>快速开始</strong></a> &nbsp;·&nbsp;
  <a href="#覆盖的文档类型"><strong>文档类型</strong></a> &nbsp;·&nbsp;
  <a href="#适用于哪些工具"><strong>适用工具</strong></a> &nbsp;·&nbsp;
  <a href="#自检脚本"><strong>自检脚本</strong></a> &nbsp;·&nbsp;
  <a href="#目录结构"><strong>目录结构</strong></a>
</p>

---

章节齐全、字数可观，不等于好文档。AI 直接生成的文档常见问题很相似：按槽位填满清单，该画的机制用长段落与胖条目硬讲，对话与修改过程混进正文，图里编出正文没有的数字，未验证的结论写成已跑通。

**inkstone** 是一个遵循 `SKILL.md` 规范、供 AI Agent 加载的文档写作 Skill。它先按文档类型分流到对应模板，再以共享规则约束内容取舍、配图、排版、证据与诚实边界，最后用脚本检查客观项并配合渲染目检。模板与规则以英文、按第一性原理书写，基于通用 Markdown 语义，不绑定任何文档工具或 Agent 产品；在线链接、知识库页面或本地路径皆可，使用时直接告诉 Agent 写到哪里即可。

| 维度 | 常见 AI 直出文档 | 使用 inkstone |
| --- | --- | --- |
| **机制表达** | 长段解释与胖条目硬讲关系，或以字符画、卡片墙充数 | 按关系选时序、状态、分层、DAG 与同构前后图，一图答一问，图号留在正文文字层，图内事实可在正文与源码中核对 |
| **内容取舍** | 按槽位填满，跨节复述，过程与沟通原话混入正文 | 先防不可接受缺陷：一个事实只写一处，删元说明与复述，按读者问题定骨架而不套死模板 |
| **格式与体裁** | 千文一壳，标题冗长带手写序号，宽表与超载单元格 | 10 类文档各自的大纲、配图配方与篇幅预算，短标题、原子列表、窄而精的表 |
| **可信度** | 预估当实测、计划当现状、工程缺口与产品待决混写 | hash 与行号各归其位，代码定位使用稳定符号，已实测、待实测与推断分层呈现，截图与附录先脱敏 |
| **交付检查** | 格式过关即交，缺少图形与状态的交叉核对 | `check_doc.py` 抓客观红线与风格提醒，量规负责读者视角复核与图渲染目检 |

## 快速开始

需要 Node.js 18+。执行以下命令即装到通用技能目录 `~/.agents/skills/inkstone`：

```bash
npx -y github:Momoyeyu/inkstone
```

安装器支持自定义技能目录 `--dir`（可重复传入）、预览改动 `--dry-run`、卸载 `--uninstall`，以及核对后覆盖软链或无关目录的 `--force`：

```bash
npx -y github:Momoyeyu/inkstone --dir /path/to/skills/inkstone
npx -y github:Momoyeyu/inkstone --dry-run
npx -y github:Momoyeyu/inkstone --uninstall
```

安装器零第三方依赖，仅复制运行所需的 `SKILL.md`、`README.md`、`references/` 与 `scripts/`。你也可以改用 [skills](https://www.npmjs.com/package/skills) 执行 `npx skills add Momoyeyu/inkstone -g`，或将仓库克隆到任意可加载 `SKILL.md` 的技能目录。

压缩包安装走 [Releases](https://github.com/Momoyeyu/inkstone/releases) 页面下载 `inkstone.skill`：它本质是顶层带 `inkstone/` 目录的 zip，按所用工具的技能导入入口导入，或解压到 `~/.agents/skills/` 等目录，使 `inkstone/SKILL.md` 就位。

装好后开启新会话，说明需求并给出目标位置即可：

```text
帮我写一份功能 PRD 放到 ~/docs/handoff-prd.md：桌面端支持把本地文件交给云端任务执行，并在手机上完成审批
```

```text
按 inkstone 评审 <文档链接>，重点看配图是否讲清机制、图注编号与文风，并就地做局部修订
```

```text
源码在 ./repo，拆解它的回执与早停机制，写成一页拆解文档落到知识库「调研」目录下
```

## 覆盖的文档类型

| 类型 | 适用场景 | 典型特征 |
| --- | --- | --- |
| `bugfix` | 缺陷定位、修复复盘、故障机制分析 | 现象 → 因果定位 → 修复 → 含边界的验证 → 待办 |
| `feature-prd` | 新功能或策略需求，含轻量交付单 | 场景与交互、机制与契约、分屏原型、bad case 与验收 |
| `ui-alignment` | 设计稿还原、前后视觉走查 | 烘焙对比截图为主，逐项判断留痕归因 |
| `eng-spec` | 模块 Context、协议与接口契约 | 接口标在连线上的边界图，规则表与状态标注 |
| `tech-proposal` | 重构、迁移、可行性与落地方案 | 改前后清单 → 目标分层 → MR 计划与 DAG → 代码定位 |
| `decision-alignment` | 跨文档口径对齐、冲突拍板、纪要 | 引证对账、逐条销号、唯一未决清单 |
| `research-survey` | 调研 hub、路线与文献综述、基准评测 | 最小闭环图、带来源与代价的判断、问题式导航 |
| `teardown` | 竞品与开源项目机制拆解 | 交付机制判断而非 API 字典，按可借用、需改造、不采纳三档给启示 |
| `product-intro` | 产品介绍、内测推广与上手引导 | 价值点、何时别用、三步上手、带口径的实测 |
| `ops-status` | 进度同步、交接看板、QA 验收手册 | 单一权威基线、状态一致、可执行步骤与排障 |

每类模板包含适用边界、标题写法、叙事骨架、逐节取舍、配图配方与密度、表格与定位建议、推荐范式、反模式与可解析的 Markdown 起步骨架；骨架按叙事顺序排列，按需删节使用。

## 适用于哪些工具

模板与规则基于通用 Markdown 语义——标题层级、GFM 表格、围栏代码与 mermaid、提示块与引用、任务列表、链接与图片——因此可直接用于 Markdown 工作流；在富文本或在线文档中，按载体映射为原生块，映射对照见 [`references/common-rules.md`](references/common-rules.md) §0。

| 工具类型 | 示例 | 使用方式 |
| --- | --- | --- |
| **本地 Markdown 与知识库** | Obsidian、VS Code Markdown 预览、Typora、Foam、Dendron | 直接读写 `.md` 文件，支持 GFM 提示块（如 `> [!NOTE]`）与 mermaid 的环境直接渲染 |
| **代码托管与 Wiki** | GitHub Issues、Discussions、Wiki、Docs，GitLab，Gitea | 原生支持 GFM 表格、任务列表与 mermaid，按 diff 或 PR 局部修订 |
| **在线协作文档与知识库** | 飞书 Lark、Notion、Confluence、Outline | 规则与模板直接适用，Agent 经平台 API、MCP 或 CLI 映射为原生提示块、文档引用与插图；不支持 mermaid 渲染时改嵌导出图 |
| **其他文档管线** | 文档生成流水线，VitePress、Docusaurus、MkDocs 等静态站 | 示例之外均可使用，只要能映射上述表达形式 |

自检脚本同样平台无关：直接检查 Markdown，自动识别类 XML 富文本导出与含正文的 JSON，并按中英等效长度单位评估中英文篇幅。

## 目录结构

- [`SKILL.md`](SKILL.md)：核心原则、按需加载流程、10 类路由与自检命令，只放入口与索引。
- [`references/common-rules.md`](references/common-rules.md)：跨类型共享层，覆盖载体对照、质量标尺、内容取舍、反 slop 信号、格式与表格、提示块与图注、选图与图文硬规则、篇幅分层、证据与脱敏、自评量规与交付清单。
- `references/types/`：上表 10 类模板与各自的 Markdown 起步骨架。
- [`references/ui-prototypes.md`](references/ui-prototypes.md)：高保真 SVG 界面原型图规范，含画布分屏、状态语义、防误触与渲染兼容。
- [`references/workflow-and-prompting.md`](references/workflow-and-prompting.md)：按需加载的协作口径——借鉴参考文档、确认与授权边界、失效内容处置、把返工反馈转成修改动作、多 Agent 协作。
- [`scripts/check_doc.py`](scripts/check_doc.py) 与 [`scripts/crop_preview.py`](scripts/crop_preview.py)：客观项自检脚本，以及导出预览图与截图的纯白补边裁切脚本。

## 自检脚本

在技能目录运行脚本。`check_doc.py` 仅需 Python 3.9+ 标准库；`crop_preview.py` 需要 Pillow 或 macOS 自带的 `sips`。

```bash
# Markdown 文档：按类型阈值检查，附带本地图源的烘焙图号与 SVG 渲染红线
python3 scripts/check_doc.py draft.md --type feature-prd \
  --svg ./moment-1.svg --diagram ./seq.mmd ./arch.svg \
  --deny-file ./.doc-deny.txt

# 类 XML 富文本导出、JSON 导出，或 stdin 管道
python3 scripts/check_doc.py export.xml --type bugfix
cat draft.md | python3 scripts/check_doc.py - --type teardown --json

# 裁掉导出预览图的纯白补边，支持单张 -o 与批量 --out-dir / --suffix
python3 scripts/crop_preview.py preview-raw.jpg -o preview.jpg
python3 scripts/crop_preview.py preview-*-raw.jpg --out-dir ./preview --suffix ""
```

检查输出三级：阻断 BLOCK、提醒 WARN、提示 INFO，其中 INFO 不影响退出码；退出码 `0` 为通过，`1` 表示存在 BLOCK、输入或参数错误，或开启 `--strict` 时出现 WARN。长度类阈值按「等效单位」计算，汉字约记 1、英文词记 1.6，避免英文文档按字符数被误报。

| 参数 | 默认值 | 说明 |
| --- | --- | --- |
| `source` | 位置参数 | Markdown、XML 或 JSON 文件，传 `-` 读 stdin |
| `--type` | `default` | 10 类之一或跨型默认，切换篇幅、表数、条目与标题长度等提醒阈值 |
| `--svg` | 无 | 按文档顺序传入原型 SVG，或写作 `<图 id>=<path.svg>`；开启 SVG 渲染红线与分屏状态表 1:1 检查 |
| `--diagram` | 无 | 本地图源，如 `.mmd` / `.svg`，检查图内烘焙图号，SVG 同时跑渲染红线 |
| `--panel-col` | 中英文常见分屏列名 | 状态表分屏列的表头正则，可用参数覆盖 |
| `--canonical-stage` | 关闭 | 传入统一阶段口径如 `本期`，开启「一期/phase 1」等表述一致性提醒 |
| `--deny-file` / `--meta-file` | 无 | 自定义敏感词与沟通元说明清单，每行一词或 `re:<正则>`，`#` 起注释 |
| `--strict` / `--json` | 关闭 | WARN 视为失败；输出 JSON 报告 |

主要检查项：中英文 AIGC 声明、第一人称权限解释、对话口吻与 TODO 占位，「仅示意/illustrative data」等诚实标注仅记 INFO；手写章节号与超长标题；图注编号（`图 N` / `Fig. N` / `Figure N`）连续性与悬空引用；图内烘焙图号；框线字符画（普通目录树放行）；胖列表、长段、超载单元格与过宽表；叙事句堆 `file:line` 与 hash（基线、测试与定位等章节豁免）；超长 alt 与空图注；超过 2 层的列表；提示块嵌套或内放表格，并识别 GFM 提示块；XML 语法与 mermaid `<br/>`、XML 正文残留 `**`；私钥、Token、SSH 目标、本机目录、内网 IP、疑似验证码与手机号，以及 `--deny-file` 命中。

> 仓库默认忽略 `.doc-deny.txt`，可放团队敏感词清单，含敏感信息的清单请勿入库。
> 脚本只覆盖客观可验项：0 BLOCK 不代表内容合格，仍需按共享层 §10 量规复核内容并目检渲染图。

## 开发与测试

```bash
python3 -m unittest discover -s tests   # 等价于 npm test
```

欢迎到 [Issues](https://github.com/Momoyeyu/inkstone/issues) 反馈模板缺口、真实文档翻车案例与脚本误报。
