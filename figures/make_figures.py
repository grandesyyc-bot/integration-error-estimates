"""Figures for the paper: three proof sketches and two data plots.

Written by Claude (AI assistant, Anthropic) for a project by Alex Yang.

The data plots read the output files of the C++ programs in ../results/,
so the figures always show what the programs printed. The PNG files are
written next to this script.

Usage (needs Python 3 with matplotlib, numpy and Pillow):
    python figures/make_figures.py
"""
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, os.pardir, "results")
OUT = HERE

# ---- chart tokens (light surface)
INK = "#191919"
INK2 = "#666666"
GRID = "#e7e7e7"
AXIS = "#c2c2c2"
BLUE, ORANGE, AQUA, YELLOW = "#257de0", "#f47230", "#00b894", "#f2a600"
# colour follows the method in every plot
COLOR = {"Simpson": BLUE, "trapezoid": ORANGE, "left": AQUA, "right": YELLOW}
MARK = {"Simpson": "o", "trapezoid": "s", "left": "<", "right": ">"}
NAME = {"Simpson": "Simpson", "trapezoid": "trapezoid",
        "left": "left Riemann", "right": "right Riemann"}

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "mathtext.fontset": "stix",
    "axes.edgecolor": AXIS,
    "axes.linewidth": 0.8,
    "axes.labelcolor": INK2,
    "xtick.color": INK2,
    "ytick.color": INK2,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "savefig.dpi": 300,
    "figure.dpi": 150,
})


def save(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path, facecolor="white", bbox_inches="tight", pad_inches=0.04)
    plt.close(fig)
    # plain RGB on white, without an alpha channel: every Word version shows it the same way
    img = Image.open(path)
    flat = Image.new("RGB", img.size, "white")
    flat.paste(img, mask=img.split()[3] if img.mode == "RGBA" else None)
    flat.save(path, dpi=(300, 300), optimize=True)
    print("wrote", path, flat.size)


# ====================================================================== sketches
def bare(ax, x0, x1, y1):
    """An x-axis only, no frame."""
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_position(("data", 0))
    ax.spines["bottom"].set_color(INK)
    ax.spines["bottom"].set_linewidth(0.9)
    ax.set_yticks([])
    ax.set_xlim(x0, x1)
    ax.set_ylim(-0.02 * y1, y1)
    ax.tick_params(axis="x", length=3, color=INK, labelcolor=INK, labelsize=11, pad=3)


def span(ax, xa, xb, y, text, dy=0.035):
    """A double-headed arrow from xa to xb at height y with a label above it."""
    ax.add_patch(FancyArrowPatch((xa, y), (xb, y), arrowstyle="<->", mutation_scale=7,
                                 lw=0.8, color=INK, shrinkA=0, shrinkB=0))
    ax.text((xa + xb) / 2, y + dy, text, ha="center", va="bottom", fontsize=11, color=INK)


def g(x):                      # an increasing, concave-up curve for Figures 1 and 2
    return 0.42 + 0.18 * x + 0.62 * x * x


def fig_riemann():
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.55))
    xi, xj, t = 0.22, 1.02, 0.5
    xs = np.linspace(0.05, 1.2, 300)
    for ax, side in zip(axes, ("left", "right")):
        bare(ax, 0.0, 1.27, 1.62)
        if side == "left":
            a, b, top = xi, xi + t, g(xi)
            ticks = [xi, xi + t, xj]
            labels = [r"$x_i$", r"$x_i+t$", r"$x_{i+1}$"]
        else:
            a, b, top = xj - t, xj, g(xj)
            ticks = [xi, xj - t, xj]
            labels = [r"$x_i$", r"$x_{i+1}-t$", r"$x_{i+1}$"]
        xx = np.linspace(a, b, 100)
        # the rectangle of the rule (blue) and the error region (orange wash)
        ax.fill_between([a, b], 0, top, color=BLUE, alpha=0.10, lw=0)
        ax.plot([a, a, b, b], [0, top, top, 0], color=BLUE, lw=1.6, solid_joinstyle="round")
        ax.fill_between(xx, g(xx), top, color=ORANGE, alpha=0.38, lw=0)
        ax.plot(xs, g(xs), color=INK, lw=1.8, solid_capstyle="round")
        # the ends of the whole subinterval
        for xv in (xi, xj):
            ax.plot([xv, xv], [0, g(xv)], color=INK2, lw=0.7)
        ax.set_xticks(ticks)
        ax.set_xticklabels(labels)
        span(ax, a, b, 0.075, r"$t$", dy=0.02)
        if side == "left":
            ax.annotate(r"$|\Delta_L(t)|$", xy=(a + 0.72 * t, top + 0.11), xytext=(0.30, 1.18),
                        fontsize=11, color=INK, ha="center",
                        arrowprops=dict(arrowstyle="-", lw=0.7, color=INK2, shrinkA=1, shrinkB=1))
            ax.text(0.03, 1.55, "(a)", fontsize=9, color=INK2, va="top")
            ax.text(a + t / 2, 0.325, r"area $t\,f(x_i)$", fontsize=10, color=INK, ha="center")
            ax.text(1.16, g(1.16) - 0.02, r"$f$", fontsize=11, color=INK, ha="left", va="top")
        else:
            ax.annotate(r"$\Delta_R(t)$", xy=(a + 0.25 * t, top - 0.17), xytext=(0.30, 1.42),
                        fontsize=11, color=INK, ha="center",
                        arrowprops=dict(arrowstyle="-", lw=0.7, color=INK2, shrinkA=1, shrinkB=1))
            ax.text(0.03, 1.55, "(b)", fontsize=9, color=INK2, va="top")
            ax.text(a + t / 2, 0.325, r"area $t\,f(x_{i+1})$", fontsize=10, color=INK, ha="center")
            ax.text(1.16, g(1.16) - 0.02, r"$f$", fontsize=11, color=INK, ha="left", va="top")
    fig.subplots_adjust(wspace=0.12)
    save(fig, "fig1_riemann.png")


def fig_trapezoid():
    fig, ax = plt.subplots(figsize=(3.9, 2.6))
    xi, xj = 0.18, 1.10
    xm, t = (xi + xj) / 2, 0.30
    a, b = xm - t, xm + t
    xs = np.linspace(0.04, 1.2, 300)
    bare(ax, 0.0, 1.30, 1.62)
    xx = np.linspace(a, b, 100)
    chord = g(a) + (g(b) - g(a)) * (xx - a) / (b - a)
    ax.fill_between(xx, 0, chord, color=BLUE, alpha=0.10, lw=0)
    ax.fill_between(xx, g(xx), chord, color=ORANGE, alpha=0.42, lw=0)
    ax.plot([a, a, b, b], [0, g(a), g(b), 0], color=BLUE, lw=1.6, solid_joinstyle="round")
    ax.plot(xs, g(xs), color=INK, lw=1.8, solid_capstyle="round")
    for xv in (xi, xj):
        ax.plot([xv, xv], [0, g(xv)], color=INK2, lw=0.7)
    ax.plot([xm, xm], [0, g(xm)], color=INK2, lw=0.7, dashes=(3, 2))
    ax.set_xticks([xi, a, xm, b, xj])
    ax.set_xticklabels([r"$x_i$", r"$\bar{x}_i-t$", r"$\bar{x}_i$", r"$\bar{x}_i+t$", r"$x_{i+1}$"])
    ax.tick_params(axis="x", labelsize=10)
    span(ax, a, xm, 0.13, r"$t$")
    span(ax, xm, b, 0.13, r"$t$")
    ax.annotate(r"$\Delta_T(t)$", xy=(xm + 0.02, (g(xm) + (g(a) + g(b)) / 2) / 2 + 0.005),
                xytext=(0.30, 1.22), fontsize=11, color=INK, ha="center",
                arrowprops=dict(arrowstyle="-", lw=0.7, color=INK2, shrinkA=1, shrinkB=1))
    ax.text(1.21, g(1.2) - 0.03, r"$f$", fontsize=11, color=INK, ha="left", va="top")
    save(fig, "fig2_trapezoid.png")


def s(x):                      # a curve that a parabola visibly misses, for Figure 3
    return 0.40 + 0.95 * np.exp(-7.5 * (x - 0.50) ** 2) + 0.30 * x


def fig_simpson():
    fig, ax = plt.subplots(figsize=(3.9, 2.6))
    xc, h, t = 0.66, 0.50, 0.36
    a, b = xc - t, xc + t
    xs = np.linspace(0.05, 1.27, 400)
    bare(ax, 0.0, 1.36, 1.72)
    # the parabola through the three points
    X = np.array([a, xc, b])
    coef = np.polyfit(X, s(X), 2)
    xx = np.linspace(a, b, 150)
    par = np.polyval(coef, xx)
    ax.fill_between(xx, 0, par, color=BLUE, alpha=0.10, lw=0)
    ax.fill_between(xx, s(xx), par, color=ORANGE, alpha=0.45, lw=0)
    ax.plot(xx, par, color=BLUE, lw=1.6)
    ax.plot([a, a], [0, s(a)], color=BLUE, lw=1.6)
    ax.plot([b, b], [0, s(b)], color=BLUE, lw=1.6)
    ax.plot(xs, s(xs), color=INK, lw=1.8, solid_capstyle="round")
    ax.plot([xc, xc], [0, s(xc)], color=INK2, lw=0.7, dashes=(3, 2))
    for xv in (xc - h, xc + h):
        ax.plot([xv, xv], [0, s(xv)], color=INK2, lw=0.7)
    ax.plot(X, s(X), "o", ms=5.2, mfc=BLUE, mec="white", mew=1.2, zorder=5)
    ax.set_xticks([xc - h, a, xc, b, xc + h])
    ax.set_xticklabels([r"$x_{i-1}$", r"$x_i-t$", r"$x_i$", r"$x_i+t$", r"$x_{i+1}$"])
    ax.tick_params(axis="x", labelsize=10)
    span(ax, a, xc, 0.13, r"$t$")
    span(ax, xc, b, 0.13, r"$t$")
    ax.text(1.28, s(1.27) + 0.02, r"$f$", fontsize=11, color=INK, ha="left", va="center")
    ax.annotate("parabola through\nthe three points", xy=(xc + 0.62 * t, np.polyval(coef, xc + 0.62 * t)),
                xytext=(1.12, 1.56), fontsize=8, color=INK, ha="center", va="center",
                arrowprops=dict(arrowstyle="-", lw=0.7, color=INK2, shrinkA=2, shrinkB=1))
    save(fig, "fig3_simpson.png")


# ====================================================================== data
def read_table(path, title=None):
    """Rows of numbers from a program output file. If title is given, only the
    table that starts with that line is read."""
    rows, on = [], title is None
    for line in open(path, encoding="utf-8"):
        line = line.rstrip("\n")
        if title is not None:
            if line.startswith(title):
                on = True
                continue
            if on and (line.startswith("Ratios") or line.startswith("Scaled")):
                break
        if on and re.match(r"^\s*\d+\s+[-+0-9.e]+\s", line):
            rows.append([float(v) for v in line.split()])
    return np.array(rows)


def style_loglog(ax):
    ax.set_xscale("log", base=2)
    ax.set_yscale("log")
    ax.grid(True, which="major", color=GRID, lw=0.6)
    ax.grid(False, which="minor")
    ax.set_axisbelow(True)
    ax.tick_params(which="both", length=0)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.minorticks_off()


def series(ax, n, err, key, label=True, ms=5.4):
    ax.plot(n, np.abs(err), color=COLOR[key], lw=1.6, marker=MARK[key], ms=ms,
            mfc=COLOR[key], mec="white", mew=0.9, label=NAME[key] if label else None,
            solid_capstyle="round", solid_joinstyle="round", zorder=3)


def fig_convergence():
    d = read_table(os.path.join(RESULTS, "error_test_output.txt"), "Errors")
    n = d[:, 0]
    cols = {"left": d[:, 1], "right": d[:, 2], "trapezoid": d[:, 3], "Simpson": d[:, 4]}
    fig, ax = plt.subplots(figsize=(5.4, 3.5))
    style_loglog(ax)
    # predicted leading terms (Theorem 5), drawn as thin dashed lines behind the points
    nn = np.array([n[0] / 1.25, n[-1] * 1.25])
    for c, p in ((10.0, 1), (17.0 / 3, 2), (8.0 / 3, 4)):
        ax.plot(nn, c / nn ** p, color=INK2, lw=0.8, dashes=(4, 3), zorder=1)
    for key in ("right", "left", "trapezoid", "Simpson"):
        series(ax, n, cols[key], key)
    ax.set_xticks(n)
    ax.set_xticklabels(["%d" % v for v in n])
    ax.set_xlim(n[0] / 1.35, n[-1] * 5.2)
    ax.set_ylim(3e-13, 2e1)
    ax.set_xlabel("number of subintervals $n$")
    ax.set_ylabel("|error|")
    # direct labels at the right end (text in ink, never in the series colour)
    ax.text(n[-1] * 1.22, abs(cols["left"][-1]), "left and right Riemann\nslope $-1$",
            va="center", ha="left", fontsize=8, color=INK, linespacing=1.25)
    ax.text(n[-1] * 1.22, abs(cols["trapezoid"][-1]), "trapezoid\nslope $-2$",
            va="center", ha="left", fontsize=8, color=INK, linespacing=1.25)
    ax.text(n[-1] * 1.22, abs(cols["Simpson"][-1]), "Simpson\nslope $-4$",
            va="center", ha="left", fontsize=8, color=INK, linespacing=1.25)
    h, l = ax.get_legend_handles_labels()
    order = [l.index(NAME[k]) for k in ("left", "right", "trapezoid", "Simpson")]
    ax.legend([h[i] for i in order], [l[i] for i in order], loc="lower left", frameon=False,
              fontsize=8, labelcolor=INK, handlelength=2.2, borderaxespad=0.6)
    save(fig, "fig4_convergence.png")


def fig_precision():
    files = {"float": "precision_output_float.txt", "double": "precision_output_double.txt"}
    spacing = {"float": 2.0 ** -21, "double": 2.0 ** -50}
    fig, axes = plt.subplots(1, 2, figsize=(6.5, 3.55), sharey=True)
    for ax, typ in zip(axes, ("float", "double")):
        d = read_table(os.path.join(RESULTS, files[typ]))
        n = d[:, 0]
        cols = {"left": d[:, 1], "right": d[:, 2], "trapezoid": d[:, 3], "Simpson": d[:, 4]}
        style_loglog(ax)
        nn = np.array([n[0], n[-1]])
        for c, p in ((10.0, 1), (17.0 / 3, 2), (8.0 / 3, 4)):
            ax.plot(nn, c / nn ** p, color=INK2, lw=0.8, dashes=(4, 3), zorder=1)
        # the spacing of the number type near 6: errors cannot be resolved below it
        ax.axhline(spacing[typ], color=INK, lw=0.8, zorder=2)
        for key in ("right", "left", "trapezoid", "Simpson"):
            series(ax, n, cols[key], key, label=(typ == "float"), ms=4.3)
        ticks = [2 ** k for k in (4, 8, 12, 16, 20, 24)]
        ax.set_xticks(ticks)
        ax.set_xticklabels(["$2^{%d}$" % k for k in (4, 8, 12, 16, 20, 24)])
        ax.set_xlim(1.5, 2 ** 24.7)
        ax.set_ylim(2e-19, 3e1)
        ax.set_yticks([10.0 ** k for k in range(-18, 2, 3)])
        ax.set_xlabel("number of subintervals $n$")
        ax.set_title("%s (%d bits)" % (typ, 32 if typ == "float" else 64), fontsize=9,
                     color=INK, loc="left", pad=6)
    axes[0].set_ylabel("|error|")
    axes[0].annotate("spacing of float\nnear 6: $4.8\\times10^{-7}$", xy=(2 ** 3.2, spacing["float"]),
                     xytext=(2 ** 1.6, 1.5e-13), fontsize=7.6, color=INK, va="top", ha="left",
                     linespacing=1.25,
                     arrowprops=dict(arrowstyle="-", lw=0.6, color=INK2, shrinkA=2, shrinkB=0,
                                     relpos=(0.2, 1.0)))
    axes[1].text(2 ** 1.6, spacing["double"] / 2.2, "spacing of double\nnear 6: $8.9\\times10^{-16}$",
                 fontsize=7.6, color=INK, va="top", ha="left", linespacing=1.25)
    # direct labels
    axes[1].text(2 ** 17.3, 3.2e-4, "left, right\nRiemann", fontsize=7.6, color=INK, ha="left",
                 va="bottom", linespacing=1.2)
    axes[1].text(2 ** 14.2, 6.0e-8, "trapezoid", fontsize=7.6, color=INK, ha="left", va="bottom")
    axes[1].text(2 ** 6.6, 1.2e-11, "Simpson", fontsize=7.6, color=INK, ha="right", va="center")
    h, l = axes[0].get_legend_handles_labels()
    order = [l.index(NAME[k]) for k in ("left", "right", "trapezoid", "Simpson")]
    fig.legend([h[i] for i in order], [l[i] for i in order], loc="lower center", ncol=4,
               frameon=False, fontsize=8, labelcolor=INK, handlelength=2.2,
               bbox_to_anchor=(0.5, -0.085), columnspacing=1.8)
    fig.subplots_adjust(wspace=0.07)
    save(fig, "fig5_precision.png")


if __name__ == "__main__":
    fig_riemann()
    fig_trapezoid()
    fig_simpson()
    fig_convergence()
    fig_precision()
