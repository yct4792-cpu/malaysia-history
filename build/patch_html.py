"""把 india-history 的 index.html 改成马来西亚版（复制模板后跑一次）。"""
import re, os
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','index.html')
s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert a in s, a
    s=s.replace(a,b)
def sec(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
def tag(start,end,new):
    global s
    i=s.index(start); j=s.index(end,i)+len(end); s=s[:i]+new+s[j:]
tag('<title>','</title>','<title>马来西亚历代全史</title>')
s=re.sub(r'<meta name="theme-color" content="[^"]*">','<meta name="theme-color" content="#0b2a6f">',s)
s=re.sub(r'(apple-mobile-web-app-title" content=")[^"]*',r'\g<1>马来西亚史',s)
s=re.sub(r'(<meta name="claude:search" content=")[^"]*',r'\g<1>中英文切换的马来西亚通史网页：史前、早期王国、马六甲王朝、各州苏丹、葡荷英日统治、独立与马来西亚至2026年，含时间轴、君主、首相与最高元首、大事、故事、关系图、古今地图、法律和名人。适合手机阅读。',s)
s=re.sub(r'(<meta name="description" content=")[^"]*',r'\g<1>马来西亚历代全史：从石器时代到2026年的王国、苏丹、首相、大事、故事与地图，中英文对照。A complete bilingual history of Malaysia.',s)
# 配色：深蓝加国旗黄
s=re.sub(r'header\.top\{background:#[0-9a-f]{6};color:#fff;border-bottom:5px solid #[0-9a-f]{6}\}','header.top{background:#0b2a6f;color:#fff;border-bottom:5px solid #ffcc00}',s)
s=re.sub(r'--navy:#[0-9a-f]{6}','--navy:#0b2a6f',s,count=1)
s=re.sub(r'#langs button\[aria-pressed=true\]\{color:#[0-9a-f]{6}\}','#langs button[aria-pressed=true]{color:#0b2a6f}',s)
s=re.sub(r'\.wrow\.in\{border-left:5px solid #[0-9a-f]{6}','.wrow.in{border-left:5px solid #0b2a6f',s)
s=re.sub(r'\.tag\.rin\{background:#[0-9a-f]{6}','.tag.rin{background:#0b2a6f',s)
# 页头与总览
tag('<h1 data-en=','</p></div>','<h1 data-en="A Complete History of Malaysia">马来西亚历代全史</h1><p data-en="Stone Age to today · kingdoms, sultans, leaders, events">从石器时代到今天 · 王国、苏丹、首相元首、大事一览</p></div>')
rep('<button role="tab" data-v="rulers" data-en="Rulers">君主</button>','<button role="tab" data-v="rulers" data-en="Sultans & rulers">苏丹君主</button>')
rep('<button role="tab" data-v="pms" data-en="PMs & presidents">总理总统</button>','<button role="tab" data-v="pms" data-en="PMs & Agong">首相元首</button>')
tag('<h2 data-en="Nine thousand years','</h2>','<h2 data-en="Forty thousand years, on one line">马来西亚四万年，一条线串起来</h2>')
rep('data-en="Seven eras">七大历史阶段','data-en="Eight eras">八大历史阶段')
rep('data-en="Arranged in seven eras. Tap a card to read more.">按七个历史阶段排列','data-en="Arranged in eight eras. Tap a card to read more.">按八个历史阶段排列')
tag('<h2 data-en="Rulers, sultans, emperors and viceroys">','<div class="tools">','<h2 data-en="Sultans, rajahs, rulers and governors">历代苏丹、拉惹、君主与总督</h2>\n    <p class="lead" data-en="Filter by region or search by name (e.g. Mansur, Abu Bakar, Brooke). Colonial governors are under their periods.">可按地区筛选，或搜索中英文名字（例如“曼苏尔沙”“Abu Bakar”“布鲁克”）。殖民总督在各自时期里。</p>\n    <div class="tools">')
sec('<section class="view" id="v-pms">','<section class="view" id="v-events">','''<section class="view" id="v-pms">
    <h2 data-en="Prime ministers and the Yang di-Pertuan Agong since 1957">1957年以来的首相与最高元首</h2>
    <p class="lead" data-en="Each stripe is one term of a prime minister, coloured by coalition. Tap a stripe or a name for details.">下面每一段色条代表一届首相任期，颜色代表执政联盟，点色条或名字看详情。</p>
    <div id="pmBand"></div>
    <div class="chips" id="pparty" style="margin-top:12px"></div>
    <div class="tools">
      <input id="pq" type="search" placeholder="搜索首相" data-ph-en="Search prime ministers" aria-label="搜索首相">
      <select id="ps" aria-label="排序"><option value="t" data-en="By date">按时间</option><option value="l" data-en="Longest in office">任期最长</option></select>
    </div>
    <div class="count" id="pcount"></div>
    <div id="pmList"></div>
    <h3 data-en="Yang di-Pertuan Agong (the King)">历任最高元首</h3>
    <div id="prList"></div>
    <h3 data-en="Table of prime ministers">首相总表</h3>
    <div class="scroll"><table id="ptable"><thead><tr><th>#</th><th data-en="Name">姓名</th><th data-en="Coalition">联盟</th><th data-en="Terms">任期</th><th data-en="Total">总长</th></tr></thead><tbody></tbody></table></div>
    <h3 data-en="Deputy prime ministers">历任副首相</h3>
    <div class="scroll"><table id="vptable"><thead><tr><th>#</th><th data-en="Name">姓名</th><th data-en="Term">任期</th></tr></thead><tbody></tbody></table></div>
    <h3 data-en="The states today">今日各州元首与首长</h3>
    <p class="small" data-en="Checked in December 2026. State posts can change quickly.">查于2026年12月，州级职位可能很快变动。</p>
    <div class="scroll"><table id="stable"><thead><tr><th data-en="State">州</th><th data-en="Head of state">州元首</th><th data-en="Head of government">行政首长</th></tr></thead><tbody></tbody></table></div>
  </section>
  ''')
tag('placeholder="搜索事件，例如“阿育王”“分治”" data-ph-en="Search, e.g. Ashoka, Partition"','',"placeholder=\"搜索事件，例如“马六甲”“独立”\" data-ph-en=\"Search, e.g. Melaka, Merdeka\"")
tag('<h2 data-en="Stories of Indian history">','</h2>','<h2 data-en="Stories of Malaysian history">马来西亚历史故事</h2>')
rep('用几张图把复杂的师承、亲属与继位关系理清楚','用几张图把王室、家族与继位关系理清楚')
rep('<div class="mtools">','<div class="chips" id="mapRegion" style="margin-top:8px"><button type="button" class="chip" data-vw="pen" data-en="Peninsula">半岛</button><button type="button" class="chip" data-vw="bor" data-en="Borneo">东马（婆罗洲）</button><button type="button" class="chip" data-vw="all" data-en="Whole country">全国</button></div>\n    <div class="mtools">')
tag('<p class="lead" data-en="Pick an era. Red dots','</p>','<p class="lead" data-en="Pick an era, then the peninsula or Borneo. Red dots are old place names (tap for the modern name), blue diamonds are events, grey dots are today\'s cities. Zoom in and drag to see more names.">选时代，再选半岛或东马。红点是古地名（点开看今名），蓝色菱形是大事地点，灰点是今日城市。放大后可拖动。</p>')
tag('<p class="lead" data-en="Sages, scientists','</p>','<p class="lead" data-en="Scholars, writers, artists, resisters, builders, athletes and more (rulers and prime ministers have their own tabs).">学者、作家、艺术家、抗争者、实业家、运动员等（君主与首相另见各自标签）。</p>')
tag('<p class="lead" data-en="From Ashoka','</p>','<p class="lead" data-en="From the Terengganu Stone to the Online Safety Act 2025.">从登嘉楼石碑到2025年《线上安全法令》。</p>')
tag('<h2 data-en="India, China and the world">','</h2>','<h2 data-en="Malaysia, China and the world">同期马来西亚、中国与世界</h2>')
tag('<p class="lead" data-en="Indian events','</p>','<p class="lead" data-en="Malaysian events mixed in date order with what was happening in China and the rest of the world.">把马来西亚大事与同时期的中国和世界大事按年份排在一起。</p>')
tag('<h3 data-en="Each Indian period','</h3>','<h3 data-en="Each Malaysian period and the Chinese dynasties of its time">马来西亚各时期对应的中国朝代</h3>')
rep('<th data-en="India">印度</th>','<th data-en="Malaysia">马来西亚</th>')
rep('data-en="Prime ministers by time in office (years)">历任总理任期（年）','data-en="Prime ministers by time in office (years)">历任首相任期（年）')
rep('data-en="Years in power by party since 1947">1947年以来各政党执政年数','data-en="Years in power by coalition since 1957">1957年以来各联盟执政年数')
rep('data-en="Reigns of the Mughal emperors (years)">莫卧儿皇帝在位年数','data-en="Reigns of the Melaka sultans (years)">马六甲苏丹在位年数')
tag('<script src="data-periods.js">','</script>','<script src="data-states.js"></script>\n<script src="data-periods.js"></script>')
open(p,'w',encoding='utf-8').write(s)
print('ok')
