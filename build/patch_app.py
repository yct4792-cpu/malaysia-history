"""把 india-history 的 app.js 改成马来西亚版（只需跑一次，在复制模板后）。"""
import re, os
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','app.js')
s=open(p,encoding='utf-8').read()
def rep(a,b,n=None):
    global s
    c=s.count(a); assert c and (n is None or c==n), (a,c)
    s=s.replace(a,b)
def block(start,end,new):
    global s
    i=s.index(start); j=s.index(end,i); s=s[:i]+new+s[j:]
def line(prefix,new):
    global s
    i=s.index(prefix); j=s.index('\n',i); s=s[:i]+new+s[j:]
rep("'in-lang'","'my-lang'"); rep("'in-theme'","'my-theme'")
# 地区
block("const KR = {};","const kN = k =>","""const KR = {};
for (const [k, ids] of Object.entries({
  north:'kedahtua langkasuka kedah perlis siam', west:'melaka perak selangor ns portuguese dutch', south:'temasek johorriau johor pahang srivijaya',
  east:'chitu terengganu kelantan', borneo:'boni brunei sulu brooke nborneo crown', all:'lenggong neo straits fms japan postwar tunku razak mahathir abdullah reform'})) for (const id of ids.split(' ')) (KR[id] = KR[id] || []).push(k);
for (const id of ['melaka']) KR[id].push('all');
const KN = {north:['北马', 'North'], west:['中部西海岸', 'Central west coast'], south:['南部与彭亨', 'South & Pahang'], east:['东海岸', 'East coast'], borneo:['婆罗洲（东马）', 'Borneo'], all:['全马性', 'Nationwide']};
""")
rep("document.title = T('印度历代全史', 'A Complete History of India')","document.title = T('马来西亚历代全史', 'A Complete History of Malaysia')")
line("const LINE = [","const LINE = ['lenggong', 'neo', 'langkasuka', 'srivijaya', 'temasek', 'melaka', 'portuguese', 'johorriau', 'dutch', 'straits', 'fms', 'japan', 'postwar', 'tunku', 'razak', 'mahathir', 'abdullah', 'reform'];")
rep("PMS.filter(p => p.no).length + '+' + PR.filter(p => p.no).length, '总理＋总统', 'PMs + presidents'","PMS.length + '+' + PR.length, '首相＋元首任期', 'PMs + Agong reigns'")
rep("'位君主与总督', 'rulers & governors'","'位苏丹、君主与总督', 'sultans, rulers & governors'")
# 今日
block("$('today').innerHTML","$('groups').innerHTML","""$('today').innerHTML = `<h3>${T('今日马来西亚', 'Malaysia today')}</h3><div class="facts">
<div><span>${T('国名', 'Country')}</span>${NB('马来西亚', 'Malaysia')}</div><div><span>${T('首都', 'Capital')}</span>${NB('吉隆坡（行政中心布城）', 'Kuala Lumpur (government in Putrajaya)')}</div>
<div><span>${T('最高元首', 'Yang di-Pertuan Agong')}</span><button type="button" class="lnk" data-n="${curR.i}">${NB(curR.n, curR.en)}</button>（${T('2024年起', 'since 2024')}）</div>
<div><span>${T('首相', 'Prime Minister')}</span><button type="button" class="lnk" data-p="${curP.i}">${NB(curP.n, curP.en)}</button>（${T('2022年起', 'since 2022')}）</div>
<div><span>${T('副首相', 'Deputy Prime Minister')}</span>${NB('法迪拉尤索夫（另一席的人选有争议）', 'Fadillah Yusof (the other post is in dispute)')}</div><div><span>${T('行政区划', 'Divisions')}</span>${T('13个州、3个联邦直辖区', '13 states, 3 federal territories')}</div></div>
<p class="small">${T('现任职务查到2026年12月27日。12月21日巫统宣布撤回对政府的支持，局势仍在变化。', 'Office-holders checked on 27 December 2026. UMNO announced it was withdrawing support on 21 December and the situation is still moving.')}</p>`;
  """)
line("const SEG = [","const SEG = [[-40000, -2500, .0022], [-2500, 100, .03], [100, 1400, .45], [1400, 1786, 1.3], [1786, 1941, 2.2], [1941, NOW + 1, 4.2]];")
block("const REG = [[","const LANES = [];","""const REG = [[['全国与殖民', 'National'], 'lenggong neo straits fms japan postwar tunku razak mahathir abdullah reform'], [['北马', 'North'], 'langkasuka kedah siam perlis'], [['中部西海岸', 'Central west'], 'melaka portuguese dutch perak selangor ns'],
  [['南部与彭亨', 'South'], 'srivijaya temasek johorriau pahang johor'], [['东海岸', 'East coast'], 'kedahtua chitu terengganu kelantan'],
  [['婆罗洲', 'Borneo'], 'boni brunei sulu brooke nborneo crown']];
""")
# 古吉打放在北马栏
rep("'langkasuka kedah siam perlis'","'kedahtua langkasuka kedah siam perlis'"); rep("'kedahtua chitu terengganu kelantan'","'chitu terengganu kelantan'")
line("const TICKS = [","const TICKS = [-40000, -2500, 100, 700, 1000, 1400, 1511, 1641, 1786, 1874, 1941, 1957, 2000];")
rep("d.id === 'modi'","d.id === 'reform'")
rep("const P0 = 1947, P1 = NOW + 1;","const P0 = 1957, P1 = NOW + 1;")
rep("[1947, 1970, 1990, 2010]","[1957, 1970, 1990, 2010]")
rep("terms = p[4].map(([a, b]) => ({a, b: b || TODAY, cur: !b}));","terms = p[4].map(([a, b, pt]) => ({a, b: b || TODAY, cur: !b, pt}));")
rep("background:${ptC(t.p.pt)}","background:${ptC(t.pt || t.p.pt)}")
rep("byParty[t.p.pt] = (byParty[t.p.pt] || 0)","byParty[t.pt || t.p.pt] = (byParty[t.pt || t.p.pt] || 0)")
rep("...new Set(PMS.map(p => p.pt))].map(k => `<span","...new Set(termList.map(t => t.pt || t.p.pt))].map(k => `<span")
rep("g === 'rep' ? 1 : 0","g === 'msia' ? 1 : 0"); rep("g === 'anc', true","g === 'pre', true",1)
rep("$('wg').value || 'mug'","$('wg').value || 'msia'")
rep("印度大事","马来西亚大事"); rep("Indian events","Malaysian events"); rep("T('印度', 'India')","T('马来西亚', 'Malaysia')")
# 在任者与总督
rep("const realRL = RL.filter(r => r.s != null && r.e != null);","const realRL = RL.filter(r => r.s != null).map(r => (r.e == null ? Object.assign(r, {now: true}) : r));")
rep("r.s <= b && r.e >= a","r.s <= b && (r.e ?? NOW) >= a")
rep("const reign = r => (r.s == null ? null : r.e == null ? null : yrs(r.s, r.e));","const reign = r => (r.s == null ? null : yrs(r.s, r.e));")
rep("span(r.s, r.e, r.ap, false)","span(r.s, r.e, r.ap, r.e == null)")
rep("span(r.s, r.e, r.ap))","span(r.s, r.e, r.ap, r.e == null))")
line("const OFF = [","const OFF = ['portuguese', 'dutch', 'straits', 'fms', 'nborneo', 'japan', 'postwar', 'crown'];")
line("  bars('c5',","  bars('c5', RL.filter(r => r.p === 'melaka' && r.s != null).map(r => ({l: rS(r), v: r.e - r.s, c: col(D[r.p]), a: `data-r=\"${r.i}\"`})));")
# 首相 / 元首 的称呼
rep("第${p.no}位总理`, `${ord(p.no)} prime minister`","第${p.no}任首相`, `${ord(p.no)} prime minister`")
rep("代理总理","代理首相")
rep("第${p.no}任总统`, `${ord(p.no)} president`","第${p.no}任最高元首`, `${ord(p.no)} reign of the Yang di-Pertuan Agong`")
rep("代理总统', 'Acting president'","代理元首', 'Acting Agong'")
rep("'任内总统', 'Presidents at the time'","'任内最高元首', 'Agong at the time'")
rep("'任内总理', 'Prime ministers at the time'","'任内首相', 'Prime ministers at the time'")
rep("'当时的总理', 'Prime ministers at the time'","'当时的首相', 'Prime ministers at the time'")
rep("'生前的总理', 'Prime ministers in their lifetime'","'生前的首相', 'Prime ministers in their lifetime'")
rep("sec('总理', 'Prime ministers', pms, pChip)}${sec('总统', 'Presidents', prs, nChip)","sec('首相', 'Prime ministers', pms, pChip)}${sec('最高元首', 'Yang di-Pertuan Agong', prs, nChip)")
rep("sec('君主与总督', 'Rulers', rs, rChip)","sec('苏丹、君主与总督', 'Rulers', rs, rChip)")
for a in ["d.s >= 1947","e.s >= 1947","l.y >= 1947","e.s < 1947","l.y < 1947","a < 1947"]:
    rep(a,a.replace('1947','1957'))
# 弹窗里的官方链接
s=re.sub(r", `<a class=\"alt\" href=\"https://www\.pmindia[^`]*`\)",", `<a class=\"alt\" href=\"https://www.pmo.gov.my/\" target=\"_blank\" rel=\"noopener\">${T('首相署', 'PM’s Office')} ↗</a>`)",s)
s=re.sub(r", `<a class=\"alt\" href=\"https://presidentofindia[^`]*`\)",", `<a class=\"alt\" href=\"https://www.istananegara.gov.my/\" target=\"_blank\" rel=\"noopener\">${T('国家皇宫', 'Istana Negara')} ↗</a>`)",s)
rep(", l.y >= 1836 ? `<a class=\"alt\" href=\"https://www.indiacode.nic.in/\" target=\"_blank\" rel=\"noopener\">India Code ↗</a>` : ''","")
# 地图
line("const MODERN = [","const MODERN = [['吉隆坡', 'Kuala Lumpur', 101.69, 3.14], ['乔治市', 'George Town', 100.33, 5.41], ['怡保', 'Ipoh', 101.08, 4.6], ['马六甲', 'Melaka', 102.25, 2.19], ['新山', 'Johor Bahru', 103.76, 1.46], ['哥打峇鲁', 'Kota Bharu', 102.24, 6.13], ['关丹', 'Kuantan', 103.33, 3.81], ['亚罗士打', 'Alor Setar', 100.37, 6.12], ['新加坡', 'Singapore', 103.85, 1.29], ['古晋', 'Kuching', 110.34, 1.56], ['诗巫', 'Sibu', 111.83, 2.29], ['亚庇', 'Kota Kinabalu', 116.07, 5.98], ['山打根', 'Sandakan', 118.12, 5.84], ['雅加达方向 · 棉兰', 'Medan', 98.67, 3.59], ['合艾', 'Hat Yai', 100.47, 7.0]];")
rep("['雅加达方向 · 棉兰', 'Medan'","['棉兰', 'Medan'")
line("const LAND = Object.values","const LAND = GEO.other + Object.values(GEO.s).join('');")
line("const base = () =>","""const base = () => `<path d="${GEO.other}" class="land"/>` + Object.values(GEO.s).map(d => `<path d="${d}" class="land in"/>`).join('');
const VW = {all: [99, 119.8, 8.2], pen: [98.6, 105.6, 7.4], bor: [108.8, 119.8, 7.6]};
let region = 'pen';
const homeVb = () => { const [a, b, top] = VW[region], w = (b - a) * K * 30, h = region === 'pen' ? w * 1.0 : region === 'bor' ? w * .68 : w * .58; return [(a - GEO.minLon) * K * 30, (GEO.maxLat - top) * 30, w, h]; };""")
rep("vb = [0, 0, GEO.w, GEO.h];\n","vb = homeVb();\n",1) if "vb = [0, 0, GEO.w, GEO.h];\n" in s else None
s=s.replace("let mapI = MAPS.length - 1, showModern = true, showBorder = true, vb = [0, 0, GEO.w, GEO.h];","let mapI = MAPS.length - 1, showModern = true, showBorder = true, vb = homeVb();")
rep("$('zReset').onclick = () => { vb = [0, 0, GEO.w, GEO.h]; drawMap(); };","""$('zReset').onclick = () => { vb = homeVb(); drawMap(); };
const markRegion = () => { for (const b of $('mapRegion').children) { const on = b.dataset.vw === region; b.classList.toggle('sel', on); b.setAttribute('aria-pressed', on); } };
$('mapRegion').onclick = e => { const b = e.target.closest('[data-vw]'); if (!b) return; region = b.dataset.vw; vb = homeVb(); markRegion(); drawMap(); };
markRegion();""")
# 缩放
line("const clampVb = () =>","const clampVb = () => { vb[0] = Math.max(-40, Math.min(GEO.w - vb[2] + 40, vb[0])); vb[1] = Math.max(-40, Math.min(GEO.h - vb[3] + 40, vb[1])); };")
line("const zoom = f =>","const zoom = f => { const [x, y, w, h] = vb, cx = x + w / 2, cy = y + h / 2, nw = Math.min(GEO.w, Math.max(30, w * f)), nh = nw * h / w; vb = [cx - nw / 2, cy - nh / 2, nw, nh]; clampVb(); drawMap(); };")
rep("if (vb[2] >= GEO.w || e.target.closest('.mpin')) return;","if (vb[2] >= homeVb()[2] - 1 || e.target.closest('.mpin')) return;")
# 按州上色的区域
rep("m.areas.map(([c, , , pts]) => `<polygon","m.areas.map(([c, , , pts]) => typeof pts === 'string' ? pts.slice(2).split(',').map(k => `<path d=\"${GEO.s[k]}\" fill=\"${c}\" fill-opacity=\".42\" stroke=\"${c}\" stroke-width=\"${(.9 * u).toFixed(2)}\"/>`).join('') : `<polygon")
rep("for (const [, n, en, pts] of m.areas) { const P = pts.map(p => PX(...p)); let A = 0, cx = 0, cy = 0;","""for (const [, n, en, pts] of m.areas) { if (!n) continue;
    if (typeof pts === 'string') { const cs = pts.slice(2).split(',').map(k => GEO.c[k]).filter(Boolean).sort((a, b) => b[2] - a[2]);
      const vis = cs.filter(c => c[0] >= vb[0] && c[0] <= vb[0] + vb[2] && c[1] >= vb[1] && c[1] <= vb[1] + vb[3]);
      if (vis.length) text += label(vis[0][0], vis[0][1], PN(n, en), 12, 'mlab', true); continue; }
    const P = pts.map(p => PX(...p)); let A = 0, cx = 0, cy = 0;""")
# 小地图只看相关半边
line("const miniMap = (lon, lat, lbl) =>","const miniMap = (lon, lat, lbl) => { const [x, y] = PX(lon, lat), [a, b, top] = VW[lon > 107 ? 'bor' : 'pen'], w = (b - a) * 30, v = [(a - GEO.minLon) * 30, (GEO.maxLat - top) * 30, w, lon > 107 ? w * .68 : w], r = w / 34; return `<div class=\"mini\">${svgOpen(v, 'map small')}${base()}<circle cx=\"${x.toFixed(0)}\" cy=\"${y.toFixed(0)}\" r=\"${(r * .5).toFixed(1)}\" class=\"pin\" style=\"stroke-width:${(r * .12).toFixed(1)}px\"/><circle cx=\"${x.toFixed(0)}\" cy=\"${y.toFixed(0)}\" r=\"${(r * 1.5).toFixed(1)}\" fill=\"none\" stroke=\"var(--red)\" stroke-width=\"${(r * .18).toFixed(1)}\"/></svg><div class=\"small\">${esc(lbl)}</div></div>`; };")
# 资料来源
block("const SRC = [","];\nconst drawSources","""const SRC = [
  ['马来西亚政府门户：历史', 'MyGovernment: Malaysian history', 'https://www.malaysia.gov.my/en/government/learn-about-malaysia/malaysian-history'],
  ['国家档案馆', 'National Archives of Malaysia', 'https://www.arkib.gov.my/'],
  ['马来西亚博物馆局', 'Department of Museums Malaysia', 'https://www.jmm.gov.my/'],
  ['联合国教科文组织：马来西亚世界遗产', 'UNESCO World Heritage: Malaysia', 'https://whc.unesco.org/en/statesparties/my'],
  ['英文维基百科：马来西亚历史', 'Wikipedia: History of Malaysia', 'https://en.wikipedia.org/wiki/History_of_Malaysia'],
  ['英文维基百科：首相列表', 'Wikipedia: Prime Minister of Malaysia', 'https://en.wikipedia.org/wiki/Prime_Minister_of_Malaysia'],
  ['英文维基百科：现任州元首与首长', 'Wikipedia: current heads of states and governments', 'https://en.wikipedia.org/wiki/List_of_current_heads_of_states_and_governments_of_Malaysia'],
  ['英文维基百科：2026年的马来西亚', 'Wikipedia: 2026 in Malaysia', 'https://en.wikipedia.org/wiki/2026_in_Malaysia'],
  ['中文维基百科：马来西亚历史', 'Chinese Wikipedia: History of Malaysia', wikiUrl('zh', '马来西亚历史')],
  ['大英百科全书：马来西亚历史', 'Britannica: History of Malaysia', 'https://www.britannica.com/search?query=history+of+Malaysia'],
  ['Natural Earth（地图底图，公共领域）', 'Natural Earth (base map, public domain)', 'https://www.naturalearthdata.com/']
""")
block("  const rows = [['时期与王朝'","  const table = `","""  const rows = [['时期与王朝', 'Periods & dynasties', PER.length, '从石器时代到2026年', 'Stone Age to 2026'],
    ['苏丹、君主与总督', 'Sultans, rulers & governors', RL.length, '马六甲、森美兰、玻璃市、吉兰丹等较全；霹雳、吉打、彭亨、文莱、苏禄与历任殖民总督只收代表人物', 'Fuller for Melaka, Negeri Sembilan, Perlis and Kelantan; representative for Perak, Kedah, Pahang, Brunei, Sulu and colonial governors'],
    ['首相 / 最高元首 / 副首相', 'PMs / Agong / deputy PMs', `${PMS.length} / ${PR.length} / ${VPS.length}`, '独立以来首相与元首任期全收', 'All prime ministers and Agong reigns since 1957'],
    ['大事 / 故事 / 关系图', 'Events / stories / charts', `${EV.length} / ${ST.length} / ${GR.length}`, '传说故事已标明', 'Legends are marked'],
    ['法律 / 名人 / 同期世界', 'Laws / people / world', `${LW.length} / ${PP.length} / ${WD.length}`, '名人不含君主与首相', 'People exclude rulers and PMs'],
    ['古今地名 / 时代地图', 'Place names / maps', `${PL.length} / ${MAPS.length}`, '早期地图范围只是示意', 'Early map extents are approximate'],
    ['视频', 'Videos', MD.length, '链接与标题来自2026年12月的网页搜索，没有播放试看', 'From a December 2026 web search; not watched']];
""")
i=s.index("  const zh = `<div class=\"note\">"); j=s.index("$('srcBody').innerHTML",i)
s=s[:i]+"""  const zh = `<div class="note"><b>核对情况与较薄弱的部分：</b><br>
· 2026年12月27日的现任首相、最高元首、副首相争议、各州选举、森美兰王位争议和纳吉案，查过新闻网站与维基百科。<br>
· 更早的年代、苏丹在位年份、首相与元首任期、人物简介、故事和地名依据通行历史知识整理，没有逐条与来源核对。<br>
· 马来王朝早期年份多为传统说法；赤土、狼牙修等古国的位置学界仍有争论。<br>
· 宗教、族群、王室和当代政治事件（如五一三、紧急状态、王位争议、沙巴主权主张）只陈述事实与分歧，不作判断。<br>
· 页内维基阅读、维基图片和视频播放需要联网，在 Claude 预览里会被拦截，请用网页版。</div>`;
  const en = `<div class="note"><b>How it was checked:</b> the current office-holders, the dispute over the deputy post, the 2026 state elections, the Negeri Sembilan succession case and Najib's case were checked against news sites and Wikipedia on 27 December 2026. Older dates, reign years, terms of past leaders, biographies, stories and place names follow standard accounts and were not each checked. Early dates are traditional and some ancient sites are debated. The in-page Wikipedia reader, pictures and videos are blocked inside the Claude preview.</div>`;
  """+s[j:]
open(p,'w',encoding='utf-8').write(s)
print('patched')
