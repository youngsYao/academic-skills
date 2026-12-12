# academic-skills

面向中文学术写作、管理科学与工程/系统工程论文作图，以及厦门大学管理学院学术汇报演示的个人 Agent Skills 集合，兼容 **CC Switch**、`npx skills`、Codex、Antigravity 与 Claude Code 等主流 AI 编程 Harness。

## 包含的 Skills

| Skill | 说明 | 核心资源 / 脚本 |
| --- | --- | --- |
| [`academic-bw-diagrams`](./skills/academic-bw-diagrams/SKILL.md) | 中文管理科学与工程、系统工程及工程经济学论文的期刊印刷风格纯黑白框图（技术路线图、架构对比、决策流程、风险闭环） | `scripts/paper_diagram.py`、`scripts/export_mono.py`、`references/` |
| [`academic-paper-formatting`](./skills/academic-paper-formatting/SKILL.md) | 学术论文与课程论文写作及排版格式规范（默认含厦门大学校徽封面、GB/T 7714 参考文献、量和单位校对） | `assets/xmu-logo.png` |
| [`academic-quant-plots`](./skills/academic-quant-plots/SKILL.md) | 论文量化统计图（方案比较、时序、盈亏平衡、敏感性、模拟分布与组合图，支持低饱和配色、灰度印刷编码及矢量 PDF / 600 dpi PNG） | `scripts/academic_plots.py`、`examples/render_examples.py`、`references/` |
| [`xmu-sm-academic-ppt`](./skills/xmu-sm-academic-ppt/SKILL.md) | 厦门大学管理学院 Beamer 风格学术汇报 PPT 工作流（前期材料研讨 → 蓝图确认 → P01+P02 双母版生图 → 人工审阅 → 高保真可编辑 PPTX 还原） | `resources/`（校徽、颂恩楼素描、校训水印、风格参考图）、`scripts/generate_slides_nb3.py`、`scripts/package_slides.py`、`references/` |

## 安装与跨 Harness 更新

### 方式一：通过 CC Switch 统一管理（推荐）

1. 打开 **CC Switch → Skills → 仓库管理**。
2. 添加 GitHub 仓库：`youngsYao/academic-skills`，分支选择 `main`。
3. 在仓库列表中安装或一键更新上述 Skill，并勾选需要启用的 Harness（Codex / Antigravity / Claude Code 等）。

### 方式二：通过 `npx skills` CLI 安装

```bash
npx skills add youngsYao/academic-skills
```

## 本地开发与同步工作流

本地开发仓库位于 `~/Documents/academic-skills`。

1. **在本地仓库修改并推送到 GitHub**：
   ```bash
   cd ~/Documents/academic-skills
   git status
   git add .
   git commit -m "update: <变更说明>"
   git push
   ```
2. **立即同步到本机 `~/.cc-switch/skills/`（无需等待远程拉取）**：
   ```bash
   for name in academic-bw-diagrams academic-paper-formatting academic-quant-plots xmu-sm-academic-ppt; do
     rsync -a --delete --exclude='.DS_Store' --exclude='__pycache__' \
       ~/Documents/academic-skills/skills/"$name"/ ~/.cc-switch/skills/"$name"/
   done
   ```
3. **如果直接在某 Harness 中修改了 `~/.cc-switch/skills/<name>`，回写到 Git 仓库再推送**：
   ```bash
   for name in academic-bw-diagrams academic-paper-formatting academic-quant-plots xmu-sm-academic-ppt; do
     rsync -a --delete --exclude='.DS_Store' --exclude='__pycache__' \
       ~/.cc-switch/skills/"$name"/ ~/Documents/academic-skills/skills/"$name"/
   done
   cd ~/Documents/academic-skills && git status
   ```
