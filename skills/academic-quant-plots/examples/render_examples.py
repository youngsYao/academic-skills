"""Render two reproducible demonstrations using synthetic data."""

import argparse
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from academic_plots import export_figure, make_figure, panel_caption, publication_style


def draw_costs(style, folder):
    fig, (a, b) = make_figure(width_mm=180, height_mm=94, ncols=2)
    fig.subplots_adjust(left=.105, right=.968, bottom=.257, top=.83, wspace=.40)
    volume = np.arange(0, 1001, 50)
    slope_manual, slope_mixed = .046, .014
    fixed = 19
    crossing = fixed / (slope_manual - slope_mixed)
    style.line(a, volume, fixed + slope_mixed * volume, "设备协同", series=0, markevery=5)
    style.line(a, volume, slope_manual * volume, "人工方案", series=1, markevery=(2, 5))
    a.axvline(crossing, color=style.palette["gray"], linestyle=":", linewidth=.7)
    a.scatter(crossing, crossing * slope_manual, marker="D", s=22, facecolor="white",
              edgecolor=style.palette["oxide"], linewidth=1, zorder=6)
    a.annotate(f"临界量 {crossing:.0f} 件/d", (crossing, crossing * slope_manual), (370, 37),
               ha="right", fontsize=7.5,
               arrowprops=dict(arrowstyle="-", color=style.palette["gray"], linewidth=.65))
    style.axes(a, r"日均业务量 $q$／(件/d)", "年等效成本／(万元/a)")
    a.set(xlim=(0, 1030), ylim=(0, 49), xticks=[0, 200, 400, 600, 800, 1000])
    style.legend(a, columns=2)

    positions = np.arange(3)
    width = .30
    for idx, (name, cost) in enumerate((("买断", [20.1, 21.3, 23.0]), ("租赁", [22.1, 22.2, 22.3]))):
        bars = b.bar(positions + (idx - .5) * width, cost, width, label=name, **style.bar_style(idx))
        b.bar_label(bars, fmt="%.1f", padding=2.5, fontsize=7.1)
    b.set(xticks=positions, ylim=(0, 28), xlim=(-.47, 2.47))
    b.set_xticklabels(("五年持有", "四年换代", "三年换代"))
    style.axes(b, ylabel="年等效成本／(万元/a)")
    style.legend(b, columns=2)
    panel_caption(a, "(a) 盈亏平衡点", align_with=(b,))
    panel_caption(b, "(b) 持有期情景比较", align_with=(a,))
    result = export_figure(fig, folder / "01-cost-comparison",
                           title="图 1　设备方案的盈亏平衡与年成本比较（示例）", mode=style.mode)
    plt.close(fig)
    return result


def draw_risk(style, folder):
    rng = np.random.default_rng(2026)
    n = 2000
    demand, wages, fees = rng.standard_normal((3, n))
    base = 32 + 13*demand - 5*wages - 7*fees
    alternative = 26 + 10*demand - 4*wages - 3*fees

    fig = plt.figure(figsize=(180/25.4, 124/25.4))
    gs = fig.add_gridspec(2, 2, left=.103, right=.968, top=.826, bottom=.205,
                         width_ratios=(1.18, 1), wspace=.61, hspace=.88)
    a = fig.add_subplot(gs[0, 0])
    b = fig.add_subplot(gs[1, 0], sharex=a)
    c = fig.add_subplot(gs[:, 1])
    x = np.linspace(-25, 86, 250)
    a.hist(base, bins=np.linspace(-27, 86, 35), density=True, facecolor=style.tint("navy", .20),
           edgecolor=style.palette["gray"], linewidth=.4, label="方案甲抽样")
    for i, (sample, name) in enumerate(((base, "方案甲拟合"), (alternative, "方案乙拟合"))):
        mean, sigma = sample.mean(), sample.std(ddof=1)
        density = np.exp(-.5*((x-mean)/sigma)**2) / (sigma * np.sqrt(2*np.pi))
        style.line(a, x, density, name, series=i, markers=False)
        percentile = 100*np.arange(1, n+1)/n
        style.line(b, np.sort(sample), percentile, name[:3], series=i, markers=False)
    a.set(ylim=(0, .040), yticks=[0, .01, .02, .03,.04])
    style.axes(a, r"净现值 $NPV$／万元", "概率密度")
    style.legend(a, columns=2, fontsize=7.2)

    b.axhline(5, color=style.palette["oxide"], linestyle=":", linewidth=.7)
    q = float(np.quantile(base, .05))
    b.scatter(q, 5, marker="D", s=21, facecolor="white", edgecolor=style.palette["oxide"], zorder=4)
    b.annotate(f"方案甲 5% 分位 {q:.1f} 万元", (q, 5), (25, 15), fontsize=7.15,
               arrowprops=dict(arrowstyle="-", color=style.palette["gray"], linewidth=.65))
    b.set(xlim=(-25, 85), ylim=(0, 103), xticks=[-20, 0, 20, 40, 60, 80],
          yticks=[0, 25, 50, 75, 100])
    style.axes(b, r"净现值 $NPV$／万元", "累计概率／%")
    style.legend(b, columns=2)

    variables = [("设备费用", fees), ("用工薪酬", wages), ("业务需求", demand)]
    correlation = [float(np.corrcoef(base, variable)[0, 1]) for _, variable in variables]
    row = np.arange(len(variables))
    for i, value in zip(row, correlation):
        c.barh(i, value, height=.46, **style.bar_style(0 if value >= 0 else 2))
        c.annotate(f"{value:+.3f}", (value, i), xytext=(5 if value >= 0 else -5, 0),
                   textcoords="offset points", ha="left" if value >= 0 else "right",
                   va="center", fontsize=7.5)
    c.axvline(0, color=style.palette["ink"], linewidth=.72)
    c.set(xlim=(-.76, 1.14), ylim=(-.55, 2.55), yticks=row, xticks=[-.5, 0, .5, 1])
    c.set_yticklabels([name for name, _ in variables])
    style.axes(c, r"与方案甲净现值的 Pearson 相关系数 $r$", grid="x")

    panel_caption(a, "(a) 净现值分布")
    panel_caption(b, "(b) 经验累计概率", align_with=(c,))
    panel_caption(c, "(c) 风险因子相关性", align_with=(b,))
    result = export_figure(fig, folder / "02-risk-simulation",
                           title="图 2　净现值模拟分布与风险因子相关性（示例）", mode=style.mode)
    plt.close(fig)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("demo-figures"))
    parser.add_argument("--mode", choices=("both", "color", "grayscale"), default="both")
    parser.add_argument("--cjk-font", type=Path)
    parser.add_argument("--latin-font", type=Path)
    parser.add_argument("--cjk-index", type=int)
    parser.add_argument("--latin-index", type=int)
    args = parser.parse_args()
    modes = ("color", "grayscale") if args.mode == "both" else (args.mode,)
    for mode in modes:
        with publication_style(mode=mode, cjk_font=args.cjk_font, latin_font=args.latin_font,
                               cjk_index=args.cjk_index, latin_index=args.latin_index) as style:
            folder = args.output_dir / mode
            for render in (draw_costs, draw_risk):
                for path in render(style, folder):
                    print(path)


if __name__ == "__main__":
    main()
