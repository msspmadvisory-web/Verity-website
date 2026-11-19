"""Diagrams drawn with matplotlib in the MSS palette."""
import datetime as dt
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.patches import FancyBboxPatch, Polygon, FancyArrowPatch, Rectangle

plt.rcParams["font.family"] = "Carlito"
NAVY = "#1F3864"
BLUE = "#1F4E79"
LIGHT = "#E3ECF5"
GOLD = "#B8860B"
GREY = "#5B6573"
TINT = "#F2F5F9"
RED = "#B03A2E"


def _box(ax, x, y, w, h, fc="white", ec=NAVY, lw=1.2, r=0.02):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw))


def _arrow(ax, x1, y1, x2, y2, color=GREY, lw=1.2, style="-|>"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=10, color=color, lw=lw))


def _diamond(ax, cx, cy, s, fc=GOLD, ec=GOLD):
    ax.add_patch(Polygon([(cx - s, cy), (cx, cy + s), (cx + s, cy), (cx, cy - s)], closed=True, fc=fc, ec=ec, lw=1))


# ---------------------------------------------------------------- roadmap (Gantt)
def roadmap(path, rows, milestones, blackouts, start, end, title, subtitle, rel_start=None):
    """rows: [(label, start, end, kind)] kind: phase|work ; milestones: [(label, date, row_index, key)]"""
    fig, ax = plt.subplots(figsize=(13, 0.42 * len(rows) + 2.2), dpi=170)
    n = len(rows)
    for (a, b) in blackouts:
        ax.axvspan(a, b, color="#F4E3E1", zorder=0, lw=0)
    for i, (lab, a, b, kind) in enumerate(rows):
        y = n - 1 - i
        if kind == "phase":
            ax.barh(y, (b - a).days, left=a, height=0.62, color=NAVY, zorder=2)
        else:
            ax.barh(y, (b - a).days, left=a, height=0.46, color=LIGHT, edgecolor=BLUE, lw=0.8, zorder=2)
    ax.set_yticks(range(n))
    ax.set_yticklabels([r[0] for r in rows][::-1], fontsize=9.5)
    for t, r in zip(ax.get_yticklabels(), rows[::-1]):
        if r[3] == "phase":
            t.set_fontweight("bold"); t.set_color(NAVY)
    for lab, d, ri, key in milestones:
        y = n - 1 - ri
        ax.plot([d], [y], marker="D", ms=9 if key else 7, color=RED if key else GOLD, zorder=4, mec="white", mew=0.8)
        ax.text(d, y + 0.42, lab, ha="center", va="bottom", fontsize=8.5, color=RED if key else "#5a4300", fontweight="bold" if key else "normal", zorder=5)
    ax.set_xlim(start, end)
    ax.set_ylim(-0.8, n - 0.2)
    ax.xaxis.set_major_locator(mdates.MonthLocator())
    if rel_start is None:
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%b\n%Y"))
    else:
        import matplotlib.ticker as mt
        def _f(x, pos):
            dd = mdates.num2date(x).date()
            m = (dd.year - rel_start.year) * 12 + dd.month - rel_start.month + 1
            return f"Month\n{m}" if m >= 1 else ""
        ax.xaxis.set_major_formatter(mt.FuncFormatter(_f))
    ax.tick_params(axis="x", labelsize=8.5, colors=GREY)
    ax.grid(axis="x", color="#DDE3EA", lw=0.6, zorder=1)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#A6B3C2")
    ax.tick_params(axis="y", length=0)
    fig.suptitle(title, x=0.01, ha="left", fontsize=15, fontweight="bold", color=NAVY, y=0.995)
    ax.set_title(subtitle, loc="left", fontsize=9.5, color=GREY, pad=14)
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- SDLC
def sdlc(path, stages, title, subtitle, loop_from, loop_to, loop_label, bottom_note):
    """stages: [(name, line1, line2, gate_label_or_None, pmo_phase)]"""
    n = len(stages)
    fig, ax = plt.subplots(figsize=(14, 5.4), dpi=170)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 40)
    ax.axis("off")
    gap = 1.4
    w = (100 - 2 - gap * (n - 1)) / n
    xs = [1 + i * (w + gap) for i in range(n)]
    y0, h = 17, 14
    for i, (nm, l1, l2, gate, ph) in enumerate(stages):
        x = xs[i]
        ax.add_patch(Polygon([(x, y0), (x + w - 1.2, y0), (x + w, y0 + h / 2), (x + w - 1.2, y0 + h), (x, y0 + h), (x + 1.2 if i else x, y0 + h / 2)],
                             closed=True, fc=NAVY if i in (0, n - 1) else BLUE, ec="white", lw=1.5))
        ax.text(x + w / 2, y0 + h - 2.6, f"{i+1}", ha="center", va="center", color="#C9D8E8", fontsize=11, fontweight="bold")
        ax.text(x + w / 2, y0 + h - 5.4, nm, ha="center", va="center", color="white", fontsize=9.6, fontweight="bold")
        ax.text(x + w / 2, y0 + 4.6, l1, ha="center", va="center", color="#E3ECF5", fontsize=7.4)
        ax.text(x + w / 2, y0 + 2.4, l2, ha="center", va="center", color="#E3ECF5", fontsize=7.4)
        ax.text(x + w / 2, y0 + h + 1.6, ph, ha="center", va="bottom", color=GREY, fontsize=8)
        if gate:
            gx = x + w + gap / 2 if i < n - 1 else x + w - 1
            _diamond(ax, gx - (0 if i < n - 1 else 0), y0 - 2.4, 1.1)
            ax.text(gx, y0 - 4.4, gate, ha="center", va="top", fontsize=8, color="#5a4300", fontweight="bold")
    # iteration loop
    a = xs[loop_from] + w / 2
    b = xs[loop_to] + w / 2
    ax.add_patch(FancyArrowPatch((b, y0 - 9), (a, y0 - 9), arrowstyle="-|>", mutation_scale=12, color=GOLD, lw=1.6,
                                 connectionstyle="arc3,rad=0.0"))
    ax.plot([b, b], [y0 - 1, y0 - 9], color=GOLD, lw=1.6)
    ax.plot([a, a], [y0 - 9, y0 - 1.2], color=GOLD, lw=1.6)
    _arrow(ax, a, y0 - 3, a, y0 - 0.4, color=GOLD, lw=1.6)
    ax.text((a + b) / 2, y0 - 10.2, loop_label, ha="center", va="top", fontsize=8.5, color="#5a4300", fontweight="bold")
    ax.text(1, 1.2, bottom_note, ha="left", va="bottom", fontsize=8.5, color=GREY)
    ax.text(1, 39.5, title, ha="left", va="top", fontsize=15, fontweight="bold", color=NAVY)
    ax.text(1, 36.6, subtitle, ha="left", va="top", fontsize=9.5, color=GREY)
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- lifecycle management
def lifecycle(path, title, subtitle, intake, phases, gates, cadence, hitl, footer):
    """phases: [(name, l1, l2, l3)] ; gates: [(code, owner)] ; cadence: str ; hitl: [steps]"""
    fig, ax = plt.subplots(figsize=(14, 8.2), dpi=170)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 60)
    ax.axis("off")
    ax.text(1, 59.5, title, ha="left", va="top", fontsize=15, fontweight="bold", color=NAVY)
    ax.text(1, 56.8, subtitle, ha="left", va="top", fontsize=9.5, color=GREY)
    # intake
    _box(ax, 1, 33, 12.5, 16, fc=GOLD, ec=GOLD, r=0.6)
    ax.text(7.25, 46.5, "0  Intake", ha="center", va="center", color="white", fontsize=11, fontweight="bold")
    for k, ln in enumerate(intake):
        ax.text(7.25, 43.2 - 2.6 * k, ln, ha="center", va="center", color="white", fontsize=8.3)
    # phases
    n = len(phases)
    x0, gap = 16, 1.6
    w = (99 - x0 - gap * (n - 1)) / n
    for i, (nm, *lines) in enumerate(phases):
        x = x0 + i * (w + gap)
        _box(ax, x, 33, w, 16, fc=NAVY, ec=NAVY, r=0.6)
        ax.text(x + w / 2, 46.5, nm, ha="center", va="center", color="white", fontsize=10.5, fontweight="bold")
        for k, ln in enumerate(lines):
            ax.text(x + w / 2, 43.2 - 2.6 * k, ln, ha="center", va="center", color="#E3ECF5", fontsize=8.3)
        code, owner = gates[i]
        _diamond(ax, x + w / 2, 30, 1.4)
        ax.plot([x + w / 2, x + w / 2], [33, 31.4], color=GOLD, lw=1.2)
        ax.text(x + w / 2, 27.6, code, ha="center", va="top", fontsize=9, color="#5a4300", fontweight="bold")
        ax.text(x + w / 2, 25.4, owner, ha="center", va="top", fontsize=8, color=GREY)
        if i < n - 1:
            _arrow(ax, x + w + 0.1, 41, x + w + gap - 0.1, 41, color=GREY)
    _arrow(ax, 13.6, 41, 15.9, 41, color=GREY)
    # repeat loop for operate phase (index 3)
    xo = x0 + 3 * (w + gap)
    ax.add_patch(FancyArrowPatch((xo + w - 1.5, 49.2), (xo + 1.5, 49.2), connectionstyle="arc3,rad=0.45", arrowstyle="-|>",
                                 mutation_scale=10, color=GOLD, lw=1.4))
    ax.text(xo + w / 2, 53.2, "repeats on the SOW cadence", ha="center", va="bottom", fontsize=8, color="#5a4300")
    # governance band
    _box(ax, 16, 18, 83, 4.6, fc=TINT, ec="#A6B3C2", lw=0.8, r=0.4)
    ax.text(57.5, 20.3, cadence, ha="center", va="center", fontsize=8.8, color=NAVY)
    # HITL loop
    ax.text(1, 14.6, "Every AI-assisted output (local model, inside the client boundary):", ha="left", va="center", fontsize=9.5, color=NAVY, fontweight="bold")
    m = len(hitl)
    hw = (98 - 1 - 1.8 * (m - 1)) / m
    for i, s in enumerate(hitl):
        x = 1 + i * (hw + 1.8)
        _box(ax, x, 5.4, hw, 7, fc="white", ec=BLUE, lw=1.1, r=0.5)
        ax.text(x + hw / 2, 9.9, f"{i+1}  {s[0]}", ha="center", va="center", fontsize=9.5, color=NAVY, fontweight="bold")
        ax.text(x + hw / 2, 7.3, s[1], ha="center", va="center", fontsize=8, color=GREY)
        if i < m - 1:
            _arrow(ax, x + hw + 0.1, 8.9, x + hw + 1.7, 8.9, color=GREY)
    ax.text(1, 1.6, footer, ha="left", va="center", fontsize=8.3, color=GREY)
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
