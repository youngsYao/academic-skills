# 运行和复用

Python 依赖为 Matplotlib 3.9 或更新版、fontTools 和 Pillow。示例还使用 NumPy。字体从本机读取，默认查找 SimSun 或简体 Songti 及 Times New Roman。可提供已安装的 TrueType 字体文件，或为 TTC 指定字体索引。模块临时从本机字体构建混排字体，保留含公式标签中的宋体汉字和 Times New Roman 数字。技能包不包含字体文件。 [Matplotlib 字体说明](https://matplotlib.org/3.9.0/users/explain/text/fonts.html)

## 运行示例

从技能目录运行，替换输出目录为当前任务的交付位置。

```bash
python3 examples/render_examples.py --mode both --output-dir ./demo-figures
```

可选 `--mode color` 或 `--mode grayscale`。如需使用指定字体文件，传入 `--cjk-font` 或 `--latin-font`，TTC 可再指定 `--cjk-index` 与 `--latin-index`。示例包含盈亏平衡／购租费用和模拟密度／累计概率／相关性两种组合图，使用可复现的演示数据。

## 复用模块

将 `scripts` 加入当前任务的 Python 模块路径。将创建、绘制和导出放在同一个 `publication_style` 范围内，以保持字体和 PDF 设置一致。示例中的留白可按轴标签和排版调整。

```python
import matplotlib
matplotlib.use("Agg")
from academic_plots import publication_style, make_figure, export_figure

with publication_style(mode="grayscale") as style:
    fig, ax = make_figure(width_mm=95, height_mm=68)
    fig.subplots_adjust(left=.18, right=.95, bottom=.26, top=.94)
    style.line(ax, [1, 2, 3], [12, 13, 15], "方案甲", series=0)
    style.line(ax, [1, 2, 3], [11, 14, 16], "方案乙", series=1)
    style.axes(ax, "年限／a", "费用／万元")
    style.legend(ax, location="upper left")
    export_figure(fig, "费用对比", title="图 1　方案费用对比", mode=style.mode)
```

- `make_figure` 支持毫米宽高和多分面。`line` 以序号选择颜色、线型和点形。`bar_style` 可直接传给 `bar` 或 `barh`。连续曲线可通过 `markers=False` 保留线型并隐去点。标签与刻度使用实际字体度量进行排版。
- 在最后一次调整边距后调用 `panel_caption(ax, "(a) …")`。它根据横轴标签与刻度的实际位置留出间距。互相传入 `align_with` 可对齐同一行的子图题。预留总图题空间，再由 `export_figure` 置底居中。指定 `show_caption=False` 可在正文中独立添加图题。
- 导出不裁掉图幅边缘，以保留设定的物理尺寸。页外元素、子图题与总图题碰撞、缺字和灰度版的彩色元素会报错。复杂图仍应逐幅检查标注与图例。
- 如可使用 Poppler，以 `pdffonts` 检查嵌入字体并用 `pdfimages -list` 检查是否引入了位图。用图像属性核对 600 dpi，并在 PDF 阅读器中检查缩放效果。
