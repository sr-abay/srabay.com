import re, json
import pathlib
W=str(pathlib.Path(__file__).resolve().parent.parent)+'/'
news=open(W+'news.html').read()
base_head=news[:news.index('</head>')]
# strip page-specific title/search meta
def head(title, search, extra_css, prefix=''):
    h=re.sub(r'<title>[^<]*</title>',f'<title>{title}</title>',base_head)
    h=re.sub(r'<meta name="claude:search" content="[^"]*">',f'<meta name="claude:search" content="{search}">',h)
    h=h.replace('</style>',extra_css+'\n</style>')
    return h+'</head>\n<body>\n'
def nav(prefix,active):
    items=[('About','index.html#about'),('Experience','index.html#experience'),('Publications','index.html#publications'),('Skills','index.html#skills'),('News','news.html'),('Blog','blog.html'),('Contact','index.html#contact')]
    a=''.join(f'<a href="{prefix}{u}"'+(' aria-current="page" style="color:var(--lime)"' if n==active else '')+f'>{n}</a>' for n,u in items)
    return f'''<nav><div class="wrap">
  <a class="me" href="{prefix}index.html">SRABAY<b>.</b></a>
  <span class="links-n">{a}</span>
</div></nav>
'''
def foot(prefix):
    return f'''<footer class="band"><div class="wrap">
  <p class="small" style="margin-top:0;border-top:0;padding-top:0">© 2026 Shree Ram Abayankar Balaji · <a href="{prefix}index.html">Home</a> · <a href="{prefix}blog.html">Blog</a> · <a href="mailto:srabay16@gmail.com">srabay16@gmail.com</a></p>
</div></footer>
'''
POSTCSS='''.post{max-width:820px;margin:0 auto}
.post .back{display:inline-block;color:var(--mute);text-decoration:none;font-size:15px;margin-bottom:26px}
.post .back:hover{color:var(--lime)}
.post .meta{color:var(--lime);font-size:15px;margin-bottom:14px}
.post h1{font-size:clamp(32px,4.6vw,54px);margin-bottom:22px}
.post .lede{font-size:clamp(18px,1.8vw,21px);color:#d6dae0;margin-bottom:30px}
.post p{font-size:17px;line-height:1.7;color:#d6dae0}
.post h2{font-size:clamp(24px,2.6vw,32px);margin:54px 0 18px}
.post figure{margin:30px 0}
.post figure img{display:block;width:100%;height:auto;border-radius:14px;border:1px solid var(--rule)}
.post figcaption{color:var(--mute);font-size:14px;margin-top:10px}
.wide{max-width:1240px;margin-inline:auto}
.draft{border:1px dashed #3a4250;border-radius:10px;padding:12px 16px;color:var(--mute);font-size:14px;margin:0 0 30px}
.figs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,170px),1fr));border-top:1px solid var(--rule);margin:30px 0}
.figs div{padding:18px 16px 22px 0;border-bottom:1px solid var(--rule)}
.figs b{display:block;font-family:Archivo,sans-serif;font-stretch:125%;font-weight:800;font-size:clamp(30px,3.4vw,44px);color:var(--lime);line-height:1;margin-bottom:6px}
.figs span{color:var(--mute);font-size:14px}
.team{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 24px}
.team span{border:1px solid #2a3140;border-radius:999px;padding:5px 14px;font-size:15px}
.team span.me{border-color:var(--lime);color:var(--lime)}
.related{display:block;border:1px solid var(--rule);border-radius:14px;padding:20px 22px;text-decoration:none;background:var(--bg2);margin-top:14px}
.related:hover{border-color:var(--lime);color:inherit}
.related small{display:block;color:var(--mute);margin-bottom:4px}
.related b{font-size:18px}
.related em{display:block;font-style:normal;color:var(--blue2);margin-top:8px;font-weight:600}
'''
# ---------- CyberForce post ----------
cf=head('CyberForce 2023 · Shree Ram Abayankar Balaji','Blog post about a university team competing in a national defensive cybersecurity competition run by the U.S. Department of Energy. It covers the team, the competition format and the result, with a team photo. Black page with acid lime accents.',POSTCSS)
cf+=nav('../','Blog')+'''<main class="band"><article class="post">
  <a class="back" href="../blog.html">← All posts</a>
  <div class="meta">November 2023 · Competition</div>
  <h1>UND CyberHawks at the DOE CyberForce® Competition</h1>
  <p class="lede">Our four-person graduate team took on 102 other teams from 75 colleges in the U.S. Department of Energy’s national defensive cybersecurity competition, and placed 48th.</p>
  <figure><img src="../img/blog/cyberforce-2023.webp" width="1600" height="1200" alt="The four UND CyberHawks team members in CyberForce Competition shirts in front of a U.S. Department of Energy backdrop"><figcaption>Team UND CyberHawks at the CyberForce Program, 2023.</figcaption></figure>
  <p>We’re happy to share that our team from the University of North Dakota took part in the CyberForce® Program, a national cybersecurity competition hosted by the U.S. Department of Energy (DOE) and supported by Argonne National Laboratory (ANL) and Pacific Northwest National Laboratory (PNNL).</p>
  <div class="figs"><div><b>48th</b><span>Final placement</span></div><div><b>103</b><span>Teams competing</span></div><div><b>75</b><span>Colleges represented</span></div><div><b>1</b><span>Day of live competition</span></div></div>
  <h2>The team</h2>
  <p>UND CyberHawks was made up of four graduate students:</p>
  <div class="team"><span>Akshay Ram Ramchandar</span><span class="me">Shree Ram Abayankar Balaji</span><span>Barathwaja Subash Chandar</span><span>Niroop Sugunaraj</span></div>
  <h2>How the competition works</h2>
  <p>CyberForce challenges teams to apply their cybersecurity expertise in realistic scenarios built around red team attack chains. The live competition itself runs for a single day, but the work starts well before that.</p>
  <p>In the days leading up to it, each team prepares and submits deliverables, including documentation, a video briefing and vulnerability assessments, and hardens the environment it will have to defend. On competition day, teams defend their systems against live cyberattacks, respond to and resolve anomalies, and keep strengthening their infrastructure under pressure.</p>
  <p>Along the way we also got to network with other cybersecurity students and professionals and learn from their experience.</p>
  <h2>Looking back</h2>
  <p>We are proud of the result and grateful for the support we received from our peers, our mentors and UND. Congratulations to every team for their performance and sportsmanship. CyberForce is an excellent way to grow as cybersecurity professionals and to contribute to the field, and we look forward to competing again.</p>
</article></main>
'''+foot('../')+'</body>\n</html>\n'
open(W+'blog/cyberforce-2023.html','w').write(cf)

c24={'CO':17,'CT':1,'FL':2,'GA':6,'IA':1,'IL':7,'IN':5,'KS':1,'MD':3,'MN':1,'ND':23,'NE':4,'NH':1,'NV':2,'NY':15,'PA':7,'SD':3,'TX':7,'UT':4,'VA':1}
c25={'AZ':2,'CO':18,'CT':3,'DE':1,'FL':15,'GA':7,'IL':18,'IN':12,'LA':4,'MD':4,'MI':2,'MN':1,'MO':10,'MS':4,'ND':23,'NE':14,'NH':6,'NJ':5,'NV':1,'NY':1,'OH':5,'PA':23,'SD':34,'TX':9,'UT':6,'VA':4}
CTFCSS=POSTCSS+'''.yr{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px 40px;align-items:start;margin:24px 0 10px}
.tiles{display:grid;grid-template-columns:repeat(11,minmax(0,1fr));gap:4px}
.tile{aspect-ratio:1;border-radius:5px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:11px;line-height:1.1;color:#7d8590;background:#12151b;border:1px solid #1c2129}
.tile b{font-weight:600;font-size:12px}
.tile.on{color:#000;border-color:transparent}
.tile.on i{font-style:normal;font-size:11px;font-weight:600;opacity:.75}
.scale{display:flex;align-items:center;gap:10px;color:var(--mute);font-size:13px;margin-top:12px}
.scale span{flex:1;height:8px;border-radius:4px;background:linear-gradient(90deg,color-mix(in srgb,var(--lime) 28%,#12151b),var(--lime))}
.top{list-style:none;margin:0;padding:0}
.top li{display:grid;grid-template-columns:8.5em minmax(0,1fr) 2.6em;gap:10px;align-items:center;padding:7px 0;border-bottom:1px solid var(--rule);font-size:15px}
.top .b{height:10px;border-radius:5px;background:var(--blue)}
.top .n{text-align:right;font-variant-numeric:tabular-nums;color:var(--ink)}
.top li:first-child .b{background:var(--lime)}
.world{position:relative;border:1px solid var(--rule);border-radius:14px;background:#0b0d11;padding:10px}
.world svg{display:block;width:100%;height:auto}
.world path{stroke:#07080a;stroke-width:.4;fill:#1a1e26}
.world path.on{cursor:pointer}
.world path.on:hover{stroke:#fff;stroke-width:.8}
#tip{position:absolute;pointer-events:none;background:#0e1014;border:1px solid #333a44;border-radius:6px;padding:5px 10px;font-size:13px;opacity:0;white-space:nowrap}
.grow{margin:20px 0 8px}
.grow div{display:grid;grid-template-columns:9.5em minmax(0,1fr);gap:12px;align-items:center;margin-bottom:10px;font-size:15px}
.grow .bar{height:30px;border-radius:6px;background:var(--blue);display:flex;align-items:center;justify-content:flex-end;padding-right:10px;color:#fff;font-weight:600;font-size:14px;white-space:nowrap}
.grow .bar.l{background:var(--lime);color:#000}
@media(max-width:760px){.yr{grid-template-columns:minmax(0,1fr)}.tile{font-size:9px}.tile b{font-size:10px}.tile.on i{font-size:9px}}
'''
LAYOUT={'AK':(0,0),'ME':(10,0),'WI':(5,1),'VT':(9,1),'NH':(10,1),'WA':(0,2),'ID':(1,2),'MT':(2,2),'ND':(3,2),'MN':(4,2),'IL':(5,2),'MI':(6,2),'NY':(8,2),'MA':(9,2),'OR':(0,3),'NV':(1,3),'WY':(2,3),'SD':(3,3),'IA':(4,3),'IN':(5,3),'OH':(6,3),'PA':(7,3),'NJ':(8,3),'CT':(9,3),'RI':(10,3),'CA':(0,4),'UT':(1,4),'CO':(2,4),'NE':(3,4),'MO':(4,4),'KY':(5,4),'WV':(6,4),'VA':(7,4),'MD':(8,4),'DE':(9,4),'AZ':(1,5),'NM':(2,5),'KS':(3,5),'AR':(4,5),'TN':(5,5),'NC':(6,5),'SC':(7,5),'DC':(8,5),'OK':(3,6),'LA':(4,6),'MS':(5,6),'AL':(6,6),'GA':(7,6),'HI':(0,7),'TX':(3,7),'FL':(8,7)}
NAMES={'AK':'Alaska','AL':'Alabama','AR':'Arkansas','AZ':'Arizona','CA':'California','CO':'Colorado','CT':'Connecticut','DC':'District of Columbia','DE':'Delaware','FL':'Florida','GA':'Georgia','HI':'Hawaii','IA':'Iowa','ID':'Idaho','IL':'Illinois','IN':'Indiana','KS':'Kansas','KY':'Kentucky','LA':'Louisiana','MA':'Massachusetts','MD':'Maryland','ME':'Maine','MI':'Michigan','MN':'Minnesota','MO':'Missouri','MS':'Mississippi','MT':'Montana','NC':'North Carolina','ND':'North Dakota','NE':'Nebraska','NH':'New Hampshire','NJ':'New Jersey','NM':'New Mexico','NV':'Nevada','NY':'New York','OH':'Ohio','OK':'Oklahoma','OR':'Oregon','PA':'Pennsylvania','RI':'Rhode Island','SC':'South Carolina','SD':'South Dakota','TN':'Tennessee','TX':'Texas','UT':'Utah','VA':'Virginia','VT':'Vermont','WA':'Washington','WI':'Wisconsin','WV':'West Virginia','WY':'Wyoming'}
MAXC=max(max(c24.values()),max(c25.values()))
def tiles(c):
    cells=[]
    for st,(x,y) in LAYOUT.items():
        n=c.get(st,0)
        if n:
            pct=28+int(72*(n/MAXC)**0.6)
            cells.append(f'<div class="tile on" style="grid-column:{x+1};grid-row:{y+1};background:color-mix(in srgb,var(--lime) {pct}%,#12151b)" title="{NAMES[st]}: {n} participant{"s" if n>1 else ""}"><b>{st}</b><i>{n}</i></div>')
        else:
            cells.append(f'<div class="tile" style="grid-column:{x+1};grid-row:{y+1}" title="{NAMES[st]}: none"><b>{st}</b></div>')
    return '<div class="tiles" role="img" aria-label="Tile map of U.S. states shaded by number of participants">'+''.join(cells)+'</div><div class="scale">1<span></span>'+str(MAXC)+' participants</div>'
def top(c,k=6):
    items=sorted(c.items(),key=lambda x:-x[1])[:k];m=items[0][1]
    return '<ol class="top">'+''.join(f'<li><span>{NAMES[s]}</span><span class="b" style="width:{v/m*100:.0f}%"></span><span class="n">{v}</span></li>' for s,v in items)+'</ol>'
s24,s25=sum(c24.values()),sum(c25.values())
IMG='style="width:100%;border-radius:14px;border:1px solid var(--rule)"'
def fig(src,alt,cap,extra=''):
    return f'<figure><img src="{src}" alt="{alt}" {IMG[:-1]}{extra}"><figcaption>{cap}</figcaption></figure>'
def series(cur):
    yrs=[('ctf-2024.html','2024','First edition'),('ctf-2025.html','2025','The big leap'),('ctf-2026.html','2026','Going global')]
    return '<div class="series"><span class="mute">The CyberHawks CTF series</span>'+''.join(f'<a href="{u}"'+(' aria-current="page"' if y==cur else '')+f'><b>{y}</b> {t}</a>' for u,y,t in yrs)+'</div>'
SERCSS=CTFCSS+""".series{display:flex;flex-wrap:wrap;gap:8px 10px;align-items:center;margin:0 0 30px;font-size:15px}
.series a{border:1px solid #2a3140;border-radius:999px;padding:6px 14px;text-decoration:none}
.series a:hover{border-color:var(--lime)}
.series a[aria-current]{background:var(--lime);color:#000;border-color:var(--lime)}
.series a b{font-weight:700}
.thanks{display:flex;flex-wrap:wrap;gap:8px;margin:4px 0 20px}
.thanks span{border:1px solid #2a3140;border-radius:999px;padding:5px 14px;font-size:15px}
.cats{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 20px}
.cats span{font:500 14px "JetBrains Mono",monospace;color:var(--blue2);border:1px solid color-mix(in srgb,var(--blue) 45%,transparent);border-radius:6px;padding:4px 11px}
.post .yr{margin:24px 0}
.post .tiles{max-width:560px}
"""
def page(fname,title,search,meta,h1,body,script=''):
    html=head(title+' · Shree Ram Abayankar Balaji',search,SERCSS)+nav('../','Blog')+f"""<main class="band"><article class="post">
  <a class="back" href="../blog.html">← All posts</a>
  <div class="meta">{meta}</div>
  <h1>{h1}</h1>
{body}
</article></main>
"""+foot('../')+script+'</body>\n</html>\n'
    open(W+'blog/'+fname,'w').write(html)

# ---- 2024 ----
page('ctf-2024.html','CTF 2024: bringing a national CTF to UND','Blog post about launching the first national student Capture the Flag competition at a university, held with an IEEE symposium in 2024. Shows key figures, a tile map of participants by U.S. state, the winning team and event photos. Black page with acid lime accents.',
'October 28–29, 2024 · Event organizing','CTF 2024: bringing a national CTF to UND',
f"""  {series('2024')}
  <p class="lede">At IEEE CARS 2024, organized by UND CEM C2SR, we hosted the first-ever UND CyberHawks National Capture the Flag. It was the first time a national CTF of this kind came to UND, and it exceeded all our expectations.</p>
  {fig('../img/blog/ctf-2024.webp','Group photo of 2024 CTF finalists and organizers under the Welcome to the UND CyberHawks National Capture the Flag Finals screen','Finalists and organizers at the first UND CyberHawks National CTF.')}
  <div class="figs"><div><b>1st</b><span>Edition at UND</span></div><div><b>{s24}</b><span>Participants</span></div><div><b>{len(c24)}</b><span>States represented</span></div><div><b>$1,000</b><span>College first prize</span></div></div>
  <h2>Starting something new</h2>
  <p>Teams from universities and high schools took on a series of unique cybersecurity challenges, and showed remarkable problem-solving skills, teamwork and technical expertise. Watching that talent in action was inspiring, and I’m proud to have helped lay the foundation for future competitions.</p>
  <h2>Who came</h2>
  <p>Players travelled or connected from {len(c24)} states. North Dakota sent the most, followed by Colorado and New York.</p>
  <div class="yr"><div>{tiles(c24)}</div><div><p class="mute" style="margin-top:0">Top states by participants</p>{top(c24)}</div></div>
  <h2>The winners</h2>
  {fig('../img/blog/cars-2024-award.webp','Team SegfaultRPI receiving the 2024 first place award on stage at IEEE CARS','College-level first place: SegfaultRPI (Adam Todd, Devin Ross, Bulmaro Nava-Camal) from Rensselaer Polytechnic Institute, $1,000.',';aspect-ratio:4/3;object-fit:cover;object-position:50% 78%')}
  <h2>Thank you</h2>
  <p>A heartfelt thank you to everyone who participated and helped make this event a success. Special thanks to my advisor, Dr. Prakash Ranganathan, for the opportunity and the space to grow. It was a pleasure to work with Jamie Maguire from Highpoint Networks and Roman Bohuk from MetaCTF.</p>
  <div class="thanks"><span>Dr. Prakash Ranganathan</span><span>Jamie Maguire, Highpoint Networks</span><span>Roman Bohuk, MetaCTF</span><span>UND CEM C2SR</span></div>
  <p>Here’s to growing these initiatives and inspiring the next generation of security talent.</p>""")

# ---- 2025 ----
page('ctf-2025.html','CTF 2025: the big leap','Blog post about the second year of a national student Capture the Flag competition held with an IEEE symposium in 2025. Shows team counts, a tile map of participants by U.S. state and a large group photo. Black page with acid lime accents.',
'October 2025 · Event organizing','CTF 2025: the big leap',
f"""  {series('2025')}
  <p class="lede">For the 5th IEEE Cyber Awareness and Research Symposium, I served as lead coordinator of the UND CyberHawks National CTF. In its second year the event roughly doubled, bringing together universities and high schools from across the country.</p>
  {fig('../img/blog/ctf-2025.webp','Large group photo of 2025 CTF finalists under the 2025 UND CyberHawks National Capture the Flag Finals sponsor screen','The 2025 finals, with our sponsors on screen.')}
  <div class="figs"><div><b>100</b><span>Registered teams</span></div><div><b>93</b><span>University teams</span></div><div><b>7</b><span>High school teams</span></div><div><b>22</b><span>States</span></div></div>
  <h2>A bigger, younger field</h2>
  <p>We opened registration to high school teams alongside universities. By September 22, 2025, 93 university teams and 7 high school teams from 22 states had signed up, with 255 participants in total.</p>
  <p>The competition itself was a tremendous success. Students worked together on real-world cybersecurity challenges that tested collaboration, creativity and critical thinking, and watching them learn and sharpen their problem-solving as the day went on was exciting.</p>
  <h2>Where players came from</h2>
  <p>South Dakota led with 34 participants, ahead of North Dakota and Pennsylvania with 23 each.</p>
  <div class="yr"><div>{tiles(c25)}</div><div><p class="mute" style="margin-top:0">Top states by participants</p>{top(c25)}</div></div>
  <div class="grow">
    <div><span>2024</span><span class="bar" style="width:{s24/s25*100:.0f}%">{s24}</span></div>
    <div><span>2025</span><span class="bar l" style="width:100%">{s25}</span></div>
  </div>
  <p class="mute" style="font-size:15px">Participants by state in our event data, 2024 compared with 2025.</p>
  <h2>A finish worth watching</h2>
  <p>The last ten minutes were a full-on thriller, with teams racing against the clock to claim the top spot.</p>
  <h2>Thank you</h2>
  <p>A big thank you to the MetaCTF team, Roman Bohuk and Nikola Bura, to our organizing team, to every volunteer who made the event possible, and to every participant who gave their best. Your passion for cybersecurity keeps making this community stronger.</p>
  <div class="thanks"><span>Roman Bohuk, MetaCTF</span><span>Nikola Bura, MetaCTF</span><span>Organizing team and volunteers</span><span>UND CEM C2SR</span></div>
  <p>Next goal: bigger, more exciting and more impactful competitions that help shape tomorrow’s defenders.</p>""")

# ---- 2026 ----
WSCRIPT=r"""<script>
{
const box=document.getElementById("world"),tip=document.getElementById("tip"),topw=document.getElementById("topw");
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const short={"United States of America":"United States"};
fetch("../data/world-2026.json").then(r=>r.json()).then(d=>{
  const max=Math.max(...Object.values(d.counts));
  const fill=n=>`color-mix(in srgb, #c6ff1a ${Math.round(30+70*Math.pow(n/max,.45))}%, #1a1e26)`;
  box.insertAdjacentHTML("beforeend",`<svg viewBox="${esc(d.vb)}" role="img" aria-label="World map of 2026 qualifier teams by country">${d.paths.map(([n,p])=>{const c=d.counts[n];return `<path d="${esc(p)}" data-n="${esc(short[n]||n)}" data-c="${c||0}" ${c?`class="on" style="fill:${fill(c)}"`:""}></path>`}).join("")}</svg>`);
  const items=Object.entries(d.counts).sort((a,b)=>b[1]-a[1]).slice(0,8),m=items[0][1];
  topw.innerHTML=items.map(([n,v])=>`<li><span>${esc(short[n]||n)}</span><span class="b" style="width:${(v/m*100).toFixed(0)}%"></span><span class="n">${v}</span></li>`).join("");
  box.addEventListener("mousemove",e=>{const p=e.target.closest("path.on");if(!p){tip.style.opacity=0;return}const r=box.getBoundingClientRect();tip.textContent=`${p.dataset.n}: ${p.dataset.c} team${p.dataset.c>1?"s":""}`;tip.style.left=(e.clientX-r.left+12)+"px";tip.style.top=(e.clientY-r.top+12)+"px";tip.style.opacity=1});
  box.addEventListener("mouseleave",()=>tip.style.opacity=0);
}).catch(()=>{box.insertAdjacentHTML("beforeend",'<p class="mute" style="padding:20px">213 teams from 43 countries. The map could not load.</p>')});
}
</script>
"""
page('ctf-2026.html','CTF 2026: 213 teams, 43 countries, one final','Blog post about the third year of a national student Capture the Flag competition, whose online qualifiers drew teams from dozens of countries before an in-person final. Shows an interactive world map of teams by country, key figures, challenge categories and photos. Black page with acid lime accents.',
'October 26, 2026 · Event organizing','CTF 2026: 213 teams, 43 countries, one final',
f"""  {series('2026')}
  <p class="lede">The UND CyberHawks National CTF 2026 is a wrap. This year the qualifiers went global on Hack The Box, and the in-person final, part of IEEE CARS 2026 (the 6th IEEE Cyber Awareness and Research Symposium), was the biggest competition I’ve had the privilege of coordinating.</p>
  <div class="figs"><div><b>213</b><span>Qualifier teams</span></div><div><b>43</b><span>Countries</span></div><div><b>60</b><span>Finalist teams</span></div><div><b>34</b><span>Institutions in the final</span></div></div>
  <h2>Qualifiers: our biggest yet</h2>
  <p>The 2026 qualifiers ran online on Hack The Box. 95 teams came from the U.S., and the rest from India, Morocco, Brazil, South Korea and 38 other countries.</p>
  <div class="yr" style="grid-template-columns:minmax(0,1.5fr) minmax(0,1fr)"><div class="world" id="world"><div id="tip" role="status"></div></div><div><p class="mute" style="margin-top:0">Top countries by qualifier teams</p><ol class="top" id="topw"></ol></div></div>
  <h2>60 teams, 34 institutions, one final</h2>
  <p>On October 26, finalists filled the Small Henry Ballroom in the Memorial Union at UND. The field ran from high school cyber clubs through universities to the U.S. Air Force Academy, a real look at where the next wave of security talent is coming from.</p>
  <p>Teams had three hours of Jeopardy-style challenges across six categories:</p>
  <div class="cats"><span>web</span><span>crypto</span><span>forensics</span><span>reverse engineering</span><span>pwn</span><span>misc</span></div>
  {fig('../img/blog/ctf-2026.webp','Overhead view of finalist teams competing at laptops in the Small Henry Ballroom','The final in the Small Henry Ballroom, Memorial Union, UND.',';aspect-ratio:16/9;object-fit:cover')}
  <p>Special mention to The Cyber Saguaros from the University of Arizona for bringing a full cactus costume to a CTF final.</p>
  <h2>Thank you</h2>
  <p>Coordinating this as lead organizer was a big lift, and it came together because of the team behind it. Thank you to Hack The Box for powering the platform, to Credly and SkillBit for prizes, to our sponsors, and to UND C2SR and Dr. Prakash Ranganathan for backing this from day one.</p>
  <div class="thanks"><span>Hack The Box</span><span>Credly</span><span>SkillBit</span><span>UND C2SR</span><span>Dr. Prakash Ranganathan</span></div>
  <p>See you in 2027.</p>""",WSCRIPT)

# ---------- Argonne internships ----------
GALCSS=SERCSS+""".gal{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin:26px 0}
.gal figure{margin:0}
.gal img{display:block;width:100%;height:100%;aspect-ratio:4/3;object-fit:cover;border-radius:12px;border:1px solid var(--rule)}
.gal .tall img{aspect-ratio:3/4}
.gal figcaption{color:var(--mute);font-size:14px;margin-top:8px}
.hw{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:0 28px;border-top:1px solid var(--rule);margin:10px 0 24px}
.hw div{padding:12px 0;border-bottom:1px solid var(--rule);font-size:15px}
.hw b{display:block;color:var(--lime);font-weight:500;font-size:14px;margin-bottom:3px}
@media(max-width:600px){.gal{grid-template-columns:minmax(0,1fr)}}
"""
def ipage(fname,title,search,meta,h1,body):
    html=head(title+' · Shree Ram Abayankar Balaji',search,GALCSS)+nav('../','Blog')+f"""<main class="band"><article class="post">
  <a class="back" href="../blog.html">← All posts</a>
  <div class="meta">{meta}</div>
  <h1>{h1}</h1>
{body}
</article></main>
"""+foot('../')+'</body>\n</html>\n'
    open(W+'blog/'+fname,'w').write(html)
def iseries(cur):
    yrs=[('argonne-2025.html','2025','Summer internship'),('argonne-2026.html','2026','Second internship')]
    return '<div class="series"><span class="mute">Argonne internships</span>'+''.join(f'<a href="{u}"'+(' aria-current="page"' if y==cur else '')+f'><b>{y}</b> {t}</a>' for u,y,t in yrs)+'</div>'
G=lambda src,alt,cap,cls='':f'<figure class="{cls}"><img src="../img/blog/{src}.webp" alt="{alt}" loading="lazy"><figcaption>{cap}</figcaption></figure>'

ipage('argonne-2025.html','Argonne, summer 2025: power systems meet cybersecurity','Blog post about a 12-week summer research internship at a U.S. national laboratory on cybersecurity for smart grids and distributed energy resources. Covers the work on a DER gateway and substation devices, the team and photos from the lab. Black page with acid lime accents.',
'June – August 2025 · Internship','Argonne, summer 2025: where power systems meet cybersecurity',
f"""  {iseries('2025')}
  <p class="lede">In summer 2025 I joined Argonne National Laboratory as a Research Aide Technical with the ESI Grid Reliability and Resilience team, working full time on cybersecurity for critical infrastructure and smart grids.</p>
  {G('anl25-bldg362','Entrance of Building 362, Transportation Technology R&amp;D Center, at Argonne','Building 362, my base for the summer.')}
  <div class="figs"><div><b>12</b><span>Weeks, full time</span></div><div><b>ESI</b><span>Grid Reliability &amp; Resilience</span></div><div><b>DER</b><span>Gateway security testing</span></div></div>
  <h2>What I worked on</h2>
  <p>It was a hands-on, learn-by-doing experience right at the intersection of power systems and cybersecurity.</p>
  <ul style="color:#d6dae0;font-size:17px;line-height:1.7;padding-left:20px">
    <li>Configured a DER gateway to run a SunSpec Modbus network between the gateway and both real and emulated solar PV inverters.</li>
    <li>Security-tested the gateway with a range of Modbus cyberattacks to assess its security posture and guide hardening.</li>
    <li>Networked SEL substation devices into a testbed for security testing, automation and control.</li>
  </ul>
  <div class="cats"><span>SunSpec</span><span>Modbus/TCP</span><span>PV inverters</span><span>SEL devices</span><span>Wireshark</span><span>Nmap</span></div>
  <div class="gal">
    {G('anl25-sign','Argonne National Laboratory logo on a lobby wall','Argonne National Laboratory.')}
    {G('anl25-group','Group of summer interns standing outside a restaurant','Summer 2025 at Argonne.')}
  </div>
  <h2>A whirlwind summer</h2>
  <p>The internship was nothing short of a whirlwind, full of learning, growth and innovation. I was lucky to work on cool projects with even cooler people, and I left with a lot to think about.</p>
  <h2>Thank you</h2>
  <p>Huge thanks to my supervisor and the ANL team for their support and guidance, which shaped the whole experience.</p>
  <div class="thanks"><span>Siby Jose Plathottam</span><span>Kumarsinh (Kumar) Jhala</span><span>Stefano Fenu</span><span>Pooja Algikar</span><span>Sonam Kharade</span></div>
  <p>Thank you also to my PhD advisor, Dr. Prakash Ranganathan, for his support and mentorship, and to UND CEM C2SR, Argonne National Laboratory and the U.S. Department of Energy for making this internship possible.</p>
  <p>Next: <a href="argonne-2026.html">I came back to Argonne in January 2026 →</a></p>""")

ipage('argonne-2026.html','Argonne, 2026: building an IEC 61850 testbed','Blog post about a second national laboratory internship building an IEC 61850 controller-in-the-loop substation testbed with real-time simulators and protection relays, testing it against attacks, and presenting at an industry conference. Includes conference and lab photos. Black page with acid lime accents.',
'January – August 2026 · Internship','Argonne, 2026: building and attacking an IEC 61850 testbed',
f"""  {iseries('2026')}
  <p class="lede">From January to August 2026 I was back at Argonne National Laboratory for my second internship, developing an IEC 61850 controller-hardware-in-the-loop (C-HIL) testbed with my supervisor Siby Jose Plathottam and colleague Sonam Kharade.</p>
  {G('anl26-td-shree','Shree talking with a visitor at the Argonne booth at IEEE PES T&amp;D 2026','Representing Argonne at the IEEE PES T&amp;D Conference &amp; Exposition, Chicago.')}
  <div class="figs"><div><b>8</b><span>Months at Argonne</span></div><div><b>3</b><span>IEC 61850 protocols: GOOSE, SV, MMS</span></div><div><b>C-HIL</b><span>OPAL-RT + SEL testbed</span></div></div>
  <h2>The testbed</h2>
  <p>We developed and implemented a testbed ecosystem that runs the main IEC 61850 protocols, GOOSE, Sampled Values and MMS, across OPAL-RT real-time simulators and SEL protection devices to model digital substation communications.</p>
  <p>I then worked intensively on the security validation of these protocols under different threat scenarios, and evaluated SDN-based protection approaches for mitigating attacks at microsecond scale.</p>
  <div class="hw">
    <div><b>Hardware</b>SEL-651R and SEL-751 relays, SEL-3555 RTAC, SEL-2740S SDN switches, OPAL-RT real-time simulators</div>
    <div><b>Software</b>SEL Architect, Diagram Builder, AcSELerator RTAC, SEL-5056 NMS, QuickSet, Wireshark/tcpdump, Nmap</div>
    <div><b>Protocols and standards</b>IEC 61850 (GOOSE, SV, MMS, SCD), IEC 62351, Modbus/TCP</div>
  </div>
  <h2>Taking the work to industry</h2>
  <p>We presented the work to people from S&amp;C Electric, EPRI and SEL, and I represented the team at IEEE PES T&amp;D and the Argonne Open House. Those conversations gave me valuable industry feedback on the research.</p>
  <p>At the 2026 IEEE PES T&amp;D Conference &amp; Exposition in Chicago, the expo was a good pulse check on where the industry is heading. Substation digitalization, grid cybersecurity and edge AI for distributed energy resources were recurring themes across major players such as Siemens Energy, GE Vernova and SEL.</p>
  <p>A particularly meaningful talk for me was the session on adaptive cyber-physical defense for DER fleets using game theory and edge AI, by Prakash Ranganathan, Siby Jose Plathottam and Kumarsinh (Kumar) Jhala, given where next-generation grid security is heading. I also represented UND CEM C2SR there and promoted our upcoming IEEE Cyber Awareness and Research Symposium (CARS).</p>
  <div class="gal">
    {G('anl26-td-booth','Argonne team standing at the Transforming Energy Systems for Tomorrow booth','The Argonne team at the T&amp;D booth.')}
    {G('anl26-td-sel','SEL booth with a large substation display at the T&amp;D expo','SEL at the T&amp;D expo.')}
    {G('anl26-td-floor','Overhead view of the busy T&amp;D exhibition floor','The expo floor in Chicago.')}
    {G('anl26-td-g3','Green high-voltage switchgear with tall insulators on display','High-voltage gear on display.')}
  </div>
  <h2>Open House, and old friends</h2>
  <div class="gal">
    {G('anl26-openhouse','Hand holding an Argonne Open House volunteer badge reading Shree in front of a Building 362 welcome sign','Volunteering at the Argonne Open House.','tall')}
    {G('anl26-cranes','Two sandhill cranes standing on grass','I got lucky and saw the same sandhill cranes I’d met during my first summer internship.','tall')}
  </div>
  <h2>Thank you</h2>
  <p>Always thankful to my advisor, Dr. Prakash Ranganathan, and to UND CEM C2SR for this opportunity and for pushing me to the next level. Exciting things are coming.</p>
  <p><a href="argonne-2025.html">← Read about my first Argonne internship, summer 2025</a></p>""")

# ---------- blog index ----------
BLOGCSS='''.posts{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr));gap:22px}
.pc{display:flex;flex-direction:column;height:100%;border:1px solid var(--rule);border-radius:14px;background:var(--bg2);overflow:hidden;text-decoration:none;transition:border-color .2s,transform .2s}
.pc:hover{border-color:var(--lime);transform:translateY(-2px);color:inherit}
.pc img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;border-bottom:1px solid var(--rule)}
.pc .in{display:flex;flex-direction:column;gap:10px;padding:24px;flex:1}
.pc .d{color:var(--lime);font-size:14px}
.pc .tt{font-family:Archivo,sans-serif;font-stretch:112%;font-weight:700;font-size:22px;line-height:1.25}
.pc .ex{color:#c9cdd3;font-size:15px}
.pc .go{margin-top:auto;padding-top:10px;color:var(--blue2);font-weight:600;font-size:15px}
.pc:hover .go{color:var(--lime)}
@media(prefers-reduced-motion:reduce){.pc{transition:none}.pc:hover{transform:none}}
'''
bl=head('Blog · Shree Ram Abayankar Balaji','Blog index of a personal academic website for a grid cybersecurity PhD researcher. Shows post cards with photos about running a national Capture the Flag event and competing in a national defensive cybersecurity competition. Black page with acid lime and electric blue accents.',BLOGCSS)
bl+=nav('','Blog')+'''<main class="band"><div class="wrap">
  <h1 style="font-size:clamp(36px,5vw,64px);margin-bottom:14px">Blog<span class="lime">.</span></h1>
  <p class="mute" style="margin-bottom:32px">Notes from competitions, events and the lab.</p>
  <ul class="posts">
    <li><a class="pc" href="blog/ctf-2026.html"><img src="img/blog/ctf-2026-card.webp" alt="" loading="lazy"><span class="in"><span class="d">Oct 2026 · Event organizing</span><span class="tt">CTF 2026: 213 teams, 43 countries, one final</span><span class="ex">Qualifiers on Hack The Box went global, then 60 teams from 34 institutions met in Grand Forks for the in-person final.</span><span class="go">Read the post →</span></span></a></li>
    <li><a class="pc" href="blog/argonne-2026.html"><img src="img/blog/anl26-td-shree-card.webp" alt="" loading="lazy"><span class="in"><span class="d">Jan – Aug 2026 · Internship</span><span class="tt">Argonne, 2026: building and attacking an IEC 61850 testbed</span><span class="ex">A controller-in-the-loop substation testbed with OPAL-RT and SEL relays, security-tested under attack and shown at IEEE PES T&amp;D.</span><span class="go">Read the post →</span></span></a></li>
    <li><a class="pc" href="blog/ctf-2025.html"><img src="img/blog/ctf-2025-card.webp" alt="" loading="lazy"><span class="in"><span class="d">Oct 2025 · Event organizing</span><span class="tt">CTF 2025: the big leap</span><span class="ex">100 registered teams from universities and high schools across 22 states, and a final decided in the last ten minutes.</span><span class="go">Read the post →</span></span></a></li>
    <li><a class="pc" href="blog/argonne-2025.html"><img src="img/blog/anl25-bldg362-card.webp" alt="" loading="lazy"><span class="in"><span class="d">Jun – Aug 2025 · Internship</span><span class="tt">Argonne, summer 2025: where power systems meet cybersecurity</span><span class="ex">Twelve weeks with the ESI Grid Reliability and Resilience team, security-testing a DER gateway over SunSpec Modbus.</span><span class="go">Read the post →</span></span></a></li>
    <li><a class="pc" href="blog/ctf-2024.html"><img src="img/news/cars-2024-award.webp" alt="" loading="lazy"><span class="in"><span class="d">Oct 2024 · Event organizing</span><span class="tt">CTF 2024: bringing a national CTF to UND</span><span class="ex">The first UND CyberHawks National Capture the Flag, launched at IEEE CARS 2024 with 111 players from 20 states.</span><span class="go">Read the post →</span></span></a></li>
    <li><a class="pc" href="blog/cyberforce-2023.html"><img src="img/news/cyberforce-2023.webp" alt="" loading="lazy"><span class="in"><span class="d">Nov 2023 · Competition</span><span class="tt">UND CyberHawks at the DOE CyberForce® Competition</span><span class="ex">Four UND graduate students, 103 teams from 75 colleges, days of preparation and one day defending live infrastructure. We placed 48th.</span><span class="go">Read the post →</span></span></a></li>
  </ul>
</div></main>
'''+foot('')+'</body>\n</html>\n'
open(W+'blog.html','w').write(bl)
print('ok')
