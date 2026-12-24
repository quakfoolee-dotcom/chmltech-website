"""Drawing helpers for schematics (from trackb_schematics.py, without its figures). V1 (Dec 23 2026)."""
import sys, os, numpy as np
from style import *
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon, FancyArrowPatch, Arc
plt.rcParams["axes.axisbelow"] = True
PALE, PALEO, PALEG, INK = "#EAF2F9", "#FCEFE6", "#EEF6E2", "#33415C"

def canvas(w, h):                                          # drawing area in tenths of an inch
    fig = plt.figure(figsize=(w, h)); a = fig.add_axes([0, 0, 1, 1]); a.set_xlim(0, w * 10); a.set_ylim(0, h * 10); a.axis("off"); a.set_aspect("equal"); return fig, a
def box(a, x, y, w, h, head="", body="", fc=PALE, ec=BLUE, hs=10.5, bs=9.5, lw=1.3):
    a.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=.9", fc=fc, ec=ec, lw=lw))
    if head and body: a.text(x + w / 2, y + h - 1.6, head, ha="center", va="top", color=NAVY, fontsize=hs, fontweight="600"); a.text(x + w / 2, y + h - 4.2 - 1.75 * head.count("\n"), body, ha="center", va="top", color=INK, fontsize=bs, linespacing=1.3)
    elif head: a.text(x + w / 2, y + h / 2, head, ha="center", va="center", color=NAVY, fontsize=hs, fontweight="600", linespacing=1.3)
def arrow(a, p, q, c=NAVY, lw=1.6, rad=0, ls="-", st="-|>"): a.add_patch(FancyArrowPatch(p, q, arrowstyle=st, mutation_scale=12, color=c, lw=lw, ls=ls, connectionstyle=f"arc3,rad={rad}", shrinkA=0, shrinkB=0))
def txt(a, x, y, s, c=INK, fs=9.5, ha="center", va="center", **k): return a.text(x, y, s, color=c, fontsize=fs, ha=ha, va=va, linespacing=1.3, **k)
def head(a, x, y, s, ha="center", fs=11): txt(a, x, y, s, NAVY, fs, ha, fontweight="600")

