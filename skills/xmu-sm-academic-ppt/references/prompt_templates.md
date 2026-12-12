# 2K 学术 PPT 视觉生图 Prompt 模板（双图风格锁死）

> **阶段定位**：在 Step 1–2 完成材料研讨、`resource/` 素材筹备与逐页蓝图定稿后，Step 3–4 负责产出高审美的 2K 学术页面视觉稿（构图、留白、图示创意与视觉层级），经 **Step 5 用户逐页审阅并完成局部修改定稿**后，再由 **Step 6** AI 自主高保真转换为可编辑 PPT。生图阶段应明确**中英文字体风格（方案 B）**与**图题/表题硬性规范**；**字号不写死具体数值，由模型参照参考图比例与页面密度自适应控制**。

## 全模板通用硬性指令（每页 Prompt 均须包含）

- **Typography (Scheme B — Journal Editorial Style)**:
  - College masthead `"厦门大学管理学院"` in dignified Chinese Songti serif bold (`思源宋体 / Songti SC`).
  - All other Chinese text (slide title, chapter bar, headings, body bullets, table labels, figure/table captions, footer) in crisp modern Chinese sans-serif (`思源黑体 / PingFang SC`).
  - ALL English text, Latin letters, numbers, regression coefficients, p-values, KPI digits, figure/table index numbers, and page numbers (`X / N`) in classic **`Times New Roman`** serif; mathematical equations in classic serif italic (`Times New Roman` / `STIX` LaTeX math).
  - Let font sizes scale naturally and harmoniously to match the visual proportions of the reference slides (do NOT force rigid numeric font sizes).
- **Mandatory Figure & Table Captions**:
  - EVERY table MUST include a centered title directly ABOVE the top rule: `表 X  {简明表题}` (with optional subtle left-aligned `注：...` beneath the bottom rule).
  - EVERY figure, chart, diagram, flow chart, or screenshot MUST include a centered caption directly BELOW the visual: `图 X  {简明图题}`.

---

## 模板 1｜Step 3：封面定调图（P01）

- **参考图**：
  1. `resources/style_ref_cover.jpg`（构图与学术克制感锚点）
  2. `resources/xmu_logo_transparent.png`（官方厦大校徽）
  3. `resources/xmu_songen_furong_sketch.png`（颂恩楼与芙蓉湖细线素描）
  4. `resources/xmu_motto_watermark.png`（`自强不息 止于至善` 水印）
- **Prompt 骨架**：
  ```text
  Generate a crisp 16:9 2K minimalist academic Beamer-inspired COVER SLIDE for School of
  Management, Xiamen University (厦门大学管理学院), matching the exact layout, clean
  proportions, and restrained scholarly elegance of Reference Image 1 (style_ref_cover.jpg).
  STRICTLY NO origami, NO boxy cards, NO drop shadows, NO cluttered textures.

  Typography (Scheme B):
  - College name "厦门大学管理学院" in bold Chinese Songti serif; main/subtitle & author Chinese
    text in crisp modern Chinese sans-serif; ALL English text and numerals in classic Times New Roman.
  - Scale font sizes harmoniously according to Reference Image 1 proportions.

  Color palette:
  - {若选 xmu-blue: Primary XMU Deep Navy #163868, subtle muted Jiageng brick-red #9B3A33 thin trim, crisp off-white canvas #FAFBFD, cool mist #EDF2F7 author strip}
  - {若选 slate-white: Primary Cool Slate Blue #2B4159, muted steel-blue #4E6782 thin trim, crisp pure-white canvas #F9FAFC, soft mist #EEF2F6 author strip}

  Elements and Simplified Chinese text:
  1. Top-left: Official circular Xiamen University crest (Reference 2) beside bold Songti serif
     "厦门大学管理学院" and Times New Roman uppercase "SCHOOL OF MANAGEMENT, XIAMEN UNIVERSITY".
  2. Top-right: Delicate architectural pen-and-ink sketch of Xiamen University Song'en Building &
     Furong Lake (Reference 3), resting cleanly above the middle banner without overlapping text.
  3. Middle full-width solid primary banner with a thin accent top border:
     - Main title (crisp bold white): "{主标题}"
     - Subtitle (clean white): "{副标题}"
  4. Lower slanted Beamer trapezoid strip (soft mist fill, slanted right edge with thin accent slash):
     - Line 1 (bold primary): "汇报人：{姓名}　　指导教师：{导师}"
     - Line 2 (dark ink): "{院系与专业信息}"
  5. Bottom-left: "{日期}" (numerals in Times New Roman). Bottom-right: faint refined calligraphy
     watermark "自强不息 止于至善" (Reference 4).
  ```

---

## 模板 2｜Step 3：第一张正文母版（P02）

- **参考图**：
  1. `resources/style_ref_body.jpg`（Beamer 斜切顶/底栏与去卡片开放骨架锚点）
  2. 本次已定稿的 `P01` 封面（锁定本次汇报色板与院系识别）
- **Prompt 骨架**：
  ```text
  Generate a crisp 16:9 2K minimalist academic BODY SLIDE (P02) strictly matching the slanted
  Beamer top masthead, pure-white card-free open canvas (#FFFFFF), hairline dividers, and
  slanted bottom footer of Reference Image 1 (style_ref_body.jpg), harmonized with the exact
  color palette of Reference Image 2 (Cover P01).
  STRICTLY NO boxed cards, NO rounded white card containers, NO drop shadows, NO origami.

  Typography (Scheme B):
  - Masthead "厦门大学管理学院" in bold Songti serif; all other Chinese text in clean Chinese
    sans-serif; ALL English letters, numbers, indices, and page numbers in classic Times New Roman.
  - Match typography scale naturally to Reference Image 1 proportions.

  1. Top slanted Beamer masthead:
     - Left white section (thin primary bottom underline): Xiamen University crest + Songti serif
       "厦门大学管理学院" + small Times New Roman "SCHOOL OF MANAGEMENT, XIAMEN UNIVERSITY".
     - Thin slanted accent slash separating left and right.
     - Right solid primary chapter progress ribbon displaying 5 chapters evenly spaced:
       "{章节1}" (ACTIVE: bright bold white) · "{章节2}" · "{章节3}" · "{章节4}" · "{章节5}" (inactive muted mist).
  2. Slide title (top-left, single concise heading without colons or '与', bold primary with a short accent underline bar):
     "{P02单一简洁标题}"
  3. Open pure-white content layout (generous whitespace, thin 1px #DCE2E8 dividers only; if any
     table or figure appears, include centered `表 X  表题` above table / `图 X  图题` below figure):
     {精确描述 P02 版式布局与核心要点}
  4. Bottom slanted Beamer footer:
     - Left solid primary slanted badge with thin accent slash: "厦门大学管理学院"
     - Middle soft-mist bar: "{汇报人} · {报告简称}"
     - Far right page number (Times New Roman): "2 / {N}"
  ```

---

## 模板 3｜Step 4：纯文字 / 表格 / 流程图正文页（P03–PN）

- **必传双参考图**：`[本次定稿的 P01 封面, 本次定稿的 P02 正文母版]`（用双图同时锁死学院视觉语言、色板与去卡片 Beamer 骨架）
- **注意**：如果本页需要插入任何外部图片（科研图表、系统截图、照片、框图、Logo 等），**必须改用下方「模板 4」并将对应图片一并传入参考图列表**。
- **Prompt 骨架**：
  ```text
  Generate Slide P{i:02d} (16:9, 2K) strictly anchored to the exact visual system of Reference
  Image 1 (Cover P01) and Reference Image 2 (Body Master P02). Keep the IDENTICAL slanted
  Beamer top masthead, pure-white card-free open canvas (#FFFFFF), thin 1px hairline dividers,
  and slanted bottom footer. ZERO cards, ZERO drop shadows, ZERO origami.

  Typography (Scheme B):
  - Masthead "厦门大学管理学院" in bold Songti serif; Chinese body/headings/captions in clean
    Chinese sans-serif; ALL English text, numbers, table coefficients, p-values, figure/table
    numbers, and page numbers in classic Times New Roman; math equations in serif STIX/LaTeX style.
  - Scale font sizes naturally to match Reference Image 2 proportions.

  - Top chapter progress bar (ONLY highlight "{当前激活章节}" in bright bold white; keep all other chapters muted):
    "{章节1}" · "{章节2}" · "{章节3}" · "{章节4}" · "{章节5}"
  - Slide title (bold primary + short accent underline): "{本页单一简洁标题}"
  - Layout & content (MANDATORY: any table MUST have a centered title `表 X  {表题}` directly above
    its top rule; any diagram/flowchart MUST have a centered caption `图 X  {图题}` directly below it):
    {具体开放式版式结构与精准文案 / 三线表及表题 / 机制流程图及图题 / 数学公式}
  - Bottom footer: Left "厦门大学管理学院" | Middle "{汇报人} · {报告简称}" | Right "{i} / {N}" (Times New Roman).
  ```

---

## 模板 4｜Step 4：带插入图片的页面（从项目 `resource/` 传入真实图片）

当某一页需要插入**真实图片**（存放在项目 `resource/` 文件夹中的科研统计图、回归/敏感性图、实验结果图、技术路线框图、软件/界面截图、实拍照片、合作方 Logo 等）时，**必须把 `resource/` 下对应的真实图片直接传入生图模型**，让模型基于真实图片的宽高比、色彩与视觉重心统筹整页排版，严禁凭空编造假图或盲目留空；**且每张插入图下方必须配连续编号的中文图题（`图 X  简明图题`）**。

- **必传参考图顺序（严格按序号在 Prompt 中指代）**：
  1. `Reference Image 1`：本次定稿的 `P01` 封面（锁色板与学院识别）
  2. `Reference Image 2`：本次定稿的 `P02` 正文母版（锁 Beamer 斜切顶/底栏与去卡片骨架）
  3. `Reference Image 3`（及 `Reference Image 4`, …）：**项目 `resource/` 文件夹中本页需要插入的真实图片源文件**（如有多张图，按顺序传入并逐一写明摆放位置与各自图题）

- **单图排版 Prompt 骨架（左图右文 / 上图下文按原图宽高比自适配）**：
  ```text
  Generate Slide P{i:02d} (16:9, 2K) strictly anchored to the visual system of Reference Image 1
  (Cover P01) and Reference Image 2 (Body Master P02), faithfully integrating Reference Image 3
  ({图片类型说明，如：empirical regression chart / system interface screenshot / experimental diagram})
  as the focal visual asset of this slide.
  Keep the IDENTICAL slanted Beamer top masthead, pure-white card-free open canvas (#FFFFFF),
  thin 1px hairline dividers, and slanted bottom footer. ZERO boxed cards, ZERO heavy drop shadows, ZERO origami.

  Typography (Scheme B):
  - Masthead "厦门大学管理学院" in bold Songti serif; Chinese headings/bullets/captions in clean
    Chinese sans-serif; ALL English text, numbers, figure numbers, and page numbers in classic
    Times New Roman. Adapt font sizes naturally to Reference Image 2 proportions.

  - Top chapter progress bar (ONLY highlight "{当前激活章节}" in bright bold white):
    "{章节1}" · "{章节2}" · "{章节3}" · "{章节4}" · "{章节5}"
  - Slide title (bold primary + short accent underline): "{本页单一简洁标题}"
  - Inserted Image Rules (CRITICAL — Reference Image 3):
    * Place Reference Image 3 prominently in the {left zone (~58% width) / upper wide zone (~62% height), matching its natural aspect ratio}.
    * PRESERVE Reference Image 3 faithfully: keep its EXACT original aspect ratio, layout, data curves/bars, axis structure, and visual subject WITHOUT cropping important edges, WITHOUT distorting proportions, and WITHOUT hallucinating or altering its data/content.
    * Seamless card-free integration: blend white-background charts directly onto the pure-white (#FFFFFF) canvas with NO card box or shadow (for screenshots/photos, use clean crisp straight edges or an ultra-subtle 1px #DCE2E8 hairline border only).
    * MANDATORY centered figure caption directly beneath Reference Image 3: "图 {X}  {简明图题}" (figure index in Times New Roman, Chinese in bold sans-serif).
  - Accompanying analysis ({right zone separated by a single ultra-thin 1px vertical hairline #DCE2E8 / bottom 3-column open strip}):
    {与该图片紧密呼应的 2–3 条凝练学术解读或关键发现；如同时含表格，务必在表上方居中标注 `表 Y  简明表题`}
  - Bottom footer: Left "厦门大学管理学院" | Middle "{汇报人} · {报告简称}" | Right "{i} / {N}" (Times New Roman).
  ```

- **多图并排补充说明**（当本页需插入 2–3 张真实图片时）：
  - 在参考图列表中依次追加 `Reference Image 3`、`Reference Image 4`（、`Reference Image 5`）；
  - 在 Prompt 的 `Inserted Image Rules` 中逐一绑定每张参考图的**序号、位置、对齐方式（等高水平并排或主辅错落）及各自的强制图题**，例如：
    - `Reference Image 3` 放左侧（下方居中图题：`图 2a  基准回归动态效应`），`Reference Image 4` 放右侧（下方居中图题：`图 2b  异质性分组检验`），两图顶部与底部严格水平对齐，下方用一条 1px 浅灰横线引出整行核心结论。

> **与 Step 5–6 衔接提示**：本页生图完成后需先纳入 Step 5 全套成图一并交由用户审阅确认；确认定稿进入 Step 6 还原可编辑 `.pptx` 时，直接按本页定稿的精确坐标与尺寸，从项目 `resource/` 置入**原始高清源文件**（`Reference Image 3+` 的本地原图），同时将图题/表题还原为可编辑文本框（中文黑体 + 编号数字 `Times New Roman`），保留整页构图美感与图表细节的 100% 原始清晰度。
