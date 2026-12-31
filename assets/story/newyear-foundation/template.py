F='../fonts/node_modules/@fontsource/'
ff=''
for fam,sub in (('NL','latin'),('NS','japanese')):
    for w in (500,700,900): ff+=f'@font-face{{font-family:{fam};src:url({F}noto-sans-jp/files/noto-sans-jp-{sub}-{w}-normal.woff2);font-weight:{w}}}'
ff+=f'@font-face{{font-family:PF;src:url({F}playfair-display/files/playfair-display-latin-700-normal.woff2)}}'
css=ff+'''*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1920px;overflow:hidden;color:#fff;font-family:NL,NS;font-weight:900;font-feature-settings:"palt";letter-spacing:.01em}
.k{background:#0E0B0A}
.a{position:absolute;left:76px;right:76px;white-space:nowrap}
.r{color:#E04A44}.y{color:#D4A94F}.m{color:#cfc6c1}
.bg{position:absolute;inset:0;background-size:cover;filter:grayscale(1) contrast(1.1)}
.sh{position:absolute;inset:0}
.g{position:absolute;inset:0;opacity:.09;mix-blend-mode:overlay}
.logo{position:absolute;left:76px;top:190px;display:flex;align-items:center;gap:14px;font:700 32px PF;letter-spacing:.12em}.logo img{height:44px}
.row{position:absolute;left:76px;right:76px;height:132px;border-bottom:2px solid #423833;display:flex;align-items:center;justify-content:space-between;font-size:62px;white-space:nowrap}
.row span:last-child{color:#a2948b;font-size:52px}
.q{position:absolute;left:76px;border-left:10px solid #5b514d;padding-left:30px;height:100px;line-height:100px;font-size:56px;color:#cfc6c1;white-space:nowrap}
.li{position:absolute;left:76px;font-size:54px;line-height:82px;white-space:nowrap;display:flex;align-items:center;gap:26px}.li:before{content:"";width:18px;height:18px;background:#D4A94F}
.t{text-shadow:0 2px 22px rgba(0,0,0,.85)}
.th{position:absolute;left:150px;width:780px;top:786px;border-radius:18px;overflow:hidden;border:2px solid #5b514d}.th img{width:100%;display:block}
.pl{position:absolute;right:26px;bottom:26px;width:104px;height:104px;border-radius:50%;background:#C23A36;display:grid;place-items:center}
'''
def a(top,size,t,cls='',st=''): return f'<div class="a {cls}" style="top:{top}px;font-size:{size}px;line-height:1.36;{st}">{t}</div>'
logo='<div class="logo"><img src="logo.png">UNIÃO</div>'
P={}
P['01']=f'''<div class="bg" style="background-image:url(row.jpg);background-position:62% 0;filter:grayscale(1) contrast(1.15) brightness(.8)"></div><div class="sh" style="background:linear-gradient(180deg,rgba(14,11,10,.72),rgba(14,11,10,.5) 45%,rgba(14,11,10,.88) 62%)"></div>
{a(290,62,'トレーニング歴が長くなるほど、','t')}{a(376,88,'<span class="r">見直さなくなる</span>ものが<br>あります。','t')}
{a(712,56,'皆さんは、自分のトレーニングの','t m')}{a(790,96,'<span class="y">基礎</span>に自信が<br>ありますか？','t')}'''
rows=''.join(f'<div class="row" style="top:{452+i*132}px"><span>{x}</span><span>{y}</span></div>' for i,(x,y) in enumerate((('新しい種目を','探す。'),('新しいトレーニング法を','試す。'),('セット数を','増やす。'),('重量を','増やす。'))))
P['02']=a(286,78,'デカくならなくなると、')+rows+a(1066,60,'でも、そもそも<br>今やっている種目を','m')+a(1252,104,'<span class="r">どこまで正確に</span><br>できていますか？')
qs=''.join(f'<div class="q" style="top:{690+i*122}px">{x}</div>' for i,x in enumerate(('「そんなことはもう知っている」','「この種目は何年もやっている」','「基礎はもうできている」')))
P['03']=a(280,64,'成長を邪魔するのは、','m')+a(366,92,'時に自分の')+a(470,150,'<span class="r">エゴ</span><span style="font-size:92px">です。</span>',st='line-height:1.2')+qs+a(1082,54,'そう思った瞬間から、<br>自分のトレーニングを疑わなくなる。','m')+f'<div class="a" style="top:1268px;height:6px;width:120px;background:#D4A94F"></div>'+a(1300,72,'<span class="y">知っていること</span>と、<br><span class="y">できていること</span>は<br>全く違います。')
t4=a(640,58,'僕は<span class="y">IFBB PRO</span>になった今でも、','t')+a(722,82,'基礎を何度も<br>見直しています。','t')
for i,x in enumerate(('足の位置。','骨盤の角度。','負荷の方向。','筋肉の収縮と伸張。','1レップのコントロール。')): t4+=f'<div class="li t" style="top:{974+i*82}px">{x}</div>'
t4+=a(1424,72,'上級者になるほど、<br><span class="r">基礎の解像度が上がる。</span>','t')
sh4='<div class="sh" style="background:linear-gradient(180deg,rgba(14,11,10,.35),rgba(14,11,10,.05) 14%,rgba(14,11,10,.12) 26%,rgba(14,11,10,.8) 38%,rgba(14,11,10,.9) 60%,rgba(14,11,10,.93))"></div>'
P['04']='<div class="bg" style="background-image:url(p4.jpg);background-position:0 0;filter:grayscale(1) contrast(1.1) brightness(.88)"></div>'+sh4+t4
P['04x']=sh4+t4
P['05']=logo+a(272,62,'あなたがすでに知っている種目に、','m')+a(358,84,'<span class="r">まだ知らないこと</span>が<br>あるかもしれない。')+a(616,45,'UNIÃOでは、誰もが知っている種目を、<br>IFBB PROの視点から徹底的に解説しています。',st='font-weight:700;line-height:1.5')+'<div class="th"><img src="les.png"><div class="pl"><svg width="48" height="48" viewBox="0 0 60 60"><path d="M16 8l36 22-36 22z" fill="#fff"/></svg></div></div>'+a(1244,52,'まずは、自分のサイドレイズと<br>比較してみてください。',st='line-height:1.4')+a(1556,46,'<span class="y">1/3まで初月50%OFFキャンペーン開催中。</span><br><span style="font-size:28px;font-weight:500;color:#cfc6c1">※月額プランが対象です</span>',st='text-align:center;line-height:1.4')
opt=lambda y,x:f'<div style="position:absolute;left:44px;right:44px;top:{y}px;height:92px;border:2px solid #5b514d;border-radius:12px;padding:0 30px;line-height:88px;font-size:42px;font-weight:700">{x}</div>'
P['05b']=logo+a(272,62,'「基礎はもうできている」','m')+a(362,104,'その基礎、<br>本当に<span class="r">できて<br>いますか？</span>')+'<div style="position:absolute;left:76px;right:76px;top:830px;height:500px;background:#1A1513;border:2px solid #D4A94F;border-radius:18px"><div class="y" style="position:absolute;left:44px;top:32px;font-size:34px">Q1</div><div style="position:absolute;left:44px;top:80px;font-size:41px;line-height:1.4;white-space:nowrap">「正しいフォーム」とは？</div>'+opt(158,'トップ選手が実践しているフォーム')+opt(268,'自分の骨格と、狙う筋肉に合ったフォーム')+opt(378,'可動域を最大まで使えるフォーム')+'</div>'+a(1368,45,'<span class="y">全10問・約2分。</span>現役IFBB PROの基準で診断。')+a(1610,42,'<span class="y">1/3まで初月50%OFFキャンペーン開催中。</span><br><span style="font-size:28px;font-weight:500;color:#cfc6c1">※月額プランが対象です</span>',st='text-align:center;line-height:1.4')
noise='<svg class="g" width="1080" height="1920"><filter id="f"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2"/></filter><rect width="1080" height="1920" filter="url(#f)"/></svg>'
for k,h in P.items(): open(f's{k}.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style><body class="{"" if k=="04x" else "k"}">{h}{"" if k=="04x" else noise}')
