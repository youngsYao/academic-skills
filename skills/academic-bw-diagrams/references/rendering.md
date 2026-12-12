# 绘制与导出方法

随附的两个 Python 脚本可复用字体、公式、正交走线和黑白导出。优先检查当前工作环境提供的 Python 和 PDF 渲染工具。矢量绘制需要 ReportLab，PNG 导出需要 Pillow、pypdf 和 Poppler 的 `pdftoppm`。

字体从本机读取。脚本识别 macOS 简体 Songti、Windows SimSun 与常见 Times New Roman 文件名。字体另存时，创建画布时传入 `font_dir`。配套文件不分发字体。

## 绘制示例

把技能的 `scripts` 目录加入当前任务 Python 的模块搜索路径。坐标用 pt，以左上角为原点。默认成品的 16:9 画幅为 552.96 × 311.04 pt，4:3 为 552 × 414 pt。可用 `width_mm` 按给定栏宽设置尺寸。

```python
from paper_diagram import Diagram, Span

d = Diagram("示意图.pdf", ratio=(16, 9), title="图 1　判别流程")
d.rect(18, 120, 100, 54, dashed=True)
d.text(68, 150, "条件输入", size=9, align="center", max_width=88)
d.diamond(213, 147, 104, 72)
d.text(
    213, 150,
    [Span("R", italic=True), Span("*", scale=0.72, rise=0.38),
     "(", Span("T", italic=True), ")"],
    size=10, align="center", max_width=90,
)
d.arrow([(118, 147), (161, 147)])
d.caption("图 1　判别流程")
d.save()
```

- `text` 支持普通字符串或字符串与 `Span` 的序列，按真实字体选择字形，并可用 `max_width` 拒绝超宽文字。用 `lines` 传入人工分好的多行。使用 `measure` 预先估算宽度。
- `line` 和 `arrow` 接收一组正交顶点。用 `rect(..., dashed=True)` 画分组边框，用同心的两个 `rect` 画双线框。
- 保持 PDF 里的文字为文本，并用 `pdffonts` 确认实际字体名和嵌入状态。用 `pdftotext -raw` 辅助比对符号和文字，以渲染预览确认排版与箭头。外部来源的 PDF 需另行确认其颜色与矢量结构。

## 导出纯黑白位图

```bash
python <技能目录>/scripts/export_mono.py "示意图.pdf" "示意图.png" --dpi 600
```

脚本对单页 PDF 渲染后无抖动地二值化，写入 DPI 并验证 1 位输出。对 16:9、4:3 等常用比例保留整数像素比例。放大查看细小的宋体笔画与上下标。必要时通过 `--threshold` 微调二值化阈值后重新校样。
