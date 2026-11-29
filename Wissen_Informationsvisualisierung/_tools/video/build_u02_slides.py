#!/usr/bin/env python3
"""Baut die Folien der Prüfungsvorleistung U02 (Variante A) im Stil der Vorlesung.

Ausgabe: _build/u02/figs/*.png, _build/u02/U02_Vorleistung.pptx
Aufruf:  _build/venv/bin/python Wissen_Informationsvisualisierung/_tools/video/build_u02_slides.py
"""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

ROOT = Path(__file__).resolve().parents[3]
BUILD = ROOT / "_build" / "u02"
FIGS = BUILD / "figs"
ASSETS = BUILD / "assets"
OUT_PPTX = BUILD / "U02_Vorleistung.pptx"
DELIVER = ROOT / "Prüfungsvorleistung" / "U02_Video"

PDF_GESAMT = ROOT / "00_Materialien" / "Informationsvisualisierung_Gesamt_Kapitel_00-08.pdf"

BLUE = RGBColor(0x00, 0x69, 0xB3)
DARK = RGBColor(0x1A, 0x1A, 0x1A)
GRAY = RGBColor(0x5A, 0x67, 0x72)
LIGHT = RGBColor(0xE9, 0xF0, 0xF7)
FONT = "Arial"

SW, SH = 13.333, 7.5


# --------------------------------------------------------------------------- assets
def ensure_assets() -> None:
    """JLU-Logo und Uni-Zeile aus den Vorlesungsfolien ausschneiden (einmalig)."""
    ASSETS.mkdir(parents=True, exist_ok=True)
    logo, line = ASSETS / "logo_jlu.png", ASSETS / "uni_line.png"
    if logo.exists() and line.exists():
        return
    tmp = ASSETS / "raw"
    tmp.mkdir(exist_ok=True)
    subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-r", "300", "-png", str(PDF_GESAMT), str(tmp / "p1")], check=True)
    subprocess.run(["pdftoppm", "-f", "4", "-l", "4", "-r", "300", "-png", str(PDF_GESAMT), str(tmp / "p4")], check=True)

    im = Image.open(tmp / "p1-001.png").convert("RGB")
    w, h = im.size
    region = im.crop((int(w * 0.78), 0, w, int(h * 0.26)))
    px = region.load()
    import numpy as np
    mask = np.zeros((region.height, region.width), dtype=bool)
    for y in range(region.height):
        for x in range(region.width):
            r, g, b = px[x, y]
            mask[y, x] = b > 120 and b - r > 40
    # nur den rechteckigen Logo-Block nehmen, nicht die Zierstreifen am Seitenrand:
    # Zusammenhangskomponente von einem blauen Pixel mitten im Logo aus
    ink = ~np.all(np.array(region) > 246, axis=2)
    seed = np.unravel_index(np.argmax(mask), mask.shape)
    from collections import deque
    seen = np.zeros_like(ink)
    q = deque([seed])
    seen[seed] = True
    xs, ys = [], []
    while q:
        y, x = q.popleft()
        xs.append(x)
        ys.append(y)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < ink.shape[0] and 0 <= nx < ink.shape[1] and ink[ny, nx] and not seen[ny, nx]:
                seen[ny, nx] = True
                q.append((ny, nx))
    x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
    # Zierstreifen unter dem Logo abschneiden: Zeilen/Spalten mit zu wenig Blau
    band = mask[y0:y1 + 1, x0:x1 + 1]
    rows = band.sum(axis=1)
    keep = np.where(rows > 0.5 * band.shape[1])[0]
    y0, y1 = y0 + int(keep.min()), y0 + int(keep.max())
    cols = mask[y0:y1 + 1, x0:x1 + 1].sum(axis=0)
    keep = np.where(cols > 0.30 * (y1 - y0 + 1))[0]
    x0, x1 = x0 + int(keep.min()), x0 + int(keep.max())
    pad = 3
    box = (max(0, x0 - pad), max(0, y0 - pad), min(region.width, x1 + pad), min(region.height, y1 + pad))
    region.crop(box).save(logo)

    im4 = Image.open(tmp / "p4-004.png").convert("RGB")
    w4, h4 = im4.size
    reg4 = im4.crop((int(w4 * 0.72), 0, w4, int(h4 * 0.12)))
    p4 = reg4.load()
    xs, ys = [], []
    for y in range(reg4.height):
        for x in range(reg4.width):
            if not all(c > 246 for c in p4[x, y]):
                xs.append(x)
                ys.append(y)
    pad = 2
    box = (max(0, min(xs) - pad), max(0, min(ys) - pad), min(reg4.width, max(xs) + pad), min(reg4.height, max(ys) + pad))
    reg4.crop(box).save(line)
    shutil.rmtree(tmp, ignore_errors=True)


# --------------------------------------------------------------------------- figures
def _font() -> str:
    for name in ("Arial", "Helvetica Neue", "Helvetica"):
        try:
            font_manager.findfont(name, fallback_to_default=False)
            return name
        except Exception:
            continue
    return "DejaVu Sans"


def _clean(ax, ticks) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color("#5A6772")
        ax.spines[side].set_linewidth(1.1)
    ax.set_yticks(ticks)
    ax.tick_params(axis="both", length=0, labelsize=11, colors="#5A6772")
    ax.set_xticks([])


GREY_BAR = "#AEB8C2"
MPL_BLUE = "#0069B3"


def fig_a(path: Path) -> None:
    plt.rcParams["font.family"] = _font()
    fig, ax = plt.subplots(figsize=(5.7, 4.1), dpi=220)
    # top kleiner, damit die Beschriftung "Achse 40 – 60" über der Achse Platz hat.
    fig.subplots_adjust(left=0.14, right=0.97, top=0.88, bottom=0.12)
    ax.bar([0.55], [10], width=0.62, bottom=40, color=GREY_BAR, zorder=3)
    ax.bar([1.55], [20], width=0.62, bottom=40, color=GREY_BAR, zorder=3)
    ax.set_xlim(0, 2.35)
    # Unterkante exakt auf 40: sonst beginnt die Achse bei 39,2 und die Balken schweben
    # 0,8 Einheiten über der Grundlinie.
    # Wie im PDF-Entwurf: Achse endet bei 60, nicht bei 62,5.
    ax.set_ylim(40, 60)
    _clean(ax, [40, 45, 50, 55, 60])
    ax.set_ylabel("Einheiten", fontsize=10.5, color="#5A6772", labelpad=2)
    ax.text(0.55, 44.6, "10", ha="center", va="center", color="white", fontsize=14, fontweight="bold")
    ax.text(1.55, 49.2, "20", ha="center", va="center", color="white", fontsize=14, fontweight="bold")
    for x, label in ((0.55, "50"), (1.55, "60")):
        ax.annotate(label, xy=(x, 40), xytext=(0, -13), textcoords="offset points",
                    ha="center", va="top", color="#1A1A1A", fontsize=14, annotation_clip=False)
    ax.text(0.10, 60.4, "Achse 40 bis 60", fontsize=10.5, color="#5A6772", ha="left", va="bottom", clip_on=False)
    fig.savefig(path, transparent=True)
    plt.close(fig)


def fig_b(path: Path) -> None:
    plt.rcParams["font.family"] = _font()
    fig, ax = plt.subplots(figsize=(5.7, 4.1), dpi=220)
    fig.subplots_adjust(left=0.06, right=0.98, top=0.92, bottom=0.14)
    # Grundlinie: ohne sie schweben die Symbole im Panel.
    ax.plot([-0.2, 3.05], [0, 0], color="#5A6772", lw=1.1, solid_capstyle="butt", clip_on=False)
    ax.add_patch(plt.Rectangle((0, 0), 1.0, 1.0, color=GREY_BAR))
    ax.add_patch(plt.Rectangle((1.75, 0), 1.2, 1.2, color=GREY_BAR))
    ax.text(0.5, 0.5, "50", ha="center", va="center", color="white", fontsize=17, fontweight="bold")
    ax.text(2.35, 0.6, "60", ha="center", va="center", color="white", fontsize=17, fontweight="bold")
    ax.text(0.5, -0.16, "Fläche 1,00", ha="center", va="top", color="#5A6772", fontsize=11)
    ax.text(2.35, -0.16, "Fläche 1,44", ha="center", va="top", color="#5A6772", fontsize=11)
    ax.annotate("", xy=(1.75, 1.34), xytext=(2.95, 1.34),
                arrowprops=dict(arrowstyle="<->", color="#5A6772", lw=1))
    ax.text(2.35, 1.45, "1,2 × 1,2", ha="center", va="bottom", color="#5A6772", fontsize=10.5)
    ax.set_xlim(-0.25, 3.25)
    ax.set_ylim(-0.55, 1.75)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(path, transparent=True)
    plt.close(fig)


def fig_c(path: Path) -> None:
    plt.rcParams["font.family"] = _font()
    fig, ax = plt.subplots(figsize=(5.7, 4.1), dpi=220)
    fig.subplots_adjust(left=0.14, right=0.97, top=0.95, bottom=0.12)
    ax.bar([0.55], [50], width=0.62, color=MPL_BLUE, zorder=3)
    ax.bar([1.55], [60], width=0.62, color=MPL_BLUE, zorder=3)
    ax.set_xlim(0, 3.0)
    ax.set_ylim(0, 68)
    _clean(ax, [0, 20, 40, 60])
    ax.set_ylabel("Einheiten", fontsize=10.5, color="#5A6772", labelpad=2)
    for x, label in ((0.55, "50"), (1.55, "60")):
        ax.annotate(label, xy=(x, 0), xytext=(0, -13), textcoords="offset points",
                    ha="center", va="top", color="#1A1A1A", fontsize=14, annotation_clip=False)
    ax.plot([1.24, 2.42], [50, 50], color="#5A6772", lw=1, ls=(0, (4, 3)))
    ax.annotate("", xy=(2.34, 60), xytext=(2.34, 50),
                arrowprops=dict(arrowstyle="<->", color="#0069B3", lw=1.3))
    ax.text(2.44, 57.0, "+10", color="#0069B3", fontsize=13, fontweight="bold", va="center")
    ax.text(2.44, 51.5, "= 20 %", color="#0069B3", fontsize=11, va="center")
    fig.savefig(path, transparent=True)
    plt.close(fig)


def _title_over(ax_ref, ax, text: str, size: float, pad: float) -> None:
    """Setzt den Titel von `ax` auf die Höhe des Titels von `ax_ref`.

    Ein Panel mit `aspect="equal"` wird vertikal kürzer und zentriert; sein Titel sitzt
    dann sichtbar tiefer als bei den Nachbarpanels. Die Symbole bleiben per anchor="S"
    auf der gemeinsamen Grundlinie.
    """
    ref, box = ax_ref.get_position(), ax.get_position()
    ax.set_title(text, fontsize=size, color="#1A1A1A", pad=pad,
                 y=1 + (ref.y1 - box.y1) / box.height)


def fig_ab(path: Path) -> None:
    plt.rcParams["font.family"] = _font()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.1, 3.5), dpi=220, gridspec_kw={"width_ratios": [1, 1.15]})
    # bottom groß genug, sonst schneidet der Bildrand die Wertzahlen unter der Achse ab
    fig.subplots_adjust(left=0.11, right=0.98, top=0.86, bottom=0.16, wspace=0.35)
    ax1.bar([0.55], [10], width=0.62, bottom=40, color=GREY_BAR)
    ax1.bar([1.55], [20], width=0.62, bottom=40, color=GREY_BAR)
    ax1.set_xlim(0, 2.3)
    ax1.set_ylim(40, 60)  # Balken sitzen auf der Grundlinie 40; Achse endet wie im Entwurf bei 60
    _clean(ax1, [40, 50, 60])
    ax1.tick_params(labelsize=9)
    for x, label in ((0.55, "50"), (1.55, "60")):
        ax1.annotate(label, xy=(x, 40), xytext=(0, -11), textcoords="offset points",
                     ha="center", va="top", color="#1A1A1A", fontsize=10, annotation_clip=False)
    ax1.set_title("Fassung A", fontsize=12, color="#1A1A1A", pad=8)

    ax2.add_patch(plt.Rectangle((0, 0), 1.0, 1.0, color=GREY_BAR))
    ax2.add_patch(plt.Rectangle((1.7, 0), 1.2, 1.2, color=GREY_BAR))
    ax2.text(0.5, 0.5, "50", ha="center", va="center", color="white", fontsize=12, fontweight="bold")
    ax2.text(2.3, 0.6, "60", ha="center", va="center", color="white", fontsize=12, fontweight="bold")
    ax2.set_xlim(-0.2, 3.1)
    ax2.set_ylim(0, 1.3)
    ax2.set_aspect("equal")
    ax2.axis("off")
    # Symbole stehen auf derselben Grundlinie wie die Balken von A; ohne das schwebt das
    # Piktogramm mitten im Panel. Der Titel wird danach auf die Höhe von A gesetzt.
    ax2.set_anchor("S")
    ax2.plot([-0.15, 3.05], [0, 0], color="#5A6772", lw=1.1, solid_capstyle="butt", clip_on=False)
    fig.canvas.draw()
    _title_over(ax1, ax2, "Fassung B", 12, 8)
    fig.savefig(path, transparent=True)
    plt.close(fig)


def fig_abc(path: Path) -> None:
    plt.rcParams["font.family"] = _font()
    fig = plt.figure(figsize=(12.1, 4.35), dpi=220)
    fig.subplots_adjust(left=0.055, right=0.985, top=0.90, bottom=0.22, wspace=0.35)
    ax1 = fig.add_subplot(1, 3, 1)
    ax2 = fig.add_subplot(1, 3, 2)
    ax3 = fig.add_subplot(1, 3, 3)

    ax1.bar([0.55], [10], width=0.62, bottom=40, color=GREY_BAR)
    ax1.bar([1.55], [20], width=0.62, bottom=40, color=GREY_BAR)
    ax1.set_xlim(0, 2.3)
    ax1.set_ylim(40, 60)  # Balken sitzen auf der Grundlinie 40; Achse endet wie im Entwurf bei 60
    _clean(ax1, [40, 50, 60])
    for x, label in ((0.55, "50"), (1.55, "60")):
        ax1.annotate(label, xy=(x, 40), xytext=(0, -11), textcoords="offset points",
                     ha="center", va="top", color="#1A1A1A", fontsize=11, annotation_clip=False)
    ax1.set_title("Fassung A · Achse ab 40", fontsize=12.5, color="#1A1A1A", pad=10)

    ax2.add_patch(plt.Rectangle((0, 0), 1.0, 1.0, color=GREY_BAR))
    ax2.add_patch(plt.Rectangle((1.7, 0), 1.2, 1.2, color=GREY_BAR))
    # Ohne Zahlen war im Vergleichspanel nicht erkennbar, welches Symbol zu welchem Wert gehört.
    ax2.text(0.5, 0.5, "50", ha="center", va="center", color="white", fontsize=12, fontweight="bold")
    ax2.text(2.3, 0.6, "60", ha="center", va="center", color="white", fontsize=12, fontweight="bold")
    ax2.set_xlim(-0.2, 3.1)
    ax2.set_ylim(0, 1.3)
    ax2.set_aspect("equal")
    ax2.axis("off")
    ax2.set_anchor("S")
    ax2.plot([-0.15, 3.05], [0, 0], color="#5A6772", lw=1.1, solid_capstyle="butt", clip_on=False)
    fig.canvas.draw()
    _title_over(ax1, ax2, "Fassung B · Fläche × 1,44", 12.5, 10)

    ax3.bar([0.55], [50], width=0.62, color=MPL_BLUE)
    ax3.bar([1.55], [60], width=0.62, color=MPL_BLUE)
    ax3.set_xlim(0, 2.3)
    ax3.set_ylim(0, 68)
    _clean(ax3, [0, 20, 40, 60])
    for x, label in ((0.55, "50"), (1.55, "60")):
        ax3.annotate(label, xy=(x, 0), xytext=(0, -11), textcoords="offset points",
                     ha="center", va="top", color="#1A1A1A", fontsize=11, annotation_clip=False)
    ax3.set_title("Fassung C · Achse ab 0", fontsize=12.5, color="#1A1A1A", pad=10)

    fig.canvas.draw()  # erst danach sind die Boxen der equal-aspect-Panels final
    captions = [("gelesen: 100 %", "richtig: 20 %"), ("gelesen: 44 %", "richtig: 20 %"), ("gelesen: 20 %", "richtig: 20 %")]
    for ax, (read, right) in zip((ax1, ax2, ax3), captions):
        box = ax.get_position()
        # Unter den Balken/Symbolen zentrieren, nicht unter der Achsenbox: die Achse hat
        # rechts Leerraum, dadurch standen die Zahlen sichtbar daneben.
        x0, x1 = ax.get_xlim()
        centre = 1.45 if ax is ax2 else 1.05
        cx = box.x0 + (centre - x0) / (x1 - x0) * (box.x1 - box.x0)
        fig.text(cx, 0.115, read, ha="center", va="center", fontsize=15, color="#0069B3", fontweight="bold")
        fig.text(cx, 0.050, right, ha="center", va="center", fontsize=10.5, color="#5A6772")

    fig.savefig(path, transparent=True)
    plt.close(fig)


# --------------------------------------------------------------------------- pptx helpers
def textbox(slide, x, y, w, h, text, size=18, color=DARK, bold=False, align=PP_ALIGN.LEFT,
            anchor=MSO_ANCHOR.TOP, line_spacing=1.12):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    for i, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        run = p.add_run()
        run.text = line
        run.font.name = FONT
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color
    return box


def rect(slide, x, y, w, h, fill=None, line=None, line_w=0.75):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.shadow.inherit = False
    style = shp._element.find(qn("p:style"))
    if style is not None:
        shp._element.remove(style)
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line
        shp.line.width = Pt(line_w)
    shp.text_frame.text = ""
    return shp


def bullets(slide, x, y, w, h, items, size=15, color=DARK, space=9):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, (head, body) in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.line_spacing = 1.18
        p.space_after = Pt(space)
        pPr = p._p.get_or_add_pPr()
        pPr.set("marL", str(int(Inches(0.28))))
        pPr.set("indent", str(-int(Inches(0.28))))
        buFont = pPr.makeelement(qn("a:buFont"), {"typeface": "Arial"})
        buChar = pPr.makeelement(qn("a:buChar"), {"char": "▪"})
        buClr = pPr.makeelement(qn("a:buClr"), {})
        srgb = buClr.makeelement(qn("a:srgbClr"), {"val": "0069B3"})
        buClr.append(srgb)
        pPr.append(buClr)
        pPr.append(buFont)
        pPr.append(buChar)
        if head:
            r = p.add_run()
            r.text = head + " "
            r.font.name = FONT
            r.font.size = Pt(size)
            r.font.bold = True
            r.font.color.rgb = BLUE
        r = p.add_run()
        r.text = body
        r.font.name = FONT
        r.font.size = Pt(size)
        r.font.color.rgb = color
    return box


def header(slide, title, page):
    textbox(slide, 0.85, 0.52, 11.2, 0.75, title, size=29, color=BLUE, bold=False)
    if (ASSETS / "uni_line.png").exists():
        slide.shapes.add_picture(str(ASSETS / "uni_line.png"), Inches(9.45), Inches(0.30), width=Inches(3.30))
    textbox(slide, 0.85, 6.98, 7.5, 0.25, "Trung Do · U02, Variante A", size=9, color=GRAY)
    textbox(slide, 9.55, 6.98, 3.20, 0.25, f"Informationsvisualisierung · {page}", size=9, color=GRAY, align=PP_ALIGN.RIGHT)


def cell_fill(cell, hexcolor):
    cell.fill.solid()
    cell.fill.fore_color.rgb = RGBColor.from_string(hexcolor)


def cell_border(cell, edge, color="0069B3", width_pt=1.0):
    tcPr = cell._tc.get_or_add_tcPr()
    tag = {"bottom": "a:lnB", "top": "a:lnT", "left": "a:lnL", "right": "a:lnR"}[edge]
    ln = tcPr.find(qn(tag))
    if ln is not None:
        tcPr.remove(ln)
    ln = tcPr.makeelement(qn(tag), {"w": str(int(width_pt * 12700)), "cap": "flat", "cmpd": "sng", "algn": "ctr"})
    solid = ln.makeelement(qn("a:solidFill"), {})
    clr = solid.makeelement(qn("a:srgbClr"), {"val": color})
    solid.append(clr)
    ln.append(solid)
    tcPr.append(ln)


def set_cell(cell, text, size=17, color=DARK, bold=False, align=PP_ALIGN.LEFT):
    cell.margin_left = Inches(0.16)
    cell.margin_right = Inches(0.10)
    cell.margin_top = Inches(0.05)
    cell.margin_bottom = Inches(0.05)
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf = cell.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = FONT
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color


# --------------------------------------------------------------------------- slides
def build() -> None:
    prs = Presentation()
    prs.slide_width = Inches(SW)
    prs.slide_height = Inches(SH)
    blank = prs.slide_layouts[6]

    # 1 — Titel
    s = prs.slides.add_slide(blank)
    s.shapes.add_picture(str(ASSETS / "logo_jlu.png"), Inches(10.70), Inches(0.55), width=Inches(1.95))
    textbox(s, 0.85, 2.45, 8.8, 0.35, "ÜBUNGSAUFGABE U02 · VARIANTE A", size=12, color=GRAY)
    textbox(s, 0.85, 2.95, 11.4, 1.1, "Eine Übertreibung messen\nund beheben", size=40, color=BLUE, line_spacing=1.1)
    rect(s, 0, 4.62, SW, 2.88, fill=BLUE)
    textbox(s, 0.85, 4.95, 11.5, 0.3, "07-BDS-15 · 07-MDS-06 · 07-MDA-11", size=11, color=RGBColor(0xD5, 0xE4, 0xF2))
    textbox(s, 0.85, 5.36, 11.5, 0.7, "Informationsvisualisierung", size=27, color=RGBColor(0xFF, 0xFF, 0xFF))
    textbox(s, 0.85, 6.12, 11.5, 0.4, "Lie Factor · Kapitel 2 · WiSe 2026/27", size=14, color=RGBColor(0xD5, 0xE4, 0xF2))
    textbox(s, 0.85, 6.62, 11.5, 0.4, "Trung Do", size=13, color=RGBColor(0xFF, 0xFF, 0xFF), bold=True)

    # 2 — Aufgabe
    s = prs.slides.add_slide(blank)
    header(s, "Die Aufgabe: Zwei Werte, zwei Darstellungen", 2)
    s.shapes.add_picture(str(FIGS / "fig_ab.png"), Inches(6.85), Inches(1.72), width=Inches(5.85))
    textbox(s, 0.85, 1.62, 5.55, 0.28, "DATEN", size=11, color=BLUE, bold=True)
    textbox(s, 0.85, 1.95, 5.55, 0.65, "Zwei Messwerte: 50 und 60 Einheiten.\nBezug ist immer der erste Wert, also 50.", size=15, color=DARK)
    textbox(s, 0.85, 2.90, 5.55, 0.28, "FASSUNG A", size=11, color=BLUE, bold=True)
    textbox(s, 0.85, 3.22, 5.55, 0.35, "Zwei Balken, die Achse beginnt bei 40.", size=15, color=DARK)
    textbox(s, 0.85, 3.74, 5.55, 0.28, "FASSUNG B", size=11, color=BLUE, bold=True)
    textbox(s, 0.85, 4.06, 5.55, 0.35, "Piktogramm, Symbol für 60 in Breite und Höhe × 1,2.", size=15, color=DARK)
    textbox(s, 0.85, 4.62, 5.55, 0.28, "AUFTRAG", size=11, color=BLUE, bold=True)
    textbox(s, 0.85, 4.95, 5.55, 1.55,
            "1   Relative Datenänderung, relative grafische\n     Änderung und Lie Factor für A und B\n"
            "2   Korrigierte Fassung C zeichnen\n"
            "3   A, B, C nebeneinander, Leseaufgabe an jeder",
            size=14, color=DARK, line_spacing=1.3)

    # 3 — Fassung A
    s = prs.slides.add_slide(blank)
    header(s, "Fassung A: Die Achse beginnt bei 40", 3)
    s.shapes.add_picture(str(FIGS / "fig_a.png"), Inches(0.85), Inches(1.75), width=Inches(5.70))
    textbox(s, 7.10, 1.95, 5.30, 0.3, "GELESEN", size=11, color=GRAY, bold=True)
    textbox(s, 7.10, 2.22, 5.30, 0.95, "100 %", size=54, color=BLUE, bold=True)
    textbox(s, 7.10, 3.20, 5.30, 0.4, "größer: Doppelt so hoch", size=15, color=DARK)
    rect(s, 7.10, 3.85, 5.30, 0.012, fill=RGBColor(0xD5, 0xDF, 0xE8))
    textbox(s, 7.10, 4.10, 5.30, 0.3, "RICHTIG", size=11, color=GRAY, bold=True)
    textbox(s, 7.10, 4.38, 5.30, 0.6, "20 %", size=38, color=DARK, bold=True)
    textbox(s, 7.10, 5.22, 5.30, 0.9,
            "Balken 10 und 20 Einheiten hoch.\nDas Auge vergleicht die Balken, nicht die Zahlen.",
            size=13, color=GRAY, line_spacing=1.3)

    # 4 — Fassung B
    s = prs.slides.add_slide(blank)
    header(s, "Fassung B: Die Fläche wächst quadratisch", 4)
    s.shapes.add_picture(str(FIGS / "fig_b.png"), Inches(0.85), Inches(1.80), width=Inches(5.70))
    textbox(s, 7.10, 1.95, 5.30, 0.3, "GELESEN", size=11, color=GRAY, bold=True)
    textbox(s, 7.10, 2.22, 5.30, 0.95, "44 %", size=54, color=BLUE, bold=True)
    textbox(s, 7.10, 3.20, 5.30, 0.4, "größer: Die Fläche zählt", size=15, color=DARK)
    rect(s, 7.10, 3.85, 5.30, 0.012, fill=RGBColor(0xD5, 0xDF, 0xE8))
    textbox(s, 7.10, 4.10, 5.30, 0.3, "GERECHNET", size=11, color=GRAY, bold=True)
    textbox(s, 7.10, 4.38, 5.30, 0.6, "1,2² = 1,44", size=38, color=DARK, bold=True)
    textbox(s, 7.10, 5.22, 5.30, 0.9,
            "Breite und Höhe wachsen mit 1,2.\nDie Fläche wächst mit dem Quadrat.",
            size=13, color=GRAY, line_spacing=1.3)

    # 5 — Rechnung
    s = prs.slides.add_slide(blank)
    header(s, "Die Rechnung", 5)
    rows, cols = 4, 3
    tbl_shape = s.shapes.add_table(rows, cols, Inches(0.85), Inches(1.75), Inches(11.60), Inches(2.80))
    table = tbl_shape.table
    table.columns[0].width = Inches(4.60)
    table.columns[1].width = Inches(3.50)
    table.columns[2].width = Inches(3.50)
    for r in range(rows):
        table.rows[r].height = Inches(0.70)
    data = [
        ("", "Fassung A", "Fassung B"),
        ("Relative Datenänderung", "20 %", "20 %"),
        ("Relative grafische Änderung", "100 %", "44 %"),
        ("Lie Factor", "5,00", "2,20"),
    ]
    for r, row in enumerate(data):
        for c, val in enumerate(row):
            cell = table.cell(r, c)
            cell_fill(cell, "FFFFFF")
            if r == 0:
                set_cell(cell, val, size=15, color=GRAY, bold=True, align=PP_ALIGN.LEFT if c == 0 else PP_ALIGN.CENTER)
                cell_border(cell, "bottom", "0069B3", 1.5)
            else:
                strong = r == 3
                set_cell(cell, val, size=19 if c else 18, color=DARK,
                         bold=bool(c) or strong, align=PP_ALIGN.LEFT if c == 0 else PP_ALIGN.CENTER)
                cell_border(cell, "bottom", "D5DFE8", 0.75)
    textbox(s, 0.85, 5.05, 11.60, 0.35,
            "Lie Factor  =  relative grafische Änderung  ÷  relative Datenänderung",
            size=15, color=BLUE, bold=True)
    textbox(s, 0.85, 5.50, 11.60, 0.35,
            "A: 100 ÷ 20 = 5,00      B: 44 ÷ 20 = 2,20      C: 20 ÷ 20 = 1,00      ·      Toleranz nach Tufte: 0,95 bis 1,05",
            size=13, color=GRAY)

    # 6 — Fassung C
    s = prs.slides.add_slide(blank)
    header(s, "Fassung C: Die Korrektur", 6)
    s.shapes.add_picture(str(FIGS / "fig_c.png"), Inches(0.85), Inches(1.75), width=Inches(5.70))
    textbox(s, 7.10, 1.95, 5.30, 0.3, "GELESEN: UND RICHTIG", size=11, color=GRAY, bold=True)
    textbox(s, 7.10, 2.22, 5.30, 0.95, "20 %", size=54, color=BLUE, bold=True)
    textbox(s, 7.10, 3.20, 5.30, 0.4, "größer: Direkt ablesbar", size=15, color=DARK)
    rect(s, 7.10, 3.85, 5.30, 0.012, fill=RGBColor(0xD5, 0xDF, 0xE8))
    bullets(s, 7.10, 4.12, 5.30, 2.1, [
        ("Achse", "ab 0, bis 60: Der Balken beginnt bei null."),
        ("Eine Dimension", "nur die Höhe skaliert, keine Fläche."),
        ("Lie Factor", "1,00: Lesen und Daten stimmen überein."),
    ], size=14)

    # 7 — A/B/C nebeneinander
    s = prs.slides.add_slide(blank)
    header(s, "A, B, C nebeneinander: Dieselbe Leseaufgabe", 7)
    s.shapes.add_picture(str(FIGS / "fig_abc.png"), Inches(0.62), Inches(1.55), width=Inches(12.10))
    textbox(s, 0.85, 6.28, 11.60, 0.35,
            "Nur Fassung C zeigt, was die Daten sagen: +20 %, nicht 100 % und nicht 44 %.",
            size=15, color=BLUE, bold=True)

    # 8 — Kriterien
    s = prs.slides.add_slide(blank)
    header(s, "Die drei Kriterien", 8)
    crit = [
        ("1", "Problem zeigen", "A: Achse ab 40  ·  B: Fläche × 1,44: 60 wirkt fast doppelt so groß, ist aber nur 20 % mehr"),
        ("2", "Vollständig und korrekt lösen", "20 % · 100 % · 44 % · Lie Factor 5,00 und 2,20: C gezeichnet, Leseaufgabe an allen drei Fassungen"),
        ("3", "Änderung begründen", "Lie Factor 5,00 / 2,20 → 1,00: Balkenhöhe entspricht dem Wert, die Information ist direkt ablesbar"),
    ]
    y = 1.85
    for num, head, body in crit:
        rect(s, 0.85, y, 11.60, 1.18, fill=LIGHT, line=BLUE, line_w=0.75)
        rect(s, 0.85, y, 4.15, 1.18, fill=BLUE)
        textbox(s, 1.02, y + 0.30, 0.45, 0.45, num, size=20, color=RGBColor(0xFF, 0xFF, 0xFF), bold=True)
        textbox(s, 1.50, y + 0.17, 3.45, 0.85, head, size=14, color=RGBColor(0xFF, 0xFF, 0xFF), bold=True,
                anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.05)
        textbox(s, 5.25, y + 0.17, 7.00, 0.85, body, size=12.5, color=DARK, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.2)
        y += 1.50

    # 9 — Fazit
    s = prs.slides.add_slide(blank)
    header(s, "Fazit", 9)
    bullets(s, 0.85, 1.80, 11.40, 3.4, [
        ("Eine Grafik kann täuschen:", "Ein Unterschied von 20 % wirkt bei Achse 40 wie 100 %, bei Flächenskalierung wie 44 %."),
        ("Der Lie Factor macht es messbar:", "5,00 und 2,20 liegen weit über der Toleranz 0,95 bis 1,05; erst 1,00 ist ehrlich."),
        ("Die Korrektur ist einfach:", "Achse bei null beginnen, nur eine Dimension skalieren: Dann liest man +20 % direkt ab."),
    ], size=18, space=18)
    rect(s, 0.85, 5.62, 11.60, 0.012, fill=RGBColor(0xD5, 0xDF, 0xE8))
    textbox(s, 0.85, 5.80, 11.60, 0.9,
            "Quelle: Übungsblatt Informationsvisualisierung, U02, Variante A (Werte 50/60, Basis 40, Faktor 1,2), S. 4.\n"
            "Lie Factor: Vorlesung Kapitel 2 nach E. R. Tufte, The Visual Display of Quantitative Information, 2. Aufl. 2001; Toleranz 0,95 bis 1,05 ebenda.",
            size=9.5, color=GRAY, line_spacing=1.3)

    BUILD.mkdir(parents=True, exist_ok=True)
    prs.save(OUT_PPTX)
    DELIVER.mkdir(parents=True, exist_ok=True)
    shutil.copy2(OUT_PPTX, DELIVER / OUT_PPTX.name)
    print(f"PPTX: {OUT_PPTX}  ({OUT_PPTX.stat().st_size/1024:.0f} KiB, {len(prs.slides._sldIdLst)} Folien)")


def main() -> None:
    FIGS.mkdir(parents=True, exist_ok=True)
    ensure_assets()
    fig_a(FIGS / "fig_a.png")
    fig_b(FIGS / "fig_b.png")
    fig_c(FIGS / "fig_c.png")
    fig_ab(FIGS / "fig_ab.png")
    fig_abc(FIGS / "fig_abc.png")
    build()
    print(f"Logos: {ASSETS/'logo_jlu.png'}, {ASSETS/'uni_line.png'}")


if __name__ == "__main__":
    main()
