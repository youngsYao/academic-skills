---
name: xmu-sm-academic-ppt
description: >-
  Design and produce minimalist Beamer-inspired academic presentations for School of
  Management, Xiamen University (厦门大学管理学院). Use whenever the user asks to create,
  redesign, or polish academic defense slides, thesis proposals (开题/中期/毕业答辩),
  group meeting decks (学术组会), or paper presentation PPTs in XMU School of Management
  style — starting with collaborative material discussion (framework, content, design) and
  creating a project `resource/` folder for screenshots/figures, followed by card-free
  Beamer layouts, Song'en Building & Furong Lake pen sketch cover, P01+P02 dual-reference
  image generation via gemini-nano-banana-3, mandatory user review/revision of all slide
  visuals, and AI-driven high-fidelity reconstruction into fully editable PPTX.
---

# 厦门大学管理学院学术汇报通用 PPT Skill (`xmu-sm-academic-ppt`)

专为**厦门大学管理学院**论文开题、中期检查、学位答辩、学术组会及期刊论文汇报打造的演示文稿制作流。采用**「材料研讨与 `resource/` 素材筹备 → 逐页蓝图定稿 → P01+P02 双母版定调 → 双图锚定批量出视觉稿 → 全套视觉稿人工审阅与定向修改 → AI 自主高保真还原为可编辑 PPT」**六步架构，兼顾前期方案共创、生图阶段美感、用户逐页把控与最终交付的组件可编辑性。

---

## 核心设计铁律（不可违背）

1. **双主题色板切换**（详见 [视觉规范](./references/visual_system.md)）：
   - **默认主色板 `xmu-blue`（厦大蓝 × 嘉庚红点缀）**：主色 `#163868`、嘉庚哑光砖红点缀 `#9B3A33`、纯白/微冰白素底 `#FFFFFF` / `#FAFBFD`。
   - **备选色板 `slate-white`（蓝灰 × 素白）**：主色 `#2B4159`、辅助雾蓝灰 `#6B8096`、纯素白底 `#FFFFFF` / `#F8FAFC`，极度冷静克制。
2. **坚决去卡片风、去折纸装饰**：正文画布为纯粹素白，禁止把段落套进圆角矩形卡片或加阴影；禁止使用折纸块、炫光霓虹或杂乱底纹。完全依靠**开放网格 + 极细 1px 分隔线 + 充裕留白 + 字阶对比**构建秩序。
3. **统一 Beamer 简约页眉与页脚骨架**：
   - **封面（P01）**：左上角 `厦门大学校徽 + 厦门大学管理学院`（[xmu_logo_transparent.png](./resources/xmu_logo_transparent.png)）；右上角 `颂恩楼与芙蓉湖` 钢笔细线素描（[xmu_songen_furong_sketch.png](./resources/xmu_songen_furong_sketch.png)）；中部主色标题横幅 + 下方斜切作者信息区；右下角 `自强不息 止于至善` 行楷水印（[xmu_motto_watermark.png](./resources/xmu_motto_watermark.png)）。
   - **正文页（P02–PN）**：顶部斜切通栏——左侧固定 `厦门大学校徽 + 厦门大学管理学院`，右侧主色进度带横向展示 4–5 个章节名（当前章纯白加粗，其余浅雾色弱化）；底部斜切通栏——左下学院铭牌 + 中间汇报人/主题简称 + 右下 `X / N` 页码。
4. **中英文字体规范（方案 B · 经管论文风，详见 [视觉规范](./references/visual_system.md)）**：
   - **学院抬头（「厦门大学管理学院」）**：`思源宋体` / `宋体`（macOS `Songti SC`，Windows 回退 `SimSun`）；
   - **主体中文（标题、正文、章节栏、三线表、图题/表题、页脚）**：`思源黑体`（macOS 回退 `PingFang SC`，Windows 回退 `Microsoft YaHei`）；
   - **全部英文与数字（含英文副标、三线表回归系数与显著性星号、KPI 核心数字、图/表序号、页码）**：统一 **`Times New Roman`**；
   - **数学公式**：`Times New Roman` 斜体 / `STIX` / `Cambria Math`；
   - **字号自适应**：**不规定固定字号数值**，生图与还原阶段均由模型依据参考图比例与页面内容密度自行选择最协调的字号层级。
5. **学术文案、图表标题与真实性纪律**：
   - **有图必有图题、有表必有表题**：所有表格上方居中须配 `表 X  简明表题`（表底可附左对齐 `注：...` / `数据来源：...`），所有图片/科研图/框图/截图下方居中须配 `图 X  简明图题`；全套 PPT 按出现顺序连续编号，严禁无题孤图或孤表；
   - **严禁编造数据**：统计数值、样本量、回归系数、文献年份均须有据可查，无实测依据一律改为客观定性表述；
   - **语言简洁克制**：禁用夸张营销词与活泼口语；
   - **单一简短标题**：所有正文页标题禁用 `A 与 B`、`A 和 B` 及带冒号的 `A：B` 拼接句式。

---

## 六步标准化执行流程

### Step 1｜前期材料研讨与 `resource/` 素材库创建（强制前置讨论）
- **禁止拿到材料就跳过讨论直接定稿或生图！**
- 通读用户提供的原始材料（论文、提纲、实验数据、代码、评审要求或参考文档），主动就以下四个方面与用户展开深入讨论并达成共识：
  1. **具体框架**：结合汇报场景（开题/中期/毕业答辩/组会/评审）与时长，商议建议的总页数、4–5 个章节结构、叙事主线与各部分篇幅分配；
  2. **内容取舍**：提炼核心创新点、关键实证结果、必展指标/公式/表格，明确指出材料中缺失或待补充的依据（严禁编造），共同敲定每部分讲什么、略什么；
  3. **视觉与版式设计**：确认选用的色板（默认 `xmu-blue` 或备选 `slate-white`）、各类页面适合的无卡片版式（指标带、三线表、机理流程图、图文并排、公式区等），以及哪些页面最需要真实截图或科研图表支撑；
  4. **创建项目 `resource/` 文件夹**：在当前汇报工作目录下**主动创建 `resource/` 文件夹**（用于统一存放本次 PPT 需要插入的截图、科研统计图、模型框图、实验结果图、实拍照片或合作方 Logo 等材料）。将已有图片整理归入 `resource/`，并列出**待补充素材清单**提示用户将所需截图或图片放入 `resource/`（建议按页/用途清晰命名，如 `P06_fig1_event_study.png`、`P09_ui_screenshot.png`）。

### Step 2｜逐页内容对齐与蓝图确认
- 在 Step 1 充分讨论达成一致且 `resource/` 素材盘点就绪后，整理完整的逐页蓝图并与用户逐页或分章确认：
  - 4–5 个顶部章节名、每页单一简短标题、精准中文文案、三线表与公式数据；
  - 全局连续编号的 `图 X  图题` 与 `表 X  表题`；
  - 每一张插图页对应绑定 `resource/` 文件夹中的确切图片路径。
- 获用户确认后再进入视觉生图阶段。

### Step 3｜封面（P01）+ 第一张正文（P02）双母版定调
- 参照 [Prompt 模板](./references/prompt_templates.md)，以 Skill 内置样式参考与透明素材（[style_ref_cover.jpg](./resources/style_ref_cover.jpg)、[style_ref_body.jpg](./resources/style_ref_body.jpg)、[xmu_logo_transparent.png](./resources/xmu_logo_transparent.png)、[xmu_songen_furong_sketch.png](./resources/xmu_songen_furong_sketch.png)、[xmu_motto_watermark.png](./resources/xmu_motto_watermark.png)）为参考图，先生成本次汇报的 **P01 封面** 与 **P02 第一张正文**（16:9，2K）。
- 向用户展示 P01 与 P02，确认色板（`xmu-blue` 或 `slate-white`）、页眉进度条、去卡片留白与方案 B 字体观感后，锁定母版。

### Step 4｜双图锚定批量生成全套视觉稿（P03–PN）
- **基础参考图**：**同时将定稿的 `P01` + `P02` 两张图作为前两张视觉参考图**，调用 [generate_slides_nb3.py](./scripts/generate_slides_nb3.py)（通过环境变量 `GEMINI_API_KEY` 调用 Google AI Studio `gemini-nano-banana-3`，严禁在任何文件中硬编码 Key）或内置图像工具，批量生成 `P03`–`PN`（16:9，2K）。
- **带插图页面的强制传图规则**：凡是该页需要插入图片（截图、科研统计图、模型框图、实验结果图、实拍图、Logo 等），**必须从项目 `resource/` 文件夹中读取对应的真实图片文件，一并作为第 3 张及之后的参考图传入生图模型**（即 `refs = [P01, P02, resource/图1, resource/图2, ...]`），并按 [Prompt 模板](./references/prompt_templates.md) 的模板 4 在 Prompt 中逐一指明每张参考图的角色、原比例保真要求、图文位置关系与下方 `图 X  图题`，严禁让模型凭空臆造图片或盲留空白框。
- **本阶段重心**：聚焦每一页的**视觉构图、图文比例、留白节奏、信息层级与专属图示表达**；由于 Step 6 会把整套视觉稿转换为可编辑格式，本阶段**无需为细小中文字形瑕疵或像素级对齐反复消耗额度重绘**，只需保证整页版式构图令人满意即可。

### Step 5｜全套视觉成图审阅与定向修改（强制人工门禁）
- **未获用户审阅确认前，严禁直接进入 Step 6 转换可编辑 PPT！**
- 完成 `P01`–`PN` 全部生图后，立即将整套视觉成图汇总展示给用户审阅（例如生成可视化预览文档/轮播图集并附逐页链接，标明每页编号、单一标题、当前章节高亮与 `图 X`/`表 X` 对应关系）。
- 明确询问用户对哪些页面的版式构图、图文位置、配色细节或信息组织需要修改；收到修改意见后，**仅针对需调整的页面定向修改 Prompt 并重绘单页**，再回传给用户复审，可多轮微调直至用户明确确认整套视觉模板全部定稿。

### Step 6｜AI 自主高保真还原为可编辑 PPT（核心交付）
仅在 Step 5 获得用户明确放行后执行。将定稿的每一页视觉图转换成**可编辑格式（原生 `.pptx`，可按需同步输出分层 `.svg`）**。**不预设死板的固定模板或组件限制**，由 AI 逐页审图、自主规划并编写最优还原方案，**唯一最高准则是：在保持元素可编辑的前提下，对原视觉图的还原程度越高越好**。

执行本步骤时必须遵循以下还原准则：
1. **100% 拒绝整页贴死图偷懒**：
   - 所有中文/英文标题、正文、列表要点、目录项、图题/表题、页眉章节导航、页脚文字与页码，均须还原为**独立可编辑文本框**，并严格按方案 B 区分东亚中文字体（抬头宋体 / 其余思源黑体或系统黑体）与西文/数字字体（`Times New Roman`），字号按原视觉图比例自适应还原；
   - 所有回归表、对比表与三线表，均须还原为**原生可编辑表格对象**并准确设置三线边框，且必须保留表上方居中的 `表 X  表题`；
   - 所有几何结构（Beamer 斜切顶/底栏、点缀斜杠、标题横幅、极细分隔线、流程节点、箭头连线、标号徽章等），均须还原为**原生矢量图形 / 自由多边形**，颜色直接取样或严格匹配原图；
   - 所有数学公式须采用 `Times New Roman` 斜体 / `STIX` / `Cambria Math` 清晰排版，并与原图视觉比例一致。
2. **艺术与真实视觉资产无损复用（守住画面质感）**：
   - 封面与页眉中的校徽、颂恩楼与芙蓉湖细线素描、校训书法水印，直接复用 Skill `resources/` 下的高分透明 PNG/SVG 素材，按原图精确位置与比例置入；
   - 项目 `resource/` 中存放并在 Step 4 作为第 3+ 张参考图传入的真实插图（截图、科研统计图、矢量框图、照片等），在可编辑 `.pptx` 中**严格按 Step 5 审阅定稿版面的位置与比例直接嵌入原始高清源文件**，保证图表坐标刻度、小字与细节 100% 原始无损；
   - 若生成图中存在难以用简单几何替代的独特非文字插画或局部视觉元素，应将其**精准裁切/去底后作为独立图层**放回原位，最大限度保真原图美感。
3. **精准校对真实学术文本与图表标题**：
   - 还原文本、数字、显著性星号与公式时，严格以 Step 2 核定的真实数据与文案为准，顺带彻底消除生图阶段可能出现的错字或数值偏差；
   - 逐页核查**每一张图下方均有连续编号的 `图 X  图题`、每一张表上方均有连续编号的 `表 X  表题`**，无遗漏或错号。
4. **逐页视觉对照闭环验收（必做）**：
   - 完成 `.pptx` 转换后，将其渲染回页面预览图并与 Step 5 最终审阅定稿的视觉图**逐页视觉并排对照**，仔细检查**配色、排版比例、字体大小与字重层级、斜切几何角度、留白平衡、组件对齐、有无文字重叠或溢出裁切**；
   - 凡发现与原图存在明显视觉落差，必须继续自主微调坐标、字号、间距或图形细节并重新验证，**力求视觉还原度尽可能逼近原图**后再交付。
5. **可选纯图参考包**：如用户同时需要一份原图直出的纯图 `.pptx` / `.pdf` 作为对照留档，可调用 [package_slides.py](./scripts/package_slides.py) 一键封装。

---

## 配套目录清单

- 视觉与色板规范：[references/visual_system.md](./references/visual_system.md)
- 双图定调生图 Prompt 模板：[references/prompt_templates.md](./references/prompt_templates.md)
- 双图锚定 2K 生图脚本：[scripts/generate_slides_nb3.py](./scripts/generate_slides_nb3.py)
- 纯图片快速打包工具（可选对照用）：[scripts/package_slides.py](./scripts/package_slides.py)
- 批量生图任务示例：[examples/sample_jobs.json](./examples/sample_jobs.json)
- Skill 内置通用透明素材与风格参考：`resources/`（校徽、颂恩楼与芙蓉湖素描、校训水印、封面/正文风格参考图；注意与每次新建的项目插图目录 `resource/` 区分）
