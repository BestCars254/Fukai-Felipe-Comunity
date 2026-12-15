"""Build supplement-protocol.html (UNIÃO bonus 01) from the data below.

Add product links in HANDLES (NEW ERA BIO) or LINKS, then run
  python3 build.py   and print supplement-protocol.html to PDF with Chromium
  (A4, print backgrounds).
Product names and amounts are Felipe's original text; do not edit them.
"""
import html
from pathlib import Path

HERE = Path(__file__).parent

SHOP = "https://new-era-bio.myshopify.com/products/"

# Felipe's product name -> NEW ERA BIO product handle (matched to the
# screenshots in the Drive folder "UNIÃO サプリ" and the shop catalog).
# Products not listed here have no link yet (Tri-Gut Repair: 掲載保留).
HANDLES = {
    "Magnesium glycinate": "magnesium-glycinate-200mg-tablet",
    "R+ALA CROME": "r-alpha-lopo-acid-chrome-120capsules",
    "BERBERINE HCL": "berberine-hcl",
    "Gluta Axis": "gulta-axis",
    "TUDCA": "tudca",
    "Kidney Axis": "kidney-axis",
    "Inflamm Axis": "inflamm-axis",
    "MITO ROYAL": "mito-royal",
    "MITO LONGEVIDADE": "mito-longevity",
    "RAPID AXIS": "rapid-axis-bergamot-polyphenolic-fraction",
    "オメガ3": "omega-3",
    "BLOOD AXIS": "blood-axis",
    "Hyper Pulse": "hyper-pulse",
    "Neuro COREX": "neuro-core-x",
    "HYDRA AXIS": "hydra-axis",
    "Ultimate Sleep": "ultimate-sleep",
    "Neuro calm": "neuro-calm",
}
# small note under the catalog card where the shop's name/size differs
CARD_NOTE = {
    "MITO LONGEVIDADE": "ショップ表記：MITO LONGEVITY",
}
LINKS = {n: [("商品ページ", SHOP + h)] for n, h in HANDLES.items()}

# Items Felipe says any maker is fine (2026-12-15).
AMAZON = "https://www.amazon.co.jp/s?k="
LINKS.update({
    "グルタミン": [("Amazonで探す", AMAZON + "グルタミン")],
    "クレアチン": [("Amazonで探す", AMAZON + "クレアチン")],
    "雪塩": [("Amazon", "https://amzn.asia/d/03dAdsPd")],
    "ピンクソルト＋雪塩": [("雪塩 Amazon", "https://amzn.asia/d/03dAdsPd")],
    "プロテイン/WPH": [("商品ページ", "https://www.suplinx.com/shop/g/g478-23336/")],
})
COUPONS = {"プロテイン/WPH": "FEFUKAI2025"}
LINKS["Tri-Gut Repair"] = [("商品ページ", "https://cuttingpharma.myshopify.com/products/tri-gut-repair")]
# caution shown under the product name (Felipe, 2026-12-15)
NAME_NOTES = {"Tri-Gut Repair": "※ナチュラルにはおすすめしません"}

# catalog cards for products outside NEW ERA BIO: name -> (image slug, shop label)
EXTRA_CARDS = {
    "Tri-Gut Repair": ("tri-gut-repair", "Cutting Pharma"),
    "雪塩": ("yukishio", "Amazon"),
    "プロテイン/WPH": ("protein-wph", "SUPLINX"),
}
NOTES = {
    "EAA": "メーカー指定なし",
    "グルタミン": "メーカー指定なし",
    "クレアチン": "メーカー指定なし",
    "ピンクソルト": "市販のものでOK",
    "ピンクソルト＋雪塩": "ピンクソルトは市販品",
    "アップルビネガー": "市販のものでOK（純リンゴ酢など）",
    "レモン汁": "市販の100%のもの",
    "生姜粉": "市販のものでOK",
}

SECTIONS = [
    ("01", "起床後", "WAKE UP", "摂取量", None, [
        ("Tri-Gut Repair", "1錠"), ("EAA", "10g"), ("グルタミン", "10g"), ("クレアチン", "5g"),
        ("Magnesium glycinate", "200mg"), ("ピンクソルト", "1g"), ("雪塩", "1g"),
        ("アップルビネガー", "15ml"), ("レモン汁", "15ml"), ("生姜粉", "1g づつ")]),
    ("02", "1食目", "MEAL 1", "摂取量", None, [
        ("R+ALA CROME", "1錠"), ("BERBERINE HCL", "1錠"), ("Gluta Axis", "2錠"), ("TUDCA", "250mg"),
        ("Kidney Axis", "3錠"), ("Inflamm Axis", "3錠"), ("MITO ROYAL", "1錠"), ("MITO LONGEVIDADE", "1錠"),
        ("RAPID AXIS", "2錠"), ("オメガ3", "2錠"), ("BLOOD AXIS", "1錠")]),
    ("03", "2・3・4食目", "MEALS 2–4", "摂取量（各食）", "各食事で以下を摂取。", [
        ("R+ALA CROME", "1錠"), ("オメガ3", "1錠"), ("Magnesium glycinate", "200mg")]),
    ("04", "プレワーク", "PRE-WORKOUT", "摂取量", "トレーニング前", [
        ("Hyper Pulse", "50g"), ("Neuro COREX", "1錠")]),
    ("05", "イントラ", "INTRA-WORKOUT", "摂取量", "トレーニング中", [
        ("EAA", "10g"), ("HYDRA AXIS", "50g"), ("ピンクソルト＋雪塩", "2g"), ("グルタミン", "10g")]),
    ("06", "ポスト", "POST-WORKOUT", "摂取量", "トレーニング後", [
        ("プロテイン/WPH", "40g"), ("グルタミン", "10g"), ("クレアチン", "10g")]),
    ("07", "5食目", "MEAL 5", "摂取量", None, [
        ("R+ALA CROME", "1錠"), ("Gluta Axis", "2錠"), ("オメガ3", "1錠"), ("TUDCA", "250mg"),
        ("BERBERINE HCL", "1錠"), ("Kidney Axis", "3錠"), ("Ultimate Sleep", "20g")]),
    ("08", "就寝前", "BEFORE BED", "摂取量", None, [
        ("Neuro calm", "1錠")]),
]
BED_NOTE = "※まだ興奮してる日のみ。"

TOTALS = [
    ("Tri-Gut Repair", "1錠"), ("EAA", "20g"), ("グルタミン", "30g"), ("クレアチン", "15g"),
    ("Magnesium glycinate", "800mg"), ("ピンクソルト＋雪塩", "合計4g"), ("アップルビネガー", "15ml"),
    ("レモン汁", "15ml"), ("生姜粉", "1g※"), ("R+ALA CROME", "5錠"), ("BERBERINE HCL", "2錠"),
    ("Gluta Axis", "4錠"), ("TUDCA", "500mg"), ("Kidney Axis", "6錠"), ("Inflamm Axis", "3錠"),
    ("MITO ROYAL", "1錠"), ("MITO LONGEVIDADE", "1錠"), ("RAPID AXIS", "2錠"), ("オメガ3", "6錠"),
    ("BLOOD AXIS", "1錠"), ("Hyper Pulse", "50g"), ("Neuro COREX", "1錠"), ("HYDRA AXIS", "50g"),
    ("プロテイン/WPH", "40g"), ("Ultimate Sleep", "20g"), ("Neuro calm", "0〜1錠"),
]

# which sections go on which page (cover is page 1)
PAGES = [["01", "02"], ["03", "04", "05", "06"], ["07", "08", "TOTALS"]]
CATALOG_PAGE = True

e = html.escape


def is_latin(s):
    return all(ord(c) < 0x3000 for c in s)


def link_cell(name):
    v = LINKS.get(name)
    note = f'<span class="lnote">{e(NOTES[name])}</span>' if name in NOTES else ""
    if name in COUPONS:
        note += f'<span class="coupon">クーポン <b>{e(COUPONS[name])}</b></span>'
    if not v:
        return note or '<span class="pending">—</span>'
    return note + "".join(
        f'<a class="btn" href="{e(url)}">{e(label)} <span class="arr">→</span></a>' for label, url in v)


def name_note(n):
    return f'<span class="nnote">{e(NAME_NOTES[n])}</span>' if n in NAME_NOTES else ""


def amount(a):
    # split number from unit for typographic emphasis, keep text identical
    i = 0
    while i < len(a) and (a[i].isdigit() or a[i] in ".〜"):
        i += 1
    if i == 0:
        return e(a)
    return f'<b>{e(a[:i])}</b>{e(a[i:])}'


def section(sec):
    no, jp, en, amt_head, lead, rows = sec
    body = "".join(
        f'<tr><td class="nm{" lat" if is_latin(n) else ""}">{e(n)}{name_note(n)}</td>'
        f'<td class="amt">{amount(a)}</td><td class="lk">{link_cell(n)}</td></tr>'
        for n, a in rows)
    lead_html = f'<span class="lead">{e(lead)}</span>' if lead else ""
    note = f'<p class="secnote">{e(BED_NOTE)}</p>' if no == "08" else ""
    return f'''
    <div class="sec">
      <div class="sec-head"><span class="num">{no}</span><h3>{e(jp)}</h3><span class="en">{en}</span>{lead_html}</div>
      <table class="tbl"><thead><tr><th>商品名</th><th class="amt">{e(amt_head)}</th><th class="lk">商品リンク</th></tr></thead>
      <tbody>{body}</tbody></table>{note}
    </div>'''


def totals():
    half = (len(TOTALS) + 1) // 2

    def col(rows):
        return "".join(
            f'<tr><td class="nm{" lat" if is_latin(n) else ""}">{e(n)}</td><td class="amt">{amount(a)}</td></tr>'
            for n, a in rows)
    return f'''
    <div class="sec totals">
      <div class="sec-head"><span class="num tot">∑</span><h3>1日の合計摂取量</h3><span class="en">DAILY TOTAL</span>
        <span class="lead">重複して摂取する商品も合算した一覧です。全27項目</span></div>
      <div class="cols">
        <table class="tbl small"><thead><tr><th>サプリメント・栄養素</th><th class="amt">1日合計</th></tr></thead><tbody>{col(TOTALS[:half])}</tbody></table>
        <table class="tbl small"><thead><tr><th>サプリメント・栄養素</th><th class="amt">1日合計</th></tr></thead><tbody>{col(TOTALS[half:])}</tbody></table>
      </div>
      <p class="secnote">※生姜粉は原文の「1g づつ」を起床後1回として集計しています。</p>
    </div>'''


NPAGES = 1 + len(PAGES) + (1 if CATALOG_PAGE else 0)


def footer(n):
    return (f'<div class="footer"><span><b>UNIÃO</b>｜特典 01　サプリメント・栄養摂取プロトコル</span>'
            f'<span>{n} / {NPAGES}</span></div>')


def cover():
    steps = "".join(
        f'<li><span class="n">{no}</span><span class="t">{e(jp)}</span><span class="c">{len(rows)}品目</span></li>'
        for no, jp, en, _, _, rows in SECTIONS)
    return f'''
<section class="page">
  <div class="topbar"><span class="brand">UNIÃO</span><span class="meta">MEMBER BONUS 01 ／ 2026.12</span></div>
  <div class="hero">
    <img src="cover-felipe.jpg" alt="">
    <div class="txt">
      <div class="eyebrow">UNIÃO 5大特典</div>
      <div class="bonus"><span class="tag">BONUS 01</span><span class="of">OF 05</span></div>
      <h1>サプリメント<br>栄養摂取<br>プロトコル</h1>
      <div class="entitle">SUPPLEMENT PROTOCOL</div>
      <div class="who">IFBB PRO<b>FELIPE FUKAI</b></div>
    </div>
  </div>
  <p class="intro">全サプリメントの摂取タイミング・摂取量・商品リンクをまとめた一覧です。<br>Felipe本人の原文に基づき、商品名・摂取量は変更していません。<br>市販品の具体的な商品が気になる方には、コミュニティでリンクをお送りします。</p>
  <div class="sec-rule"></div>
  <h2 class="sec-title">1日の流れ <span class="red">8</span> タイミング</h2>
  <ol class="flow">{steps}</ol>
  <div class="disclaimer">※本資料はFelipe個人の摂取内容の記録であり、一般向けの推奨摂取量ではありません。</div>
  {footer(1)}
</section>'''


def page(keys, n):
    secs = {s[0]: s for s in SECTIONS}
    inner = "".join(totals() if k == "TOTALS" else section(secs[k]) for k in keys)
    first, last = keys[0], [k for k in keys if k != "TOTALS"][-1]
    meta = f"SUPPLEMENT PROTOCOL ／ {first}–{last}" if first != last else f"SUPPLEMENT PROTOCOL ／ {first}"
    return f'''
<section class="page">
  <div class="topbar"><span class="brand">UNIÃO</span><span class="meta">{meta}</span></div>
  <div class="secs">{inner}</div>
  {footer(n)}
</section>'''


def catalog(n):
    import json
    bg = json.loads((HERE / "img" / "bg.json").read_text())
    order, when = [], {}
    for no, jp, *_r, rows in SECTIONS:
        for name, _a in rows:
            if name in HANDLES or name in EXTRA_CARDS:
                if name not in when:
                    order.append(name)
                    when[name] = []
                if no not in when[name]:
                    when[name].append(no)
    jp_of = {s[0]: s[1] for s in SECTIONS}
    cards = []
    for name in order:
        if name in HANDLES:
            img, shop, url = HANDLES[name], "NEW ERA BIO", SHOP + HANDLES[name]
        else:
            img, shop = EXTRA_CARDS[name]
            url = LINKS[name][0][1]
        tags = "".join(f'<span class="tag">{no} {e(jp_of[no])}</span>' for no in when[name])
        note = f'<span class="cnote">{e(CARD_NOTE[name])}</span>' if name in CARD_NOTE else ""
        if name in NAME_NOTES:
            note += f'<span class="cnote warn">{e(NAME_NOTES[name])}</span>'
        if name in COUPONS:
            note += f'<span class="cnote"><span class="coupon">クーポン <b>{e(COUPONS[name])}</b></span></span>'
        cards.append(f'''<a class="card" href="{e(url)}">
      <div class="ph" style="background:{bg[img]}"><img src="img/{img}.jpg" alt="{e(name)}"><span class="shop">{e(shop)}</span></div>
      <div class="cn{" lat" if is_latin(name) else ""}">{e(name)}</div>{note}
      <div class="tags">{tags}</div>
      <span class="btn sm">商品ページ <span class="arr">→</span></span></a>''')
    return f'''
<section class="page">
  <div class="topbar"><span class="brand">UNIÃO</span><span class="meta">SUPPLEMENT PROTOCOL ／ PRODUCTS</span></div>
  <div class="sec-head"><span class="num">★</span><h3>商品一覧</h3><span class="en">PRODUCT LIST</span>
    <span class="lead">各商品の購入ページにリンクしています</span></div>
  <div class="catalog">{"".join(cards)}</div>
  {footer(n)}
</section>'''


css = (HERE / "style.css").read_text()
doc = f'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8">
<title>サプリメント・栄養摂取プロトコル｜UNIÃO</title>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700;800&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
{cover()}
{"".join(page(k, i + 2) for i, k in enumerate(PAGES))}
{catalog(NPAGES) if CATALOG_PAGE else ""}
</body></html>'''
(HERE / "supplement-protocol.html").write_text(doc)
names = {n for s_ in SECTIONS for n, _a in s_[5]}
print("built; no link or note:", sorted(names - set(LINKS) - set(NOTES)))
