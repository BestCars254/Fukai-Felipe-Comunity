"""Build bulk-pitfalls.html (UNIÃO bonus 04, 16:9 slides). Felipe's text is kept verbatim.

Run:  python3 build.py   then print to PDF with Chromium (preferCSSPageSize, backgrounds).
"""
import html
from pathlib import Path

HERE = Path(__file__).parent
e = html.escape

TITLE = "失敗しない増量のために知っておきたい「増量期の落とし穴」"

# ---------- icons (stroke line art, 64x64 viewBox) ----------
ICONS = {
    "feast": '<circle cx="32" cy="38" r="18"/><circle cx="32" cy="38" r="10"/><path d="M8 12v14a4 4 0 0 0 8 0V12M12 12v40M52 12c-5 3-6 10-6 16h6v24"/><path d="M24 14l2-6M32 12V5M40 14l-2-6"/>',
    "scale": '<rect x="8" y="10" width="48" height="46" rx="10"/><path d="M20 26a12 12 0 0 1 24 0z"/><path d="M32 26l5-7"/><path d="M20 44h24"/>',
    "dumbbell": '<path d="M6 26v12M12 20v24M18 22v20M46 22v20M52 20v24M58 26v12M18 32h28"/><path d="M28 8c2 4 6 4 8 0M30 12l2 4 2-4" />',
    "battery": '<rect x="6" y="20" width="46" height="24" rx="5"/><path d="M52 28h5v8h-5"/><rect x="11" y="25" width="8" height="14" rx="2" class="fill"/><path d="M30 6l-4 10h8l-4 10"/>',
    "stomach": '<path d="M26 6v10c0 6-14 8-14 24 0 12 10 18 20 18s22-6 22-18c0-10-8-14-14-12-6 2-6 8-10 8"/><path d="M22 40c3 4 9 6 14 4"/>',
    "junk": '<path d="M10 30c0-12 10-20 22-20s22 8 22 20z"/><path d="M8 36h48M10 42c4 3 8-3 12 0s8-3 12 0 8-3 12 0 8-3 10 0"/><path d="M10 48h44v2a6 6 0 0 1-6 6H16a6 6 0 0 1-6-6z"/><path d="M22 20h.1M32 17h.1M42 20h.1"/>',
    "camera": '<rect x="6" y="18" width="52" height="36" rx="6"/><path d="M22 18l4-8h12l4 8"/><circle cx="32" cy="36" r="10"/>',
    "heart": '<path d="M32 54S8 40 8 24a12 12 0 0 1 24-4 12 12 0 0 1 24 4c0 16-24 30-24 30z"/><path d="M14 32h10l4-8 6 16 4-8h12"/>',
    "cell": '<ellipse cx="32" cy="32" rx="24" ry="16"/><path d="M14 32c4-8 8 8 12 0s8 8 12 0 8 8 12 0"/>',
    "flow": '<path d="M6 22c10-8 20 8 30 0s14-6 22 0M6 42c10-8 20 8 30 0s14-6 22 0"/><circle cx="20" cy="22" r="3" class="fill"/><circle cx="40" cy="42" r="3" class="fill"/>',
    "key": '<circle cx="20" cy="32" r="10"/><path d="M30 32h26M48 32v8M56 32v6"/>',
    "moon": '<path d="M44 44A20 20 0 0 1 26 10a22 22 0 1 0 28 28 20 20 0 0 1-10 6z"/><path d="M44 12h8l-8 8h8"/>',
    "target": '<circle cx="32" cy="32" r="24"/><circle cx="32" cy="32" r="14"/><circle cx="32" cy="32" r="4" class="fill"/>',
    "pump": '<path d="M12 46c0-14 6-24 14-28 4-2 6 2 4 6l-4 6c8-4 22-2 26 8 4 10-4 16-14 16H18c-4 0-6-4-6-8z"/><path d="M30 40c4-2 10-2 14 2"/>',
    "plate": '<circle cx="32" cy="32" r="22"/><circle cx="32" cy="32" r="13"/>',
    "leaf": '<path d="M12 52C12 24 28 10 54 10c0 26-14 42-42 42z"/><path d="M12 52l26-26"/>',
    "apple": '<path d="M32 18c-8-6-22-4-22 12 0 14 10 26 16 26 3 0 4-2 6-2s3 2 6 2c6 0 16-12 16-26 0-16-14-18-22-12z"/><path d="M32 18c0-6 2-10 8-12"/>',
    "rice": '<path d="M8 30h48a24 24 0 0 1-48 0z"/><path d="M14 30c2-8 10-12 18-12s16 4 18 12"/><path d="M24 24h.1M32 22h.1M40 24h.1M28 27h.1M36 27h.1"/><path d="M42 6l8 16M52 6l2 16"/>',
    "oat": '<path d="M10 30h44a22 22 0 0 1-44 0z"/><ellipse cx="22" cy="24" rx="5" ry="3"/><ellipse cx="34" cy="22" rx="5" ry="3"/><ellipse cx="44" cy="25" rx="4" ry="2.5"/>',
    "pasta": '<path d="M10 32h44a22 22 0 0 1-44 0z"/><path d="M16 32c4-10 8 4 12-6s8 4 12-4 6 6 10 0"/><path d="M40 4l-4 22M48 6l-6 20"/>',
    "fish": '<path d="M6 32c10-14 28-16 40-4 0 0 4-6 12-8-2 6-2 18 0 24-8-2-12-8-12-8-12 12-30 10-40-4z"/><circle cx="18" cy="30" r="2" class="fill"/>',
    "check": '<circle cx="32" cy="32" r="24"/><path d="M20 33l8 8 16-18"/>',
    "cross": '<circle cx="32" cy="32" r="24"/><path d="M22 22l20 20M42 22L22 42"/>',
    "flame": '<path d="M32 58c-12 0-20-8-20-20 0-12 12-18 10-32 10 6 14 14 14 20 4-2 6-6 6-10 6 6 10 14 10 22 0 12-8 20-20 20z"/>',
    "stairs": '<path d="M6 56h12V44h12V32h12V20h16"/><path d="M50 8l8 4-8 4M50 8v12"/>',
    "fuel": '<rect x="10" y="10" width="28" height="46" rx="4"/><path d="M10 28h28M16 18h16"/><path d="M38 24l10 8v16a4 4 0 0 0 8 0V26l-6-6"/>',
    "factory": '<path d="M6 56V30l14 8v-8l14 8v-8l14 8V14h10v42z"/><path d="M14 48h6M28 48h6M42 48h6"/>',
    "coin": '<ellipse cx="32" cy="18" rx="20" ry="8"/><path d="M12 18v12c0 4 9 8 20 8s20-4 20-8V18M12 30v12c0 4 9 8 20 8s20-4 20-8V30"/>',
    "cycle": '<path d="M50 24A20 20 0 0 0 14 22M14 40a20 20 0 0 0 36 2"/><path d="M14 10v12h12M50 54V42H38"/>',
}


def icon(name, cls=""):
    return (f'<svg class="ic {cls}" viewBox="0 0 64 64" fill="none" stroke="currentColor" '
            f'stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')


# ---------- content (verbatim) ----------
P = [
    {
        "title": "減量明け（大会後）に一気に食べる・カロリーを急上昇させる",
        "icon": "feast",
        "ng": "大会直後（体脂肪率3〜7%など）からドカ食いや急激なカロリーアップをすると、弱っている胃腸を壊したり、インスリン感受性が悪化して栄養がうまく吸収されず、脂肪ばかりがついてしまう。",
        "fix_h": "Felipe流の対策・移行ステップ",
        "steps": [
            "まずは自分が元気に過ごせる健康的な体脂肪率（目安：8〜12%、または15%程度）まで戻す。",
            "減量末期は甲状腺機能が落ちているケースが多いため、タンパク源は最小限（体重 × 1.6g程度）に抑え、その分を炭水化物（カーボ）の追加に充てて代謝の回復を促す。",
            "減量末期のカロリーから「＋20%程度」上げて、体重が1週間安定するまで継続する（有酸素運動をしていた場合はいきなりカットせず、減らして継続）。",
            "体重が安定してから「やや減り気味」になったタイミングでカロリーを「＋300kcal」追加する。",
            "その後も「安定してやや減りそうなタイミング」で＋300kcalアップを繰り返し、有酸素運動も5〜10分ずつ減らしながら徐々にオフシーズンへ持っていく。",
        ],
    },
    {
        "title": "増量ペースが速すぎる・見た目を確認せず体重だけで判断する",
        "icon": "scale",
        "ng": "体重の増加スピードが速すぎたり、数字だけを見てコンディションを確認しなかったりすると、筋肉の成長以上に脂肪ばかりが乗ってしまう。「1週間単位で明らかに体脂肪がついたと分かるレベル」は完全にアウト。",
        "fix_h": "Felipe流の対策・管理基準",
        "steps": [
            "カロリーアップは、実際にオフシーズンに入ってから「体重が完全に停滞したタイミング」で行う。",
            "体重の増加ペースは「週単位で300g程度」が理想（多くても500gまで）。4週間比較で多少脂肪がつくのは仕方ないが、急激な増加は避ける。",
            "週ごとに身体の写真を撮り、見た目で判断する。",
        ],
        "ok": "「カーボが増えて張り感は増したけれど、皮膚の薄さは同じ」状態",
        "out": "「週ごとの比較で体脂肪が増えたと分かる」状態",
    },
    {
        "title": "急激な体重増加や有酸素カットで「トレーニングの質」を落とす",
        "icon": "dumbbell",
        "ng": "減量期は身体が動きやすくパフォーマンスも良いが、増量で急激に体重が増えると可動域が制限されたり、フォームを取る感覚が悪くなったりしてトレーニングの質が落ちてしまう。また、オフシーズンに有酸素運動を完全にやめると、心肺機能やミトコンドリアの働き、酸素・栄養の運搬、インスリン感受性が低下し、パフォーマンスが悪化する。",
        "fix_h": "Felipe流の対策・基準",
        "steps": [
            "「体重が完全に停滞してから」カロリーを足し、その時々の体型に身体を慣らしながらフォームと可動域を維持する。",
            "オフシーズンでも有酸素運動を完全にやめない。ランナーのような持久力は不要だが、心肺機能・ミトコンドリア・酸素と栄養の運搬・インスリン感受性を良い状態に保つため、最低でも「20分 × 週4回」は継続する。",
        ],
    },
    {
        "title": "疲労管理・ディロード（休養）を軽視して追い込み続ける",
        "icon": "battery",
        "ng": "増量期は使用重量が伸びる分、筋肉だけでなく中枢神経や関節にも疲労が蓄積しやすい。疲労を抜かずにやり続けると、ストレスホルモンが増えて筋肥大効率が落ちるだけでなく、怪我やパフォーマンス低下につながる。",
        "fix_h": "Felipe流の対策・基準",
        "steps": [
            "睡眠の質やトレーニングの集中力・パンプ感が落ちてきたら、疲労蓄積のサインとして受け止める。",
            "怪我をする前に計画的なディロード（重量やセット数を落とす回復週）を取り入れ、神経系と関節をリフレッシュさせてから次の成長サイクルに入る。",
        ],
    },
    {
        "title": "消化吸収（胃腸のコンディション）を無視して無理に詰め込む",
        "icon": "stomach",
        "ng": "カロリーやタンパク質を無理やり詰め込んでも、胃腸が疲弊して消化不良を起こしていれば栄養は筋肉へ吸収されず、腹部膨満感や体脂肪の増加につながる。",
        "fix_h": "Felipe流の対策・基準",
        "steps": [
            "総カロリーや炭水化物が多いオフシーズン中は、消化負担を抑えるためにタンパク質を適量にコントロールし、1食あたりの摂取量も均等に分散させる。",
            "多品目の野菜・フルーツから様々な種類の食物繊維や消化酵素を摂取して腸内環境を整え、「しっかり消化・吸収できる量」を基準にカロリーを積み上げる。",
        ],
    },
    {
        "title": "「カロリーさえ足りればOK」とジャンクフードに頼りすぎる",
        "icon": "junk",
        "ng": "脂質と精製糖質が過剰なジャンクフード中心の増量は、体内の炎症やインスリン感受性の悪化を招き、栄養が筋肉へ運ばれにくくなって脂肪ばかりがつく原因になる。",
        "fix_h": "Felipe流の対策・基準",
        "steps": [
            "白米・オートミール・パスタ・良質なタンパク源・野菜・フルーツといった消化しやすく栄養価の高いクリーンな食材を食事のベースにする。",
            "クリーンな食事と適度な有酸素運動を組み合わせることで、増量期でもインスリン感受性を高く保ち、効率よく筋肉を増やしていく。",
        ],
    },
]
# ---------- 「たとえば」: examples based on Felipe's approach (drafts, not his quotes) ----------
EX = [
    {
        "icon": "stairs",
        "analogy": "増量は**「階段」**。一段ずつ上がれば最後まで登り切れるけど、一気に飛ぼうとすると**足を踏み外す**。",
        "note": "例：減量末期が 1日2,000kcal の場合",
        "ng": {"chips": ["2,000kcal", "→", "大会翌日から 4,000kcal"],
               "text": "弱った胃腸がさばききれず、吸収されないまま脂肪ばかりが増えていく。"},
        "ok": {"chips": ["2,000", "→", "2,400", "→", "2,700", "→", "3,000…"],
               "text": "まず＋20%。体重が1週間安定したら＋300kcal、を繰り返していく。"},
    },
    {
        "icon": "camera",
        "analogy": "体重計が教えてくれるのは**「量」**だけ。写真は**「中身」**を教えてくれる。同じ＋2kgでも、筋肉か脂肪かで意味はまったく違う。",
        "note": "例：4週間の増量ペース",
        "ng": {"chips": ["週 ＋1kg", "×", "4週", "＝", "＋4kg"],
               "text": "数字の伸びに満足。でも写真を並べると、お腹まわりがぼやけてきている。"},
        "ok": {"chips": ["週 ＋300g", "×", "4週", "＝", "約＋1.2kg"],
               "text": "カーボが増えて張り感は増したけれど、皮膚の薄さは同じ。"},
    },
    {
        "icon": "flow",
        "analogy": "心肺機能は、筋肉へ栄養を届ける**「道路」**。道が細くなれば、どれだけ食べても**荷物（栄養）は筋肉まで届かない**。",
        "note": "例：オフシーズンの1週間",
        "ng": {"chips": ["有酸素 0分", "→", "体重だけ増加"],
               "text": "身体が重くなり、可動域も狭くなる。セットの後半で動けず、トレーニングの質が落ちる。"},
        "ok": {"chips": ["20分", "×", "週4回"],
               "text": "体重が増えても動ける身体のまま。フォームと可動域をキープして質の高いトレーニングを続ける。"},
    },
    {
        "icon": "coin",
        "analogy": "疲労は**「借金」**。返さずに追い込み続けると、利息（ケガ・パフォーマンス低下）がどんどんふくらむ。ディロードは**計画的な「返済」**。",
        "note": "例：使用重量が伸びている時期",
        "ng": {"chips": ["追い込み", "→", "追い込み", "→", "追い込み", "→", "ケガ・停滞"],
               "text": "眠りが浅い、集中できない、パンプしない…そのサインを無視して突き進む。"},
        "ok": {"chips": ["トレーニング", "→", "ディロード", "→", "次の成長サイクル"],
               "text": "サインが出たら、ケガをする前に重量やセット数を落とす回復週を入れる。"},
    },
    {
        "icon": "factory",
        "analogy": "胃腸は**「工場」**。処理能力を超えて原料を運び込んでも、製品（筋肉）は増えず、**さばけない在庫（不調・脂肪）**が積み上がるだけ。",
        "note": "例：1日のタンパク質が200gの場合",
        "ng": {"chips": ["2食", "×", "100g"],
               "text": "1回で詰め込んで胃もたれ・膨満感。消化しきれず、栄養が筋肉に届かない。"},
        "ok": {"chips": ["5食", "×", "40g"],
               "text": "均等に分散して、野菜・フルーツも多品目で。「しっかり消化・吸収できる量」を積み上げる。"},
    },
    {
        "icon": "fuel",
        "analogy": "ジャンクフードで増やすのは、高性能なエンジンに**粗悪な燃料**を入れるようなもの。走りはするけど、**調子は確実に落ちていく**。",
        "note": "例：同じくらいのカロリーを摂るなら",
        "ng": {"chips": ["ハンバーガー", "＋", "ポテト", "＋", "甘いジュース"],
               "text": "脂質と精製糖質が過剰。炎症やインスリン感受性の悪化で、脂肪ばかりがつきやすい。"},
        "ok": {"chips": ["白米", "＋", "良質なタンパク源", "＋", "野菜・フルーツ"],
               "text": "消化しやすく栄養価が高い。栄養がしっかり筋肉へ運ばれる。"},
    },
]

CIRCLED = "①②③④⑤⑥"
TOTAL_SLIDES = 2 + 3 * len(P) + 1


def chrome(n, dark):
    return (f'<div class="sbar"><span class="brand">UNIÃO</span><span class="meta">BONUS 04 ／ 増量期の落とし穴</span></div>'
            f'<div class="pg">{n:02d} / {TOTAL_SLIDES:02d}</div>')


def steps_html(steps, start=1, cls=""):
    return f'<ol class="steps {cls}">' + "".join(
        f'<li><span class="sn">{i}</span><p>{e(t)}</p></li>' for i, t in enumerate(steps, start)) + '</ol>'


# ---------- slides ----------
def s_cover():
    return f'''
<section class="slide dark cover">
  <img class="bg" src="cover-felipe.jpg" alt="">
  <div class="shade"></div>
  <div class="ctext">
    <div class="eyebrow">UNIÃO 5大特典</div>
    <div class="bonus"><span class="tag">BONUS 04</span><span class="of">OF 05</span></div>
    <p class="pre">失敗しない増量のために知っておきたい</p>
    <h1>増量期の<br><span class="red">落とし穴</span></h1>
    <div class="entitle">6 PITFALLS OF THE BULK</div>
    <div class="who">IFBB PRO<b>FELIPE FUKAI</b></div>
  </div>
</section>'''


def s_index(n):
    cards = "".join(
        f'<div class="icard"><div class="iic">{icon(p["icon"])}</div><div class="inum">落とし穴{CIRCLED[i]}</div>'
        f'<p>{e(p["title"])}</p><span class="ipg">P.{3 + 3 * i:02d}</span></div>'
        for i, p in enumerate(P))
    return f'''
<section class="slide light">
  {chrome(n, False)}
  <div class="shead"><span class="kicker">INDEX</span><h2>増量期の落とし穴　6つ</h2></div>
  <div class="igrid">{cards}</div>
</section>'''


def s_problem(i, n):
    p = P[i]
    return f'''
<section class="slide dark problem">
  {chrome(n, True)}
  <div class="pl">
    <div class="pnum"><span>落とし穴</span><b>{CIRCLED[i]}</b></div>
    <h2>{e(p["title"])}</h2>
    <div class="ng"><div class="ngh">{icon("cross", "sm")}何がダメか</div><p>{e(p["ng"])}</p></div>
  </div>
  <div class="pr"><div class="bigic">{icon(p["icon"])}</div><div class="bign">0{i + 1}</div></div>
</section>'''


def fix_head(i):
    p = P[i]
    return (f'<div class="shead"><span class="kicker">落とし穴{CIRCLED[i]}　対策</span>'
            f'<h2>{e(p["fix_h"])}</h2></div>')


def visual(i):
    """Illustrations per pitfall."""
    if i == 0:
        tags = ["体脂肪率を戻す", "P 最小限 → C 追加", "＋20%", "＋300kcal", "＋300kcal を繰り返す"]
        heights = [22, 36, 52, 68, 84]
        cols = "".join(
            f'<div class="stair"><div class="blk" style="height:{h}%"><span class="bn">{k + 1}</span><span class="bt">{e(t)}</span></div></div>'
            for k, (t, h) in enumerate(zip(tags, heights)))
        return f'''<div class="stairs">{cols}
          <div class="axis"><span>減量末期</span><span class="arr">→</span><span>オフシーズン</span></div></div>'''
    if i == 1:
        return '''<div class="pace">
          <div class="pace-h">体重の増加ペース（週単位）</div>
          <div class="meter"><div class="z good">理想<b>300g程度</b></div><div class="z ok">多くても<b>500gまで</b></div><div class="z bad">急激な増加<b>NG</b></div></div>
          <div class="ticks"><span>0g</span><span>300g</span><span>500g</span><span></span></div>
        </div>'''
    if i == 2:
        week = "".join(f'<span class="d {"on" if k in (0, 2, 4, 6) else ""}">{d}</span>' for k, d in enumerate("月火水木金土日"))
        bene = [("heart", "心肺機能"), ("cell", "ミトコンドリア"), ("flow", "酸素と栄養の運搬"), ("key", "インスリン感受性")]
        bh = "".join(f'<div class="bene">{icon(a)}<span>{e(b)}</span></div>' for a, b in bene)
        return f'''<div class="cardio">
          <div class="cbig"><b>20</b><small>分</small><i>×</i><span>週</span><b>4</b><small>回</small></div>
          <div class="clab2">最低でも</div>
          <div class="week">{week}</div>
          <div class="benes">{bh}</div></div>'''
    if i == 3:
        sig = [("moon", "睡眠の質"), ("target", "集中力"), ("pump", "パンプ感")]
        sh = "".join(f'<div class="sig">{icon(a)}<span>{e(b)}</span><em>↓</em></div>' for a, b in sig)
        return f'''<div class="fatigue">
          <div class="sigs">{sh}</div>
          <div class="sigarrow">疲労蓄積のサイン</div>
          <div class="cyc"><div class="c1">{icon("dumbbell", "sm")}トレーニング</div><span>→</span>
            <div class="c2">{icon("cycle", "sm")}ディロード<small>重量やセット数を落とす回復週</small></div><span>→</span>
            <div class="c3">{icon("flame", "sm")}次の成長サイクル</div></div></div>'''
    if i == 4:
        plates = "".join(f'<div class="pl5">{icon("plate")}<span>{k + 1}</span></div>' for k in range(5))
        foods = "".join(icon(x) for x in ("leaf", "apple", "leaf", "apple"))
        return f'''<div class="digest">
          <div class="dh">1食あたりの摂取量も均等に分散</div><div class="plates">{plates}</div>
          <div class="dh">多品目の野菜・フルーツ</div><div class="fv">{foods}</div></div>'''
    if i == 5:
        clean = [("rice", "白米"), ("oat", "オートミール"), ("pasta", "パスタ"), ("fish", "良質なタンパク源"), ("leaf", "野菜"), ("apple", "フルーツ")]
        ch = "".join(f'<div class="cf">{icon(a)}<span>{e(b)}</span></div>' for a, b in clean)
        return f'''<div class="vs">
          <div class="vj">{icon("junk")}<b>ジャンクフード中心</b><span>脂質と精製糖質が過剰</span>{icon("cross", "badge")}</div>
          <div class="vc"><div class="vch">{icon("check", "sm")}クリーンな食材をベースに</div><div class="cgrid">{ch}</div></div></div>'''
    return ""


def s_fix(i, n):
    p = P[i]
    if i == 0:
        body = f'<div class="fix0">{visual(0)}{steps_html(p["steps"], cls="five")}</div>'
    elif i == 1:
        body = f'''<div class="fix2">
          <div class="col">{steps_html(p["steps"][:2])}{visual(1)}</div>
          <div class="col">{steps_html(p["steps"][2:], start=3)}
            <div class="photos">
              <div class="ph ok">{icon("camera")}<div class="ph-t">{icon("check", "sm")}OK</div><p>{e(p["ok"])}</p></div>
              <div class="ph out">{icon("camera")}<div class="ph-t">{icon("cross", "sm")}アウト</div><p>{e(p["out"])}</p></div>
            </div></div></div>'''
    else:
        body = f'<div class="fixn"><div class="col">{steps_html(p["steps"])}</div><div class="col vis">{visual(i)}</div></div>'
    return f'''
<section class="slide light fix">
  {chrome(n, False)}
  {fix_head(i)}
  {body}
</section>'''


def rich(t):
    out = e(t).split("**")
    return "".join(f"<em>{x}</em>" if k % 2 else x for k, x in enumerate(out))


def chips(items):
    return '<div class="chips">' + "".join(
        f'<span class="ar">{e(c)}</span>' if c in ("→", "×", "＝", "＋") else f'<span class="chip">{e(c)}</span>'
        for c in items) + '</div>'


def s_example(i, n):
    x = EX[i]
    return f'''
<section class="slide light example">
  {chrome(n, False)}
  <div class="shead"><span class="kicker">落とし穴{CIRCLED[i]}　たとえば</span><h2>イメージでつかむ</h2></div>
  <div class="ex">
    <div class="an"><div class="anl">たとえるなら</div><div class="anic">{icon(x["icon"])}</div><p>{rich(x["analogy"])}</p></div>
    <div class="cases">
      <div class="exn">{e(x["note"])}</div>
      <div class="case cng"><div class="case-h">{icon("cross", "sm")}よくある失敗</div>{chips(x["ng"]["chips"])}<p>{e(x["ng"]["text"])}</p></div>
      <div class="case cok"><div class="case-h">{icon("check", "sm")}Felipe流だと</div>{chips(x["ok"]["chips"])}<p>{e(x["ok"]["text"])}</p></div>
    </div>
  </div>
  <div class="exfoot">※ 例・たとえはFelipeの考え方をもとにしたイメージです</div>
</section>'''


def s_close(n):
    return f'''
<section class="slide dark closing">
  <img class="bg" src="closing-felipe.jpg" alt="">
  <div class="shade"></div>
  <div class="ctext">
    <img class="logo" src="logo.png" alt="">
    <h2>本気は、人を変える。</h2>
    <p>情熱 × 正しい努力 × 継続</p>
    <div class="who">UNIÃO｜IFBB PRO<b>FELIPE FUKAI</b></div>
  </div>
  <div class="pg">{n:02d} / {TOTAL_SLIDES:02d}</div>
</section>'''


slides = [s_cover(), s_index(2)]
n = 3
for i in range(len(P)):
    slides += [s_problem(i, n), s_fix(i, n + 1), s_example(i, n + 2)]
    n += 3
slides.append(s_close(n))

css = (HERE / "slides.css").read_text()
doc = f'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8">
<title>増量期の落とし穴｜UNIÃO</title>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700;800&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
{"".join(slides)}
</body></html>'''
(HERE / "bulk-pitfalls.html").write_text(doc)
print("built", len(slides), "slides")
