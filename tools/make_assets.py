#!/usr/bin/env python3
"""Gera os assets visuais do PAJEX (banner, ícone, screenshots).

Uso: python3 tools/make_assets.py
Requer Pillow. As fontes do Android são usadas quando disponíveis.
"""
from __future__ import annotations

import os
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)

MONO = "/system/fonts/DroidSansMono.ttf"
SANS = "/system/fonts/Roboto-Regular.ttf"
for _cand in (
    "/data/data/com.termux/files/usr/share/fonts/TTF/DejaVuSansMono.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
):
    if os.path.exists(_cand):
        MONO = _cand
        break
if not os.path.exists(MONO):
    MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
if not os.path.exists(SANS):
    SANS = MONO

# paleta
BG0 = (7, 5, 11)
BG1 = (18, 10, 31)
BLACK = (10, 7, 16)
PURPLE = (168, 85, 247)
DEEP = (124, 58, 237)
LAV = (233, 213, 255)
WHITE = (255, 255, 255)
DIM = (124, 111, 138)
GREEN = (134, 239, 172)
RED = (251, 113, 133)
FUCHSIA = (217, 70, 239)

S = 2  # supersampling


def sc(v):
    return int(round(v * S))


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, sc(size))


def gradient(w: int, h: int, c0, c1, diagonal=True) -> Image.Image:
    y = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    x = np.linspace(0, 1, w, dtype=np.float32)[None, :]
    t = (x + y) / 2 if diagonal else np.repeat(y, w, axis=1)
    arr = np.zeros((h, w, 3), dtype=np.float32)
    for i in range(3):
        arr[:, :, i] = c0[i] + (c1[i] - c0[i]) * t
    return Image.fromarray(arr.astype(np.uint8), "RGB").convert("RGBA")


def add_glow(img: Image.Image, xy, radius, color, alpha=90, blur=120):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x, y = sc(xy[0]), sc(xy[1])
    r = sc(radius)
    d.ellipse((x - r, y - r, x + r, y + r), fill=(*color, alpha))
    layer = layer.filter(ImageFilter.GaussianBlur(sc(blur)))
    return Image.alpha_composite(img, layer)


def spaced(draw, xy, text, fnt, fill, spacing=0, stroke=0, stroke_fill=None):
    x, y = sc(xy[0]), sc(xy[1])
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
        x += draw.textlength(ch, font=fnt) + sc(spacing)
    return x / S


def rrect(draw, box, radius, outline=None, width=1, fill=None):
    draw.rounded_rectangle(
        tuple(sc(v) for v in box), radius=sc(radius), outline=outline,
        width=sc(width) if width else 1, fill=fill,
    )


def make_banner(path: Path | None = None, w=1600, h=600):
    img = gradient(sc(w), sc(h), BG0, BG1)
    img = add_glow(img, (w * 0.78, h * 0.18), 330, PURPLE, 80, 150)
    img = add_glow(img, (w * 0.12, h * 0.92), 300, DEEP, 55, 150)
    d = ImageDraw.Draw(img)

    # grade sutil
    for gx in range(0, w, 40):
        d.line([(sc(gx), 0), (sc(gx), sc(h))], fill=(*PURPLE, 12), width=1)
    for gy in range(0, h, 40):
        d.line([(0, sc(gy)), (sc(w), sc(gy))], fill=(*PURPLE, 12), width=1)
    for i in range(-10, 30):
        x = sc(i * 90)
        d.line([(x, sc(h)), (x + sc(300), 0)], fill=(*PURPLE, 7), width=sc(1))

    # ícone
    ix, iy, isz = 92, 118, 184
    icon = gradient(sc(isz), sc(isz), DEEP, (192, 132, 252))
    mask = Image.new("L", icon.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, icon.size[0] - 1, icon.size[1] - 1), radius=sc(42), fill=255)
    img.paste(icon, (sc(ix), sc(iy)), mask)
    rrect(d, (ix, iy, ix + isz, iy + isz), 42, outline=(*LAV, 90), width=2)
    fP = font(SANS, 128)
    d.text((sc(ix + isz / 2), sc(iy + isz / 2 - 6)), "P", font=fP, fill=BLACK, anchor="mm")
    # raio
    bolt = [
        (ix + 108, iy + 34), (ix + 78, iy + 104), (ix + 100, iy + 104),
        (ix + 82, iy + 158), (ix + 132, iy + 84), (ix + 108, iy + 84),
    ]
    d.polygon([(sc(x), sc(y)) for x, y in bolt], fill=WHITE)

    # wordmark
    fW = font(SANS, 138)
    spaced(d, (312, 108), "PAJEX", fW, WHITE, spacing=4, stroke=1, stroke_fill=(*LAV, 200))

    d.text((sc(318), sc(286)), "FORTNITE EXTREME", font=font(SANS, 38), fill=LAV)
    d.text((sc(318), sc(340)), "ROOT + ADB  ·  TERMUX  ·  REVERSÍVEL", font=font(MONO, 21), fill=DIM)

    # pill versão
    pill = (318, 400, 512, 448)
    rrect(d, pill, 24, outline=(*PURPLE, 170), width=2, fill=(124, 58, 237, 45))
    d.text((sc(333), sc(411)), "v3.0.0", font=font(MONO, 20), fill=LAV)

    d.text((sc(318), sc(486)), "criado por Pajezx", font=font(MONO, 23), fill=LAV)
    d.text((sc(318), sc(520)), "sem APK modificado  ·  sem GFX tool  ·  sem mod menu", font=font(MONO, 16), fill=(*DIM, 230))

    # mini terminal
    tx, ty, tw, th = 1000, 128, 512, 372
    rrect(d, (tx + 8, ty + 12, tx + tw + 8, ty + th + 12), 20, fill=(0, 0, 0, 120))
    rrect(d, (tx, ty, tx + tw, ty + th), 20, fill=(9, 6, 15, 245), outline=(*PURPLE, 160), width=2)
    d.rectangle((sc(tx), sc(ty + 42), sc(tx + tw), sc(ty + 43)), fill=(*PURPLE, 70))
    for i, c in enumerate((RED, (250, 204, 21), GREEN)):
        d.ellipse((sc(tx + 18 + i * 20), sc(ty + 16), sc(tx + 28 + i * 20), sc(ty + 26)), fill=(*c, 220))
    d.text((sc(tx + tw / 2), sc(ty + 21)), "pajex — Termux", font=font(MONO, 13), fill=DIM, anchor="mm")

    lines = [
        [("  ◈ PAJEX // CENTRAL", LAV)],
        [("  ─────────────────────────────", (95, 70, 120))],
        [("  ╭─ MENU PRINCIPAL ──────────╮", PURPLE)],
        [("  │ ", PURPLE), ("1 JOGAR", LAV), ("    root completo  ", DIM), ("│", PURPLE)],
        [("  │ ", PURPLE), ("2 RESET", LAV), ("    desfaz tudo    ", DIM), ("│", PURPLE)],
        [("  │ ", PURPLE), ("3 ADB", LAV), ("      sem root      ", DIM), ("│", PURPLE)],
        [("  │ ", PURPLE), ("4 CONFIG", LAV), ("   interface      ", DIM), ("│", PURPLE)],
        [("  ╰────────────────────────────╯", PURPLE)],
        [("  ◈ PERFIL ", DIM), ("ultra", GREEN), ("  ·  ", DIM), ("600p", GREEN)],
        [("  ◈ COUNTDOWN ", DIM), ("10s", GREEN), ("  ·  UI ", DIM), ("1.8x", GREEN)],
        [("  ◈ PAJEX › ", PURPLE), ("_", WHITE)],
    ]
    y = ty + 58
    fm = font(MONO, 14)
    for segs in lines:
        x = tx + 20
        for text, color in segs:
            d.text((sc(x), sc(y)), text, font=fm, fill=color)
            x += d.textlength(text, font=fm) / S
        y += 25

    # rodapé
    d.line([(sc(92), sc(552)), (sc(1508), sc(552))], fill=(*PURPLE, 60), width=1)
    d.text((sc(92), sc(562)), "PAJEX  ·  github.com/SEU-USUARIO/PAJEX", font=font(MONO, 14), fill=(*DIM, 200))
    d.text((sc(1508), sc(562)), "Pajezx", font=font(MONO, 14), fill=(*LAV, 200), anchor="ra")

    img = img.resize((w, h), Image.LANCZOS).convert("RGB")
    if path is not None:
        img.save(path, quality=95)
        print("gerado", path)
    return img


def make_icon(size: int, path: Path):
    img = Image.new("RGBA", (sc(size), sc(size)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    r = size * 0.22
    rrect(d, (6, 6, size - 6, size - 6), r, fill=(*BLACK, 255), outline=(*DEEP, 255), width=max(1, size * 0.012))
    m = max(6, int(size * 0.117))
    inner = gradient(sc(size - 2 * m), sc(size - 2 * m), DEEP, (192, 132, 252))
    mask = Image.new("L", inner.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        (0, 0, inner.size[0] - 1, inner.size[1] - 1), radius=sc((size - 2 * m) * 0.19), fill=255
    )
    img.paste(inner, (sc(m), sc(m)), mask)
    d.text((sc(size / 2), sc(size * 0.48)), "P", font=font(SANS, int(size * 0.62)), fill=BLACK, anchor="mm")
    s = size / 1024
    bolt = [(600, 218), (420, 560), (540, 560), (452, 806), (700, 470), (566, 470)]
    d.polygon([(sc(x * s), sc(y * s)) for x, y in bolt], fill=WHITE)
    img = img.resize((size, size), Image.LANCZOS)
    img.save(path)
    print("gerado", path)


def terminal_base(w, h, title="pajex — Termux"):
    img = gradient(sc(w), sc(h), (5, 4, 8), (14, 8, 24))
    img = add_glow(img, (w * 0.82, h * 0.1), 260, PURPLE, 55, 140)
    img = add_glow(img, (w * 0.1, h * 0.95), 240, DEEP, 45, 140)
    d = ImageDraw.Draw(img)

    # janela
    wx, wy, ww, wh = 34, 30, w - 68, h - 60
    rrect(d, (wx + 6, wy + 12, wx + ww + 6, wy + wh + 12), 18, fill=(0, 0, 0, 130))
    rrect(d, (wx, wy, wx + ww, wy + wh), 18, fill=(8, 6, 13, 246), outline=(*PURPLE, 130), width=2)
    d.rectangle((sc(wx), sc(wy + 46), sc(wx + ww), sc(wy + 47)), fill=(*PURPLE, 60))
    for i, c in enumerate((RED, (250, 204, 21), GREEN)):
        d.ellipse((sc(wx + 20 + i * 20), sc(wy + 18), sc(wx + 30 + i * 20), sc(wy + 28)), fill=(*c, 210))
    d.text((sc(wx + ww / 2), sc(wy + 23)), title, font=font(MONO, 14), fill=DIM, anchor="mm")

    # scanlines
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for y in range(wy + 48, wy + wh, 4):
        od.line([(sc(wx + 1), sc(y)), (sc(wx + ww - 1), sc(y))], fill=(255, 255, 255, 5), width=1)
    img = Image.alpha_composite(img, overlay)
    return img, ImageDraw.Draw(img), (wx, wy, ww, wh)


def draw_lines(d, x, y, lines, size=21, lh=29, box=None):
    f = font(MONO, size)
    for segs in lines:
        cx = x
        if isinstance(segs, str):
            segs = [(segs, WHITE)]
        for text, color in segs:
            d.text((sc(cx), sc(y)), text, font=f, fill=color)
            cx += d.textlength(text, font=f) / S
        y += lh
    return y


def cursor(d, x, y, color=WHITE, w=11, h=21):
    d.rectangle((sc(x), sc(y + 3), sc(x + w), sc(y + h)), fill=color)


def make_screenshot(name, lines, title="pajex — Termux", accent=None, size=21, lh=29):
    w, h = 1280, 800
    img, d, (wx, wy, ww, wh) = terminal_base(w, h, title)
    x = wx + 28
    y = wy + 66
    draw_lines(d, x, y, lines, size=size, lh=lh)
    if accent:
        accent(d, wx, wy, ww, wh)
    img.convert("RGB").save(ASSETS / name, quality=95)
    print("gerado", ASSETS / name)


def pbox(d, x, y, title, rows, width=76, lh=29, size=21):
    """Desenha uma caixa alinhada em células monoespaçadas."""
    f = font(MONO, size)
    cw = d.textlength("M", font=f) / S
    inner = width - 2
    top_inner = "─ " + title + " "
    top_inner += "─" * max(0, inner - len(top_inner))
    d.text((sc(x), sc(y)), "╭" + top_inner + "╮", font=f, fill=PURPLE)
    d.text((sc(x + 3 * cw), sc(y)), title, font=f, fill=LAV)
    y += lh
    for segs in rows:
        d.text((sc(x), sc(y)), "│", font=f, fill=PURPLE)
        cx = x + cw
        used = 0
        for text, color in segs:
            d.text((sc(cx), sc(y)), text, font=f, fill=color)
            cx += d.textlength(text, font=f) / S
            used += len(text)
        d.text((sc(x + (width - 1) * cw), sc(y)), "│", font=f, fill=PURPLE)
        y += lh
    d.text((sc(x), sc(y)), "╰" + "─" * inner + "╯", font=f, fill=PURPLE)
    return y + lh


def kv(key, desc):
    return [(" " + key.ljust(13), LAV), (desc, DIM)]


def shot_menu():
    w, h = 1280, 800
    img, d, (wx, wy, ww, wh) = terminal_base(w, h, "pajex — Termux")
    x = wx + 30
    y = wy + 66
    d.text((sc(x), sc(y)), "▄▄▄", font=font(MONO, 21), fill=PURPLE)
    d.text((sc(x + 4 * 12.65), sc(y)), "PAJEX", font=font(MONO, 21), fill=WHITE)
    d.text((sc(x + 10 * 12.65), sc(y)), "·  FORTNITE EXTREME", font=font(MONO, 21), fill=DIM)
    d.text((sc(x + 62 * 12.65), sc(y)), "v3.0.0", font=font(MONO, 21), fill=DIM)
    y += 38
    d.text((sc(x), sc(y)), "─" * 73, font=font(MONO, 21), fill=(86, 62, 110))
    y += 36
    d.text((sc(x), sc(y)), "◈ TELEMETRIA // CENTRAL", font=font(MONO, 21), fill=LAV)
    y += 29
    tele = [("CPU ", DIM), ("78°C", GREEN), ("   GPU ", DIM), ("1003 MHz", GREEN),
            ("   RAM ", DIM), ("1.2 / 3.7 GB", GREEN), ("   BAT ", DIM), ("84%", GREEN)]
    cx = x
    f = font(MONO, 21)
    for text, color in tele:
        d.text((sc(cx), sc(y)), text, font=f, fill=color)
        cx += d.textlength(text, font=f) / S
    y += 42
    y = pbox(d, x, y, "PAJEX // MENU PRINCIPAL", [
        kv("1 JOGAR", "root completo · abre o jogo"),
        kv("2 RESET", "root · desfaz tudo"),
        kv("3 ADB", "sem root · otimização máxima"),
        kv("4 CONFIG", "ajustes da interface e do jogo"),
        kv("5 CRÉDITOS", "Pajezx"),
        kv("6 STATUS", "telemetria do aparelho"),
        kv("0 SAIR", "encerrar PAJEX"),
    ])
    y += 12
    y = pbox(d, x, y, "CONFIG ATUAL", [
        kv("PERFIL", "ultra"),
        kv("RES", "600p · downscale 0.3"),
        kv("COUNTDOWN", "10s · UI 1.8x"),
    ])
    y += 16
    d.text((sc(x), sc(y)), "◈ PAJEX › ", font=f, fill=PURPLE)
    d.rectangle((sc(x + 10 * 12.65), sc(y + 3), sc(x + 10 * 12.65 + 10), sc(y + 24)), fill=WHITE)
    img.resize((w, h), Image.LANCZOS).convert("RGB").save(ASSETS / "screenshot-menu.png", quality=95)
    print("gerado", ASSETS / "screenshot-menu.png")


def shot_settings():
    w, h = 1280, 800
    img, d, (wx, wy, ww, wh) = terminal_base(w, h, "pajex — configurações")
    x, y = wx + 30, wy + 70
    d.text((sc(x), sc(y)), "◈ PAJEX ", font=font(MONO, 21), fill=PURPLE)
    d.text((sc(x + 9 * 12.65), sc(y)), "//  CONFIGURAÇÕES", font=font(MONO, 21), fill=LAV)
    d.text((sc(x + 62 * 12.65), sc(y)), "v3.0.0", font=font(MONO, 21), fill=DIM)
    y += 38
    d.text((sc(x), sc(y)), "─" * 73, font=font(MONO, 21), fill=(86, 62, 110))
    y += 44
    y = pbox(d, x, y, "CONFIGURAÇÕES // PAJEX", [
        kv("1 PERFIL", "ultra"),
        kv("2 RES", "600p"),
        kv("3 SCALE", "0.3"),
        kv("4 FPS", "30"),
        kv("5 GMS", "desativar"),
        kv("6 TÉRMICO", "on"),
        kv("7 TEMP MAX", "92°C"),
        kv("8 CONTAGEM", "10s"),
        kv("9 UI PACE", "1.8x"),
        kv("S SALVAR", "gravar configuração"),
        kv("0 VOLTAR", "menu principal"),
    ])
    y += 14
    d.text((sc(x), sc(y)), "◈ ", font=font(MONO, 19), fill=DIM)
    d.text((sc(x + 2.2 * 12.0), sc(y)), "PERFIL ULTRA", font=font(MONO, 19), fill=GREEN)
    d.text((sc(x + 15.5 * 12.0), sc(y)), "·  GMS desativado  ·  guardião térmico 92°C", font=font(MONO, 19), fill=DIM)
    y += 36
    d.text((sc(x), sc(y)), "◈ CONFIG › ", font=font(MONO, 21), fill=PURPLE)
    d.rectangle((sc(x + 11 * 12.65), sc(y + 3), sc(x + 11 * 12.65 + 10), sc(y + 24)), fill=WHITE)
    img.resize((w, h), Image.LANCZOS).convert("RGB").save(ASSETS / "screenshot-settings.png", quality=95)
    print("gerado", ASSETS / "screenshot-settings.png")


def shot_adb():
    w, h = 1280, 800
    img, d, (wx, wy, ww, wh) = terminal_base(w, h, "pajex — modo ADB")
    x, y = wx + 30, wy + 66
    d.text((sc(x), sc(y)), "◈ PAJEX ", font=font(MONO, 21), fill=PURPLE)
    d.text((sc(x + 9 * 12.65), sc(y)), "//  MODO ADB", font=font(MONO, 21), fill=LAV)
    d.text((sc(x + 58 * 12.65), sc(y)), "sem root", font=font(MONO, 21), fill=GREEN)
    y += 38
    d.text((sc(x), sc(y)), "─" * 73, font=font(MONO, 21), fill=(86, 62, 110))
    y += 32
    y = pbox(d, x, y, "DISPOSITIVO", [
        kv("STATUS", "conectado"),
        kv("MODELO", "SM-A155M"),
        kv("ANDROID", "16"),
        kv("DISPLAY", "1080x2340"),
    ])
    y += 10
    y = pbox(d, x, y, "PAJEX // ADB", [
        kv("1 APLICAR", "otimização máxima via ADB"),
        kv("2 RESET", "volta ao padrão"),
        kv("3 SETUP", "pareamento passo a passo"),
        kv("4 TESTAR", "verificar conexão"),
        kv("0 VOLTAR", "menu principal"),
    ])
    y += 14
    d.text((sc(x), sc(y)), "◈ LIMITE ", font=font(MONO, 19), fill=DIM)
    d.text((sc(x + 9 * 12.0), sc(y)), "sem root: CPU/GPU/VM e INI do jogo intactos", font=font(MONO, 19), fill=RED)
    y += 34
    d.text((sc(x), sc(y)), "◈ PAJEX › ", font=font(MONO, 21), fill=PURPLE)
    d.rectangle((sc(x + 10 * 12.65), sc(y + 3), sc(x + 10 * 12.65 + 10), sc(y + 24)), fill=WHITE)
    img.resize((w, h), Image.LANCZOS).convert("RGB").save(ASSETS / "screenshot-adb.png", quality=95)
    print("gerado", ASSETS / "screenshot-adb.png")


def shot_countdown():
    w, h = 1280, 800
    img, d, (wx, wy, ww, wh) = terminal_base(w, h, "pajex — contagem regressiva")

    cx, cy = w / 2, 430
    for r, a, wd in ((140, 40, 3), (158, 20, 1)):
        d.ellipse((sc(cx - r), sc(cy - r), sc(cx + r), sc(cy + r)), outline=(*PURPLE, a), width=sc(wd))
    # arco de progresso
    d.arc((sc(cx - 140), sc(cy - 140), sc(cx + 140), sc(cy + 140)), -90, 250, fill=PURPLE, width=sc(6))

    d.text((sc(cx), sc(196)), "OTIMIZAÇÃO CONCLUÍDA", font=font(MONO, 26), fill=LAV, anchor="mm")
    d.text((sc(cx), sc(252)), "ABRINDO FORTNITE EM", font=font(MONO, 20), fill=DIM, anchor="mm")
    d.text((sc(cx), sc(cy + 10)), "10", font=font(SANS, 190), fill=WHITE, anchor="mm")
    d.text((sc(cx), sc(cy + 175)), "segundos", font=font(MONO, 24), fill=LAV, anchor="mm")
    d.text((sc(cx), sc(676)), "não feche o Termux  ·  Pajezx", font=font(MONO, 16), fill=DIM, anchor="mm")

    # barra
    d.rounded_rectangle((sc(340), sc(716), sc(940), sc(728)), radius=sc(6), fill=(*PURPLE, 35))
    d.rounded_rectangle((sc(340), sc(716), sc(340 + 600 * 0.82), sc(728)), radius=sc(6), fill=(*PURPLE, 220))
    img.resize((w, h), Image.LANCZOS).convert("RGB").save(ASSETS / "screenshot-countdown.png", quality=95)
    print("gerado", ASSETS / "screenshot-countdown.png")


def make_social():
    banner = make_banner(None)
    inner = banner.resize((1280, 480), Image.LANCZOS)
    bg = gradient(1280, 640, BG0, BG1).resize((1280, 640), Image.LANCZOS)
    bg = add_glow(bg, (1100, 90), 260, PURPLE, 70, 140)
    bg.paste(inner, (0, 80))
    d = ImageDraw.Draw(bg)
    d.line([(0, 80), (1280, 80)], fill=(*PURPLE, 100), width=2)
    d.line([(0, 560), (1280, 560)], fill=(*PURPLE, 100), width=2)
    bg.convert("RGB").save(ASSETS / "social-preview.png", quality=95)
    print("gerado", ASSETS / "social-preview.png")


# ---------- SVGs ----------
BANNER_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="600" viewBox="0 0 1600 600">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#07050b"/><stop offset="1" stop-color="#120a1f"/>
    </linearGradient>
    <linearGradient id="purple" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#7c3aed"/><stop offset="1" stop-color="#c084fc"/>
    </linearGradient>
    <filter id="glow"><feGaussianBlur stdDeviation="90"/></filter>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="#a855f7" stroke-opacity=".12"/>
    </pattern>
  </defs>
  <rect width="1600" height="600" fill="url(#bg)"/>
  <rect width="1600" height="600" fill="url(#grid)"/>
  <circle cx="1250" cy="110" r="300" fill="#a855f7" opacity=".22" filter="url(#glow)"/>
  <circle cx="190" cy="560" r="280" fill="#7c3aed" opacity=".18" filter="url(#glow)"/>
  <rect x="92" y="118" width="184" height="184" rx="42" fill="url(#purple)"/>
  <rect x="94" y="120" width="180" height="180" rx="40" fill="none" stroke="#e9d5ff" stroke-opacity=".4" stroke-width="2"/>
  <text x="184" y="252" font-family="sans-serif" font-size="138" font-weight="700" fill="#0a0710" text-anchor="middle">P</text>
  <path d="M200 152 L170 222 L192 222 L174 276 L224 202 L200 202 Z" fill="#fff"/>
  <text x="312" y="248" font-family="sans-serif" font-size="138" font-weight="700" fill="#fff" letter-spacing="4">PAJEX</text>
  <text x="318" y="322" font-family="monospace" font-size="38" fill="#e9d5ff">FORTNITE EXTREME</text>
  <text x="318" y="362" font-family="monospace" font-size="21" fill="#8c7f9a">ROOT + ADB · TERMUX · REVERSÍVEL</text>
  <rect x="318" y="400" width="194" height="48" rx="24" fill="#7c3aed" fill-opacity=".18" stroke="#a855f7" stroke-opacity=".7"/>
  <text x="333" y="432" font-family="monospace" font-size="20" fill="#e9d5ff">v3.0.0</text>
  <text x="318" y="510" font-family="monospace" font-size="23" fill="#e9d5ff">criado por Pajezx</text>
  <text x="318" y="542" font-family="monospace" font-size="16" fill="#8c7f9a">sem APK modificado · sem GFX tool · sem mod menu</text>
  <rect x="1000" y="128" width="512" height="372" rx="20" fill="#09060f" stroke="#a855f7" stroke-opacity=".65" stroke-width="2"/>
  <rect x="1000" y="170" width="512" height="1" fill="#a855f7" opacity=".45"/>
  <circle cx="1023" cy="149" r="6" fill="#fb7185"/><circle cx="1043" cy="149" r="6" fill="#facc15"/><circle cx="1063" cy="149" r="6" fill="#86efac"/>
  <text x="1256" y="154" font-family="monospace" font-size="13" fill="#7c6f8a" text-anchor="middle">pajex — Termux</text>
  <g font-family="monospace" font-size="14">
    <text x="1020" y="206" fill="#e9d5ff">◈ PAJEX // CENTRAL</text>
    <text x="1020" y="240" fill="#a855f7">╭─ MENU PRINCIPAL ──────────╮</text>
    <text x="1020" y="265" fill="#a855f7">│</text><text x="1038" y="265" fill="#e9d5ff">1 JOGAR</text><text x="1130" y="265" fill="#7c6f8a">root completo</text><text x="1492" y="265" fill="#a855f7">│</text>
    <text x="1020" y="290" fill="#a855f7">│</text><text x="1038" y="290" fill="#e9d5ff">2 RESET</text><text x="1130" y="290" fill="#7c6f8a">desfaz tudo</text><text x="1492" y="290" fill="#a855f7">│</text>
    <text x="1020" y="315" fill="#a855f7">│</text><text x="1038" y="315" fill="#e9d5ff">3 ADB</text><text x="1130" y="315" fill="#7c6f8a">sem root</text><text x="1492" y="315" fill="#a855f7">│</text>
    <text x="1020" y="340" fill="#a855f7">│</text><text x="1038" y="340" fill="#e9d5ff">4 CONFIG</text><text x="1130" y="340" fill="#7c6f8a">interface</text><text x="1492" y="340" fill="#a855f7">│</text>
    <text x="1020" y="365" fill="#a855f7">╰────────────────────────────╯</text>
    <text x="1020" y="400" fill="#7c6f8a">◈ PERFIL <tspan fill="#86efac">ultra</tspan> · <tspan fill="#86efac">600p</tspan></text>
    <text x="1020" y="425" fill="#7c6f8a">◈ COUNTDOWN <tspan fill="#86efac">10s</tspan> · UI <tspan fill="#86efac">1.8x</tspan></text>
    <text x="1020" y="452" fill="#a855f7">◈ PAJEX › <tspan fill="#fff">_</tspan></text>
  </g>
  <line x1="92" y1="552" x2="1508" y2="552" stroke="#a855f7" stroke-opacity=".35"/>
  <text x="92" y="576" font-family="monospace" font-size="14" fill="#7c6f8a">PAJEX · github.com/SEU-USUARIO/PAJEX</text>
  <text x="1508" y="576" font-family="monospace" font-size="14" fill="#e9d5ff" text-anchor="end">Pajezx</text>
</svg>
"""

ICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
  <defs>
    <linearGradient id="p" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#7c3aed"/><stop offset="1" stop-color="#c084fc"/>
    </linearGradient>
  </defs>
  <rect x="2" y="2" width="508" height="508" rx="112" fill="#0a0710"/>
  <rect x="42" y="42" width="428" height="428" rx="86" fill="url(#p)"/>
  <text x="256" y="330" font-family="sans-serif" font-size="330" font-weight="700" fill="#0a0710" text-anchor="middle">P</text>
  <path d="M300 109 L210 280 L270 280 L226 403 L350 235 L283 235 Z" fill="#fff"/>
</svg>
"""

LOGO_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="720" height="220" viewBox="0 0 720 220">
  <defs>
    <linearGradient id="p" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#7c3aed"/><stop offset="1" stop-color="#c084fc"/>
    </linearGradient>
  </defs>
  <rect x="10" y="30" width="160" height="160" rx="36" fill="url(#p)"/>
  <text x="90" y="160" font-family="sans-serif" font-size="130" font-weight="700" fill="#0a0710" text-anchor="middle">P</text>
  <path d="M250 60 L210 138 L238 138 L218 186 L270 116 L242 116 Z" fill="#a855f7" transform="translate(0,0)"/>
  <text x="300" y="145" font-family="sans-serif" font-size="96" font-weight="700" fill="#fff" letter-spacing="3">PAJEX</text>
  <text x="302" y="182" font-family="monospace" font-size="17" fill="#a78bfa">FORTNITE EXTREME · PAJEZX</text>
</svg>
"""

if __name__ == "__main__":
    make_banner(ASSETS / "banner.png")
    make_social()
    for s in (1024, 512, 192, 64):
        make_icon(s, ASSETS / f"icon-{s}.png")
    shot_menu()
    shot_settings()
    shot_adb()
    shot_countdown()
    (ASSETS / "banner.svg").write_text(BANNER_SVG, encoding="utf-8")
    (ASSETS / "icon.svg").write_text(ICON_SVG, encoding="utf-8")
    (ASSETS / "logo.svg").write_text(LOGO_SVG, encoding="utf-8")
    print("SVGs gerados")
