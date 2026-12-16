"""Build overwork-check.html (UNIÃO / Felipe's overwork self-check). Felipe's text is kept verbatim.

Run:  python3 build.py
then  node render.js overwork-check.html ../UNIAO-overwork-check.pdf   (prints + writes boxes.json)
then  python3 add_fields.py                                          (makes the boxes clickable)
"""
import html
from pathlib import Path

HERE = Path(__file__).parent
e = html.escape

TITLE = "オーバーワークサイン・セルフチェック"
HOWTO = "※過去1週間で当てはまる項目の「□」を「✅」に変えてください（複数可）"

ICONS = {
    "moon": '<path d="M44 44A20 20 0 0 1 26 10a22 22 0 1 0 28 28 20 20 0 0 1-10 6z"/><path d="M44 12h8l-8 8h8"/>',
    "stomach": '<path d="M26 6v10c0 6-14 8-14 24 0 12 10 18 20 18s22-6 22-18c0-10-8-14-14-12-6 2-6 8-10 8"/><path d="M22 40c3 4 9 6 14 4"/>',
    "dumbbell": '<path d="M6 26v12M12 20v24M18 22v20M46 22v20M52 20v24M58 26v12M18 32h28"/>',
    "shield": '<path d="M32 6l22 8v16c0 14-10 24-22 28C20 54 10 44 10 30V14z"/><path d="M32 22v16M24 30h16"/>',
    "check": '<circle cx="32" cy="32" r="24"/><path d="M21 33l7 7 15-16"/>',
    "alert": '<path d="M32 8l26 46H6z"/><path d="M32 26v12M32 46h.1"/>',
    "bed": '<path d="M6 48V18M6 38h52v10M58 38v-6a8 8 0 0 0-8-8H28v14"/><circle cx="17" cy="30" r="5"/>',
}


def icon(name, cls=""):
    return (f'<svg class="ic {cls}" viewBox="0 0 64 64" fill="none" stroke="currentColor" '
            f'stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')


# (number, title, icon, items[(text, alarm?)])
CATS = [
    ("①", "睡眠・自律神経のサイン", "moon", [
        ("寝つきが悪い / 夜中に何度も目が覚める（中途覚醒）", False),
        ("朝起きた瞬間から体が重く、疲れが抜けていない", False),
        ("朝の安静時心拍数が普段より高い（＋5〜10bpm以上）/ 寝汗をかく", True),
    ]),
    ("②", "胃腸・内臓・食欲のサイン", "stomach", [
        ("下痢・軟便が続く、または急に便秘になった", False),
        ("食後の強い胃もたれ・腹部膨満感がある", False),
        ("食欲が落ちている、または異常に甘いもの・ジャンクを欲する", False),
    ]),
    ("③", "パフォーマンス・筋肉・関節のサイン", "dumbbell", [
        ("ウォームアップの時点でバーやダンベルが異常に重く感じる", False),
        ("パンプ感が得られない / 筋肉に張りがなくなっている", False),
        ("関節や腱に違和感・痛みがある", True),
    ]),
    ("④", "メンタル・免疫のサイン", "shield", [
        ("トレーニングが「義務感」になり、セット中の集中力が続かない", False),
        ("日中の強い眠気・理由のないイライラ・口内炎や風邪症状がある", False),
    ]),
]

LEVELS = [
    {"cls": "g", "count": "0〜1個", "label": "良好", "en": "GOOD",
     "lead": ["回復が追いついています。現在のトレーニング・食事プランをそのまま継続してください。"],
     "note": None, "acts": []},
    {"cls": "y", "count": "2〜3個", "label": "疲労蓄積・要注意", "en": "CAUTION",
     "lead": ["中枢神経や胃腸に疲労が溜まり始めています。"],
     "note": None,
     "acts": ["トレーニングのセット数を2〜3割減らす（限界手前で止める）",
              "睡眠時間を普段より30〜60分多く確保する",
              "胃腸系に✅がついた場合は、脂質やタンパク質を一時的に控え、消化の良い食事で内臓を休ませる"]},
    {"cls": "r", "count": "4個以上", "label": "オーバーワーク警報", "en": "ALERT",
     "lead": ["交感神経の過剰興奮・回復限界のサインです。このまま追い込むと怪我や停滞につながります。"],
     "note": "（※または「関節の痛み」「朝の心拍数上昇」に該当する場合も同様）",
     "acts": ["1〜2日間の完全休養を取る、または1週間のディロード（重量を60〜70%に落としセット数を半減）を入れる",
              "睡眠・水分・ミネラル補給と消化に優しい食事を最優先し、神経系と内臓をリフレッシュさせる"]},
]
NPAGES = 2


def checkmark_text(t):
    """Render the ✅ glyph in Felipe's text as an inline icon (no emoji font in print)."""
    return e(t).replace("✅", '<span class="ck">' + icon("check") + '</span>')


def topbar():
    return '<div class="topbar"><span class="brand">UNIÃO</span><span class="meta">SELF CHECK ／ OVERWORK SIGNS</span></div>'


def footer(n):
    return (f'<div class="footer"><span><b>UNIÃO</b>｜Felipeの{TITLE}</span>'
            f'<span>{n} / {NPAGES}</span></div>')


def page1():
    k = 0
    cards = []
    for num, title, ic, items in CATS:
        lis = []
        for text, alarm in items:
            k += 1
            tag = '<span class="alarm">' + icon("alert") + 'この項目だけで警報</span>' if alarm else ""
            lis.append(f'<li><span class="cb" data-id="q{k:02d}"></span><p>{e(text)}{tag}</p></li>')
        cards.append(f'''<div class="cat">
          <div class="cat-h"><span class="cic">{icon(ic)}</span><span class="cn">{num}</span><h3>{e(title)}</h3></div>
          <ul class="items">{"".join(lis)}</ul></div>''')
    return f'''
<section class="page">
  {topbar()}
  <div class="hero">
    <img src="cover-felipe.jpg" alt="">
    <div class="txt">
      <div class="eyebrow">UNIÃO｜Felipe流 コンディション管理</div>
      <h1>オーバーワークサイン・<br>セルフチェック</h1>
      <div class="entitle">OVERWORK SELF-CHECK</div>
      <div class="who">IFBB PRO<b>FELIPE FUKAI</b></div>
    </div>
  </div>
  <div class="howto">
    <p>{e(HOWTO)}</p>
    <span class="sub">PDFのチェック欄はタップ／クリックでチェックできます。印刷して使うこともできます。</span>
  </div>
  <div class="cats">{"".join(cards)}</div>
  <div class="tally">
    <div class="tl">チェック数</div>
    <div class="tbox" data-id="count"></div><div class="tu">個</div>
    <div class="tarrow">→</div>
    <div class="tscale"><span class="g">0〜1個<b>良好</b></span><span class="y">2〜3個<b>要注意</b></span><span class="r">4個以上<b>警報</b></span></div>
    <div class="tnext">判定と対処法は次のページへ</div>
  </div>
  {footer(1)}
</section>'''


def page2():
    gauge = "".join(
        f'<span class="gs {"g" if i <= 1 else "y" if i <= 3 else "r"}">{i}</span>' for i in range(12))
    cards = []
    for lv in LEVELS:
        acts = "".join(f'<li>{checkmark_text(a)}</li>' for a in lv["acts"])
        note = f'<div class="lnote">{icon("alert")}<span>{e(lv["note"])}</span></div>' if lv["note"] else ""
        cards.append(f'''<div class="lv {lv["cls"]}">
          <div class="lv-h"><span class="ck">{icon("check")}</span><span class="cnt">{e(lv["count"])}</span>
            <span class="lbl">{e(lv["label"])}</span><span class="en">{lv["en"]}</span></div>
          <div class="lv-b">{note}{"".join(f'<p class="lead">{e(t)}</p>' for t in lv["lead"])}
            {f'<ul class="acts">{acts}</ul>' if acts else ""}</div></div>''')
    return f'''
<section class="page">
  {topbar()}
  <div class="sec-head"><span class="num">▼</span><h3>チェック数ごとの判定と対処法</h3><span class="en">RESULT &amp; ACTION</span></div>
  <div class="gauge"><div class="gl">チェック数</div><div class="gbar">{gauge}</div>
    <div class="glab"><span class="g">良好</span><span class="y">要注意</span><span class="r">オーバーワーク警報</span></div></div>
  <div class="levels">{"".join(cards)}</div>
  <div class="disc">※ 強い痛みや体調不良が続く場合は、自己判断せず医療機関に相談してください。</div>
  {footer(2)}
</section>'''


css = (HERE / "base.css").read_text() + (HERE / "check.css").read_text()
doc = f'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8">
<title>{TITLE}｜UNIÃO</title>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700;800&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
{page1()}{page2()}
</body></html>'''
(HERE / "overwork-check.html").write_text(doc)
print("built")
