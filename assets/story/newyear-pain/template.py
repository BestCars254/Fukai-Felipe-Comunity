F='../fonts/node_modules/@fontsource/'
ff=''
for fam,sub in (('NL','latin'),('NS','japanese')):
    for w in (500,700,900): ff+=f'@font-face{{font-family:{fam};src:url({F}noto-sans-jp/files/noto-sans-jp-{sub}-{w}-normal.woff2);font-weight:{w}}}'
ff+=f'@font-face{{font-family:BC;src:url({F}barlow-condensed/files/barlow-condensed-latin-700-normal.woff2)}}@font-face{{font-family:PF;src:url({F}playfair-display/files/playfair-display-latin-700-normal.woff2)}}'
css=ff+'''
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1920px;overflow:hidden;background:#0E0B0A;color:#fff;font-family:NL,NS;font-weight:900;font-feature-settings:"palt";letter-spacing:.01em}
.s{position:absolute;inset:0;padding:0 72px;overflow:hidden}
.g{position:absolute;inset:0;pointer-events:none;opacity:.10;mix-blend-mode:overlay}
.r{color:#D8443F}.y{color:#D4A94F}
.a{position:absolute;left:72px;right:72px;white-space:nowrap}
.up{animation:up .55s cubic-bezier(.16,1,.3,1) both}
@keyframes up{from{opacity:0;transform:translateY(46px)}to{opacity:1;transform:none}}
.hit{animation:hit .32s cubic-bezier(.2,1.2,.3,1) both}
@keyframes hit{from{opacity:0;transform:scale(1.35)}to{opacity:1;transform:none}}
.in{animation:in .4s linear both}@keyframes in{from{opacity:0}to{opacity:1}}
/* 1 */
.roll{position:absolute;left:0;right:0;top:516px;display:grid;grid-template-columns:repeat(4,1fr);gap:6px}
.c{position:relative;height:290px;overflow:hidden;animation:shot .22s linear both}
@keyframes shot{0%{opacity:0}1%{opacity:1;filter:brightness(4)}100%{opacity:1;filter:none}}
.c svg{width:100%;height:100%;display:block}
.c i{position:absolute;left:14px;bottom:8px;font-style:normal;font-size:30px;font-weight:700;text-shadow:0 1px 8px #000}
.mk{position:absolute;inset:0;border:9px solid #D8443F;animation:in .15s linear both}
.dim{position:absolute;inset:0;background:#0E0B0A;animation:dim .5s linear both}@keyframes dim{from{opacity:0}to{opacity:.66}}
/* 2 */
.dots{position:absolute;left:72px;top:920px;display:grid;grid-template-columns:repeat(25,1fr);gap:9px;width:936px}
.dots b{aspect-ratio:1;border-radius:4px;background:#2A2422}.dots b.on{background:#D4A94F}
/* 3 */
.yr{position:absolute;left:72px;right:72px;height:236px;border-top:2px solid #3a322f;display:flex;align-items:center}
.yr em{font:700 212px/1 BC;font-style:normal;width:420px;color:#5b514d;letter-spacing:-.01em}
.yr span{font-size:122px}
/* 4 */
.st{position:absolute;height:12px;background:#D8443F;left:62px;top:372px;transform-origin:left;animation:st .35s cubic-bezier(.7,0,.2,1) both}
@keyframes st{from{transform:scaleX(0)}to{transform:none}}
.q{position:absolute;left:72px;right:72px;height:170px;border-bottom:3px solid #5b514d;font-size:88px;line-height:170px;white-space:nowrap}
.cur{display:inline-block;width:6px;height:84px;background:#D4A94F;vertical-align:-10px;margin-left:26px;animation:bl 1s steps(1) infinite both}
@keyframes bl{0%{opacity:1}50%{opacity:0}}
/* 5 */
.ph{position:absolute;left:0;right:0;top:300px;height:1640px;background:url(bg-gym-row.jpg) 60% 0/auto 100%;filter:grayscale(1) contrast(1.15) brightness(.62);animation:ph 7s linear both}
@keyframes ph{from{transform:scale(1.1)}to{transform:scale(1)}}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,#0E0B0A 0,#0E0B0A 15.8%,rgba(14,11,10,.25) 31%,rgba(14,11,10,.86) 47%,#0E0B0A 66%)}
.p{position:absolute;left:72px;right:72px;display:flex;align-items:baseline;justify-content:space-between;white-space:nowrap;font-size:44px;font-weight:700}
.p b{font:700 92px/1 BC;letter-spacing:0}.p small{font-size:34px;font-weight:700;margin-left:6px}
.ar{animation:ar 1s ease-in-out infinite both}@keyframes ar{0%,100%{transform:none}50%{transform:translateY(14px)}}
.logo{position:absolute;left:72px;top:176px;display:flex;align-items:center;gap:16px;font:700 34px PF;letter-spacing:.12em}.logo img{height:46px}
'''
fig='''<svg viewBox="0 0 268 290" preserveAspectRatio="xMidYMid slice"><rect width="268" height="290" fill="#2d2724"/><g stroke="#3b3330" stroke-width="3"><path d="M44 0V290M102 0V290M166 0V290M224 0V290"/></g><rect y="246" width="268" height="44" fill="#221d1b"/>
<g fill="#a2948b" stroke="#a2948b" stroke-linejoin="round" stroke-linecap="round"><ellipse cx="140" cy="58" rx="22" ry="27" stroke="none"/><path d="M129 78h22v22h-22z" stroke="none"/><path d="M92 112q48-22 96 0l-10 56q-8 26-8 48l4 80h-68l4-80q0-22-8-48z" stroke-width="6"/><path d="M192 118q20 34 14 66l-22 44" fill="none" stroke="#2d2724" stroke-width="36"/><path d="M192 120q18 34 12 64l-20 42" fill="none" stroke-width="25"/></g><g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M90 122L62 172L106 98" stroke="#2d2724" stroke-width="35"/><path d="M90 122L62 172L108 96" stroke="#a2948b" stroke-width="24"/></g><rect x="100" y="42" width="32" height="58" rx="7" fill="#0E0B0A" stroke="#6d615b" stroke-width="2"/><circle cx="110" cy="53" r="4.5" fill="#6d615b"/></svg>'''
d=lambda x:f'style="animation-delay:{x}s"'
def pos(top,size,delay,extra=''): return f'style="top:{top}px;font-size:{size}px;line-height:1.28;animation-delay:{delay}s;{extra}"'
sc=[]
cells=''.join(f'<div class="c" {d(.9+i*.13)}>{fig}<i>{i+1}月</i>'+(f'<div class="mk" {d(3.0)}></div>' if i in(0,11) else f'<div class="dim" {d(2.9)}></div>')+'</div>' for i in range(12))
sc.append((5.2,f'''<div class="a up" {pos(268,60,0,'color:#cfc6c1')}>写真フォルダを、開いてみてください。</div>
<div class="a up" {pos(372,82,.35)}>1月の自分と、12月の自分。</div><div class="roll">{cells}</div>
<div class="a hit" {pos(1428,102,3.1)}>違いは、<span class="r">どこですか？</span></div>'''))
sc.append((5.4,f'''<div class="a up" {pos(268,66,0)}>今年、ジムに行った回数。</div>
<div class="a in" style="top:350px;font:700 500px/1 BC;letter-spacing:-.02em;left:58px"><span id="n">250</span><span style="font:900 130px NS;letter-spacing:0;margin-left:14px">回</span></div>
<div class="a in" {pos(846,38,.2,'font-weight:700;color:#a2948b')}>週5回 × 50週の場合</div>
<div class="dots" id="d">{'<b></b>'*250}</div>
<div class="a up" {pos(1352,80,2.5)}>変わったのは、</div>
<div class="a hit" {pos(1452,104,3.2)}>プロテインの味<span class="r">だけ。</span></div>'''))
rows=''
for i,(y,t) in enumerate((('2024','結果'),('2025','身体'),('2026','エゴ'))):
    rows+=f'<div class="yr hit" style="top:{290+i*236}px;animation-delay:{.2+i*.75}s"><em>{y}</em><span><span class="r">同じ</span>{t}</span></div>'
rows+=f'<div class="yr up" style="top:{290+3*236}px;animation-delay:2.7s;border-bottom:2px solid #3a322f"><em style="color:#fff">2027</em><span class="cur" style="height:120px;width:8px;margin:0"></span></div>'
sc.append((5.4,rows+f'<div class="a up" {pos(1310,76,3.3)}>2027年も、</div><div class="a hit" {pos(1404,108,3.8)}>それを続けますか？</div>'))
qs=''.join(f'<div class="q up" style="top:{872+i*182}px;animation-delay:{3.1+i*.5}s"><span class="r">なぜ、</span>{t}<span class="cur"></span></div>' for i,t in enumerate(('その種目？','その重量？','そのフォーム？')))
sc.append((6.6,f'''<div class="a up" {pos(312,96,0,'left:42px')}><span id="b">「基本はできている」</span></div><div class="st" id="st" {d(.9)}></div>
<div class="a hit" {pos(480,118,1.35)}>できている気に</div><div class="a hit" {pos(630,118,1.6)}>なっている<span class="r">だけ。</span></div>{qs}
<div class="a up" {pos(1472,82,4.9)}>3つとも、<span class="y">答えられますか？</span></div>'''))
def p(top,l,v,dl,st=''): return f'<div class="p up" style="top:{top}px;animation-delay:{dl}s;{st}"><span>{l}</span><span>{v}</span></div>'
sc.append((7.0,f'''<div class="ph"></div><div class="sh"></div><div class="logo in"><img src="logo-ff-dark.png">UNIÃO</div>
<div class="a up" {pos(268,74,0)}>足りないのは、努力じゃない。</div><div class="a hit" {pos(380,150,.7,'left:28px')}>「<span class="r">なぜ？</span>」です。</div>
{p(858,'パーソナル','<b>¥10,000</b><small>前後 / 1回</small>',1.6,'color:#a2948b')}{p(968,'IFBB PRO のパーソナル','<b>¥15,000</b><small>〜 / 1回</small>',2.0,'color:#a2948b')}
<div class="a in" style="top:1086px;height:2px;background:#5b514d;animation-delay:2.4s"></div>
<div class="p hit" style="top:1112px;animation-delay:2.6s"><span style="font-size:54px;font-weight:900">UNIÃO</span><span class="y"><b style="font-size:178px">¥3,990</b><small style="font-size:44px">/ 最初の1ヶ月</small></span></div>
<div class="a up" {pos(1312,40,3.1,'font-weight:700')}>月額プラン 初月50%OFF（税込・通常 ¥7,980）</div>
<div class="a up" {pos(1376,60,3.5)}><span class="r">年末年始キャンペーン 1月3日まで</span></div>
<div class="a up" style="top:1484px;animation-delay:3.9s"><svg class="ar" width="60" height="60" viewBox="0 0 60 60" style="display:block;margin:auto"><path d="M8 20l22 22 22-22" fill="none" stroke="#fff" stroke-width="8"/></svg></div>'''))
noise='<svg class="g" width="1080" height="1920"><filter id="f"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2"/></filter><rect width="1080" height="1920" filter="url(#f)"/></svg>'
js='''const D=%s;window.seek=t=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000});const n=document.getElementById('n');if(n){const k=Math.min(1,Math.max(0,(t-.4)/1.8)),v=Math.round(250*(1-Math.pow(1-k,2.2)));n.textContent=v;[...document.querySelectorAll('#d b')].forEach((e,i)=>e.className=i<v?'on':'')}
const b=document.getElementById('b');if(b)document.getElementById('st').style.width=(b.getBoundingClientRect().width-10)+'px'};'''
for i,(dur,h) in enumerate(sc,1): open(f's{i}.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style><div class="s">{h}</div>{noise}<script>{js%dur}</script>')
import json;json.dump([x[0] for x in sc],open('dur.json','w'))
