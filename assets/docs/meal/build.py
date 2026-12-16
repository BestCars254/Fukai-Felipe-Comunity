"""Build meal-pfc.html (UNIÃO bonus 03). Felipe's text is kept verbatim.

Run:  python3 build.py   then print meal-pfc.html to PDF with Chromium (A4, backgrounds).
"""
import html
from pathlib import Path

HERE = Path(__file__).parent
e = html.escape

TOTAL = {"kcal": "3,185", "P": "163.4", "F": "57.1", "C": "507.4"}
TRAINING = "※トレーニング時間：13:00〜15:00頃"

STRATEGY = [
    ("オフシーズン", "OFF SEASON",
     "胃腸が弱いため、総カロリー・糖質量が多い時期は消化負担を抑える目的であえて低タンパク（約163g）に設定。"),
    ("減量期", "CUT",
     "摂取カロリーが下がるタイミングでは、筋分解を防ぐためにオフシーズンの約2倍（体重 × 約2.7g）までタンパク質量を引き上げる。"),
]

# (time, meal, label, foods[(name, amount)], kcal, P, F, C)
MEALS = [
    ("8:00", "Meal 1", "朝食", [("オートミール", "70g"), ("全卵", "3個"), ("納豆", "1パック"), ("バナナ", "100g")],
     701, 39.1, 26.0, 77.7),
    ("11:00", "Meal 2", "トレ2時間前", [("白米", "300g"), ("赤身牛肉", "75g"), ("オリーブオイル", "10ml"),
                                    ("レタス", "50g"), ("トマト", "50g"), ("ビーツ", "50g"), ("パイナップル", "75g")],
     750, 25.5, 14.0, 130.5),
    ("15:00", "Meal 3", "トレ直後", [("無糖コーンフレーク", "70g"), ("ブルーベリー", "75g"), ("ホエイプロテイン", "40g")],
     455, 37.1, 2.5, 71.1),
    ("17:30", "Meal 4", "トレ後2食目", [("白米", "300g"), ("鶏胸肉", "75g"), ("かぼちゃ", "100g"), ("パパイヤ", "75g")],
     690, 27.5, 2.7, 139.0),
    ("20:30", "Meal 5", "最終食", [("パスタ（乾麺時）", "100g"), ("サーモン", "75g"), ("ほうれん草", "50g"),
                                ("きのこ類", "50g"), ("無脂肪ヨーグルト", "100g"), ("冷凍いちご", "75g")],
     589, 34.2, 11.9, 89.1),
]

POINTS = [
    "1日の中で「フルーツ5種（バナナ・パイナップル・ブルーベリー・パパイヤ・いちご）」と「野菜・きのこ類6種（レタス・トマト・ビーツ・かぼちゃ・ほうれん草・きのこ類）」を取り入れ、様々な種類の食物繊維・消化酵素・ビタミンミネラルを摂取することで腸内環境と消化吸収効率を高めている。",
    "胃腸への負担を最小限にするため、オフシーズンは「低タンパク・ハイカーボ・ローファット（炭水化物500g超・脂質約57g）」で構成し、1食あたりの動物性タンパク質も75g前後に分散。",
    "11:00のトレ前食でビーツ（血流・NOサポート）と白米300gを摂取し、15:00のトレ直後〜17:30は脂質を2g台まで削って超高速で栄養を筋肉へ送り込む設計。",
]

NPAGES = 4


def footer(n):
    return (f'<div class="footer"><span><b>UNIÃO</b>｜特典 03　Felipeの1日の食事内容 / PFCバランス</span>'
            f'<span>{n} / {NPAGES}</span></div>')


def topbar(meta):
    return f'<div class="topbar"><span class="brand">UNIÃO</span><span class="meta">{meta}</span></div>'


def ratio_bar():
    p, f, c = 163.4 * 4, 57.1 * 9, 507.4 * 4
    t = p + f + c
    segs = [("P", "タンパク質", p / t * 100, "p"), ("F", "脂質", f / t * 100, "f"), ("C", "炭水化物", c / t * 100, "c")]
    bar = "".join(f'<div class="seg {k}" style="width:{w:.2f}%"><span>{l} {w:.0f}%</span></div>' for l, _n, w, k in segs)
    return f'''<div class="ratio"><div class="ratio-h">カロリー比（概算）</div><div class="bar">{bar}</div></div>'''


def cover():
    tiles = (f'<div class="tile kcal"><span class="k">総カロリー</span><span class="v">約 {TOTAL["kcal"]}<small>kcal</small></span></div>'
             f'<div class="tile p"><span class="k">P｜タンパク質</span><span class="v">{TOTAL["P"]}<small>g</small></span></div>'
             f'<div class="tile f"><span class="k">F｜脂質</span><span class="v">{TOTAL["F"]}<small>g</small></span></div>'
             f'<div class="tile c"><span class="k">C｜炭水化物</span><span class="v">{TOTAL["C"]}<small>g</small></span></div>')
    return f'''
<section class="page">
  {topbar("MEMBER BONUS 03 ／ 2026.12")}
  <div class="hero">
    <img src="cover-felipe.jpg" alt="">
    <div class="txt">
      <div class="eyebrow">UNIÃO 5大特典</div>
      <div class="bonus"><span class="tag">BONUS 03</span><span class="of">OF 05</span></div>
      <h1>Felipeの<br>1日の食事内容<br><span class="sub">PFCバランス</span></h1>
      <div class="entitle">MEALS &amp; MACROS</div>
      <div class="who">IFBB PRO<b>FELIPE FUKAI</b></div>
    </div>
  </div>
  <div class="sec-rule"></div>
  <h2 class="sec-title">1日トータル <span class="muted">（オフシーズン例）</span></h2>
  <div class="tiles">{tiles}</div>
  {ratio_bar()}
  <p class="train">{e(TRAINING)}</p>
  {footer(1)}
</section>'''


def chart():
    """Per-meal calories split by macro (kcal = g x 4/9/4), one bar per meal."""
    maxk = max(m[4] for m in MEALS)
    rows = []
    for t, name, label, _f, kcal, p, f, c in MEALS:
        parts = [("p", p * 4, f"P {p}g"), ("f", f * 9, f"F {f}g"), ("c", c * 4, f"C {c}g")]
        tot = sum(x[1] for x in parts)
        width = kcal / maxk * 100
        segs = "".join(
            f'<div class="seg {k}" style="width:{v / tot * 100:.2f}%"><span>{e(lab)}</span></div>' for k, v, lab in parts)
        rows.append(f'''<div class="crow"><div class="clab"><b>{t}</b> {name}<small>{e(label)}</small></div>
        <div class="ctrack"><div class="cbar" style="width:{width:.2f}%">{segs}</div></div>
        <div class="cval"><b>{kcal}</b> kcal</div></div>''')
        if name == "Meal 2":
            rows.append('<div class="crow trainrow"><div class="clab"></div><div class="ctrack"><span>13:00〜15:00 トレーニング</span></div><div class="cval"></div></div>')
    legend = ('<div class="legend"><span><i class="p"></i>P タンパク質</span><span><i class="f"></i>F 脂質</span>'
              '<span><i class="c"></i>C 炭水化物</span><span class="lnote">バーの長さ＝1食のカロリー</span></div>')
    return f'<div class="chart">{legend}{"".join(rows)}</div>'


def strategy_page():
    cards = "".join(
        f'<div class="strat {"cut" if en == "CUT" else ""}"><div class="sh"><b>{e(jp)}</b><span class="en">{en}</span></div><p>{e(txt)}</p></div>'
        for jp, en, txt in STRATEGY)
    return f'''
<section class="page">
  {topbar("MEALS &amp; MACROS ／ STRATEGY")}
  <div class="sec-head"><span class="num">01</span><h3>オフシーズン vs 減量期のタンパク質戦略</h3></div>
  <div class="strats">{cards}</div>
  <div class="sec-head mt"><span class="num">02</span><h3>食事ごとのPFC</h3><span class="en">PER MEAL</span></div>
  {chart()}
  <div class="spacer"></div>
  {footer(2)}
</section>'''


def meal_card(m):
    t, name, label, foods, kcal, p, f, c = m
    rows = "".join(f'<li><span>{e(n)}</span><b>{e(a)}</b></li>' for n, a in foods)
    return f'''
    <article class="meal">
      <div class="mtime"><span class="t">{t}</span><span class="mn">{name.upper()}</span><span class="ml">{e(label)}</span></div>
      <ul class="foods">{rows}</ul>
      <div class="macros">
        <div class="m kcal"><b>{kcal}</b><small>kcal</small></div>
        <div class="m p"><span>P</span><b>{p}</b><small>g</small></div>
        <div class="m f"><span>F</span><b>{f}</b><small>g</small></div>
        <div class="m c"><span>C</span><b>{c}</b><small>g</small></div>
      </div>
    </article>'''


TRAIN_BAND = '<div class="trainband"><span>13:00〜15:00</span>トレーニング</div>'


def meals_page_1():
    return f'''
<section class="page">
  {topbar("MEALS &amp; MACROS ／ MEAL 1–3")}
  <div class="sec-head"><span class="num">03</span><h3>1日の食事内容</h3><span class="en">DAILY MEALS</span><span class="lead">オフシーズン例</span></div>
  <div class="meals stretch">{meal_card(MEALS[0])}{meal_card(MEALS[1])}{TRAIN_BAND}{meal_card(MEALS[2])}</div>
  {footer(3)}
</section>'''


def meals_page_2():
    pts = "".join(f'<li><span class="pn">{i + 1:02d}</span><p>{e(t)}</p></li>' for i, t in enumerate(POINTS))
    return f'''
<section class="page">
  {topbar("MEALS &amp; MACROS ／ MEAL 4–5")}
  <div class="meals">{meal_card(MEALS[3])}{meal_card(MEALS[4])}</div>
  <div class="sec-head mt"><span class="num">04</span><h3>食事設計のポイント</h3><span class="en">KEY POINTS</span></div>
  <ol class="points stretch">{pts}</ol>
  {footer(4)}
</section>'''


css = (HERE / "base.css").read_text() + (HERE / "meal.css").read_text()
doc = f'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8">
<title>Felipeの1日の食事内容 / PFCバランス｜UNIÃO</title>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700;800&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
{cover()}{strategy_page()}{meals_page_1()}{meals_page_2()}
</body></html>'''
(HERE / "meal-pfc.html").write_text(doc)
print("built")
