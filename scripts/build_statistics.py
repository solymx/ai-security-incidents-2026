# -*- coding: utf-8 -*-
"""由 data/events.csv 與 data/vt-iocs.csv 產生 statistics.md，並更新 README 的短統計表。
所有件數與百分比皆由此腳本自資料計算。
用法：python3 scripts/build_statistics.py
PNG 需要 matplotlib 與 CJK 字型（可用專案旁的 venv）；缺少時自動略過圖檔、仍產出 markdown。
"""
import csv, collections, os, re, sys
from urllib.parse import urlparse
from datetime import date as dt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

CUTOFF = '2026-12-21'
ROWS = list(csv.DictReader(open('data/events.csv', encoding='utf-8-sig', newline='')))
VT = list(csv.DictReader(open('data/vt-iocs.csv', encoding='utf-8-sig', newline='')))
N = len(ROWS)
MAXD = max(r['date'] for r in ROWS)
MONTHS = [f'2026-{i:02d}' for i in range(1, 13)]
MLAB = ['1月', '2月', '3月', '4月', '5月', '6月', '7月', '8月', '9月', '10月', '11月', '12月*']
CATS = ['AI代理自動化入侵', '政府警示/評估報告', 'AI輔助攻擊/惡意程式',
        '針對AI系統/平台的攻擊', '深偽詐騙/語音複製', 'AI認知作戰/影響力行動', 'AI供應鏈攻擊']
CSH = {'AI代理自動化入侵': '代理入侵', '政府警示/評估報告': '警示／評估',
       'AI輔助攻擊/惡意程式': 'AI輔助', '針對AI系統/平台的攻擊': '針對AI系統',
       '深偽詐騙/語音複製': '深偽詐騙', 'AI認知作戰/影響力行動': '認知作戰',
       'AI供應鏈攻擊': 'AI供應鏈'}
# 與 README 國家索引同一套區域歸類
REGION = {
    '台灣': '東亞', '中國': '東亞', '日本': '東亞', '韓國': '東亞', '香港': '東亞', '北韓': '東亞',
    '新加坡': '東南亞', '印尼': '東南亞', '越南': '東南亞', '泰國': '東南亞', '柬埔寨': '東南亞',
    '菲律賓': '東南亞', '馬來西亞': '東南亞',
    '印度': '南亞', '巴基斯坦': '南亞',
    '美國': '北美', '加拿大': '北美',
    '英國': '歐洲', '法國': '歐洲', '德國': '歐洲', '瑞士': '歐洲', '義大利': '歐洲',
    '荷蘭': '歐洲', '波蘭': '歐洲', '烏克蘭': '歐洲', '俄羅斯': '歐洲', '歐盟': '歐洲',
    '歐洲（未具名國家）': '歐洲',
    '以色列': '中東', '阿聯': '中東', '伊朗': '中東',
    '澳洲': '大洋洲',
    '拉丁美洲': '拉丁美洲', '巴西': '拉丁美洲', '墨西哥': '拉丁美洲',
    '南非': '非洲',
    '全球': '全球／跨國',
}
EAST_FIRST = ['台灣', '中國', '日本', '韓國']
CDIR = {
    '台灣': 'taiwan', '中國': 'china', '日本': 'japan', '韓國': 'south-korea', '香港': 'hong-kong',
    '新加坡': 'singapore', '印尼': 'indonesia', '越南': 'vietnam', '泰國': 'thailand',
    '印度': 'india', '美國': 'united-states', '加拿大': 'canada', '英國': 'united-kingdom',
    '法國': 'france', '德國': 'germany', '瑞士': 'switzerland', '義大利': 'italy',
    '荷蘭': 'netherlands', '波蘭': 'poland', '烏克蘭': 'ukraine', '俄羅斯': 'russia',
    '歐盟': 'eu', '歐洲（未具名國家）': 'europe-unnamed', '以色列': 'israel', '阿聯': 'uae',
    '澳洲': 'australia', '拉丁美洲': 'latin-america', '巴西': 'brazil', '墨西哥': 'mexico',
    '南非': 'south-africa', '全球': 'global', '北韓': 'north-korea', '伊朗': 'iran',
    '巴基斯坦': 'pakistan', '柬埔寨': 'cambodia', '菲律賓': 'philippines', '馬來西亞': 'malaysia',
}

def tags(v):
    return [s for s in (v or '').split(';') if s]

def mo(r):
    return r['date'][:7]

def pct(a, b, d=1):
    if not b:
        return '—'
    return f'{a * 100 / b:.{d}f}%'

def clink(c):
    d = CDIR.get(c)
    return f'[{c}](countries/{d}/README.md)' if d else c

# ---------- 基本計數
cred = collections.Counter(r['credibility'] for r in ROWS)
catc = collections.Counter(r['category'] for r in ROWS)
ctyc = collections.Counter(r['country'] for r in ROWS)
src_tags = collections.Counter(x for r in ROWS for x in tags(r['source_country_tags']))
also = collections.Counter(x for r in ROWS for x in tags(r['also_affects']))
cnt_m = collections.Counter(mo(r) for r in ROWS)
cat_m = {m: collections.Counter(r['category'] for r in ROWS if mo(r) == m) for m in MONTHS}
cat_c = {c: collections.Counter(r['category'] for r in ROWS if r['country'] == c) for c in ctyc}

def has_fw(r, name):
    return any(x.rstrip('?') == name for x in tags(r['framework']))

def fw_status(r, name):
    xs = tags(r['framework'])
    if name in xs:
        return '確認'
    if name + '?' in xs:
        return '疑似'
    return None

# 框架：合併 HexStrike / HexStrike AI 顯示，但註記原始寫法
def fw_norm(name):
    return 'HexStrike' if name in ('HexStrike', 'HexStrike AI') else name

fw_raw = collections.Counter()
fw_conf = collections.Counter()  # 不含 ?
fw_sus = collections.Counter()
for r in ROWS:
    for f in tags(r['framework']):
        fw_raw[f] += 1
        n = fw_norm(f.rstrip('?'))
        if f.endswith('?'):
            fw_sus[n] += 1
        else:
            fw_conf[n] += 1
fw_all = collections.Counter()
for k, v in fw_conf.items():
    fw_all[k] += v
for k, v in fw_sus.items():
    fw_all[k] += v

# ---------- 模型：與 models.md 一致的 14 筆行動（只計實戰觀測、同一行動只算一次）
# 主力 / 其他 欄位照抄 models.md「納入計算的行動與來源」表，由此重算排行。
CAMPAIGNS = [
    # (short name, event id or None, main families, other families)
    ('ARTEX 韓國金融（CrowdStrike／Zscaler／Hunt.io）', 'KR-02',
     ['DeepSeek', 'GLM', 'Grok'], []),
    ('ARTEX 犯罪行動（Check Point）', 'GL-33',
     ['DeepSeek', 'Kimi'], ['Claude', 'GLM']),
    ('ARTEX VAPOR PANDA（CrowdStrike）', 'GL-26',
     ['DeepSeek'], []),
    ('Cairn CL-STA-1238（Unit 42）', 'US-14',
     ['GLM', 'DeepSeek'], []),
    ('Strix＋Cairn＋Hermes SOUL 行動（Gambit）', 'US-06',
     ['Claude', 'GLM', 'DeepSeek'], []),
    ('Cairn 亞洲政府（Vulone）', 'GL-23',
     ['DeepSeek'], []),
    ('Hermes knaithe（Unit 42）', 'GL-45',
     ['DeepSeek'], ['GPT', 'Claude', 'Qwen', 'GLM', 'Kimi', 'MiniMax']),
    ('Hermes BUGSTER（Unit 42）', 'IN-04',
     ['DeepSeek'], ['Claude', 'GPT', 'GLM']),
    ('Hermes／OpenClaw 台灣政府（Dream）', 'TW-06',
     ['DeepSeek'], []),
    ('BOSSAI 網格（Acronis）', 'TW-18',
     ['DeepSeek', 'GLM', 'Qwen'], ['Gemma', 'Grok', 'MiniMax', 'Claude', 'GPT']),
    ('PentAGI CARLIY0S（Straiker）', 'LATAM-02',
     ['Claude', 'Grok', 'Kimi'], []),
    ('PentAGI GTG-50020／50029（Anthropic）', 'GL-08',
     ['Claude'], []),
    ('OpenClaw 寄生獸（CounterCraft）', 'GL-48',
     ['MiniMax', 'DeepSeek'], []),
    ('HexStrike 旅宿業（Cybernews，〔中〕）', 'GL-44',
     ['Claude'], []),
    ('Strix 日本 NemesIIS（JPCERT/CC，JP-24）', 'JP-24',
     ['DeepSeek'], []),
]
FAMILIES = ['DeepSeek', 'Claude', 'GLM', 'Grok', 'Kimi', 'MiniMax', 'Qwen', 'GPT', 'Gemma']
camp_main = collections.Counter()
camp_appear = collections.Counter()
for _n, _i, main, other in CAMPAIGNS:
    for f in main:
        camp_main[f] += 1
        camp_appear[f] += 1
    for f in other:
        camp_appear[f] += 1

# events.csv models 欄「提及」（另一套算法，事件數；不當作主力排行）
FAM_PAT = [
    ('DeepSeek', r'deepseek'),
    ('Claude', r'claude|anthropic'),
    ('GLM', r'\bglm\b|智譜|zhipu'),
    ('Grok', r'\bgrok\b'),
    ('Kimi', r'\bkimi\b'),
    ('MiniMax', r'minimax'),
    ('Qwen', r'\bqwen\b'),
    ('GPT', r'\bgpt\b|chatgpt|openai'),
    ('Gemma', r'\bgemma\b'),
    ('Codex', r'\bcodex\b'),
    ('Gemini', r'\bgemini\b'),
]
mention_ev = collections.Counter()
n_with_models = 0
for r in ROWS:
    raw = r['models'] or ''
    if not raw.strip():
        continue
    n_with_models += 1
    low = raw.lower()
    hit = set()
    for fam, pat in FAM_PAT:
        if re.search(pat, low, re.I):
            hit.add(fam)
    for fam in hit:
        mention_ev[fam] += 1

# ---------- 來源類型（依「第一個來源」網域，可導出但不完美）
GOV_EXACT = {
    'cisa.gov', 'ic3.gov', 'ncsc.gov.uk', 'gov.uk', 'cyber.gc.ca', 'cyber.gov.au',
    'bsi.bund.de', 'cert.europa.eu', 'enisa.europa.eu', 'cert-in.org.in',
    'moda.gov.tw', 'mjib.gov.tw', 'ey.gov.tw', 'cib.npa.gov.tw', 'pbs.npa.gov.tw',
    'npa.gov.tw', 'npa.go.jp', 'jpcert.or.jp', 'soumu.go.jp', 'kantei.go.jp',
    'nisc.go.jp', 'nict.go.jp', 'ipa.go.jp', 'cas.go.jp', 'jpcert.or.jp', 'csa.gov.sg', 'bacs.admin.ch', 'gov.pl', 'kdi.re.kr', 'kisa.or.kr', 'fsc.go.kr', 'korea.kr',
    'cac.gov.cn', 'cverc.org.cn', 'cert.org.cn', 'mps.gov.cn', 'www.gov.cn',
    'fmprc.gov.cn', 'ases.gouv.fr', 'cert.cyber.gouv.fr', 'ssi.gouv.fr',
    'ncsc.admin.ch', 'asd.gov.au', 'acsc.gov.au', 'asic.gov.au',
    'bankofcanada.ca', 'fincen.gov', 'treasury.gov', 'justice.gov',
    'dhs.gov', 'fbi.gov', 'whitehouse.gov', 'congress.gov',
    'ppg.ly.gov.tw', 'ly.gov.tw', 'moea.gov.tw', 'ncc.gov.tw',
    'police.gov.sg', 'mha.gov.sg', 'cert-fr.gouv.fr',
}
GOV_SUFFIX = ('.gov', '.gov.tw', '.gov.uk', '.gov.cn', '.go.jp', '.gouv.fr',
              '.gc.ca', '.gov.au', '.europa.eu', '.admin.ch', '.go.kr')
VENDOR_EXACT = {
    'crowdstrike.com', 'microsoft.com', 'unit42.paloaltonetworks.com',
    'paloaltonetworks.com', 'checkpoint.com', 'research.checkpoint.com',
    'security.com', 'blog.talosintelligence.com', 'talosintelligence.com',
    'sysdig.com', 'wiz.io', 'datadoghq.com', 'securitylabs.datadoghq.com',
    'sentinelone.com', 'trendmicro.com', 'kaspersky.com', 'securelist.com',
    'bitdefender.com', 'cloud.google.com', 'blog.google', 'anthropic.com',
    'openai.com', 'cdn.openai.com', 'aws.amazon.com', 'elastic.co',
    'recordedfuture.com', 'hunt.io', 'gambit.security', 'straiker.ai',
    'acronis.com', 'socradar.io', 'greynoise.io', 'censys.com', 'vulone.com',
    'norforge.io', 'cyberscoop.com',  # cyberscoop is media actually
    'docs.litellm.ai', 'github.com',
    'gmo-cybersecurity.com', 'scutum.jp', 's2w.inc', 'ahnlab.com', 'huggingface.co',
    'workos.com', 'barracuda.com', 'malbearlabs.com', 'zscaler.com', 'sophos.com',
    'countercraftsec.com', 'perplexity.ai', 'doordash.com', 'collegeboard.org',
    'neoscorp.jp', 'raksul.com', 'cht.com.tw', 'near.ai', 'kernel.sh', 'railway.com',
    'lnbits.com', 'aha.org', 'bitrise.io', 'about.gitlab.com',
}
# 從 vendor 撤回誤放
VENDOR_EXACT -= {'cyberscoop.com'}
MEDIA_HINT = (
    'reuters.com', 'cna.com.tw', 'yna.co.kr', 'thehackernews.com', 'bleepingcomputer.com',
    'ithome.com.tw', 'ctee.com.tw', 'taipeitimes.com', 'ltn.com.tw', 'udn.com',
    'mybroadband.co.za', 'bbc.com', 'nytimes.com', 'apnews.com', 'bloomberg.com',
    'theregister.com', 'wired.com', 'techcrunch.com', 'forbes.com', 'cnn.com',
    'scmp.com', 'zaobao.com', 'zaobao.com.sg', 'qq.com', 'news.cn', 'xinhuanet.com',
    'people.com.cn', 'cyberscoop.com', 'securityweek.com', 'darkreading.com',
    'therecord.media', 'axios.com', 'politico.com', 'ft.com', 'wsj.com',
    'ettoday.net', 'setn.com', 'tvbs.com.tw', 'pts.org.tw', 'cnyes.com',
    'storm.mg', 'chinatimes.com', 'bcc.com.tw', 'public.fr', 'lemonde.fr',
    'sueddeutsche.de', 'spiegel.de', 'asahi.com', 'nikkei.com', 'nhk.or.jp',
    'chosun.com', 'joongang.co.kr', 'hani.co.kr', 'hankyung.com', 'mbn.co.kr',
    'abc.net.au', 'smh.com.au', 'theguardian.com', 'independent.co.uk',
    'cbc.ca', 'ctvnews.ca', 'cybersecuritydive.com', 'isec.news',
    'helpnetsecurity.com', 'securityaffairs.com', 'hackread.com',
    'mp.weixin.qq.com', 'thepaper.cn', 'infoworld.com', 'zdnet.com',
    'computerweekly.com', 'scmagazine.com', 'bankinfosecurity.com',
    'sina.com.cn', 'chinanews.com', 'gmw.cn', '10jqka.com.cn', 'japantimes.co.jp',
    'nhk.or.jp', 'news.web.nhk', 'gmanetwork.com', 'heraldcorp.com', 'fnnews.com',
    'etoday.co.kr', 'thestandard.com.hk', 'thairath.co.th', 'business-standard.com',
    'telegraph.co.uk', 'ansa.it', 'interfax.com.ua', 'kommersant.ru',
    'infosecurity-magazine.com', 'thenationalnews.com', 'globo.com', 'infobae.com',
    'cybernews.com', 'arstechnica.com', 'theverge.com', 'nextgov.com', 'etnews.com',
    'cn-sec.com',
)

def host_matches(host, domains):
    return any(host == d or host.endswith('.' + d) for d in domains)

def src_kind(url):
    host = urlparse(url.strip()).netloc.lower()
    if host.startswith('www.'):
        host = host[4:]
    extra_gov = ('.mil', '.gov.sg', '.gov.pl', '.gov.hk', '.gov.vn', '.go.id')
    if host_matches(host, GOV_EXACT) or host.endswith(GOV_SUFFIX) or host.endswith(extra_gov):
        return '政府／CERT'
    if host_matches(host, VENDOR_EXACT) or host.endswith(('.kasperskycontenthub.com',)):
        return '廠商／研究'
    if host_matches(host, MEDIA_HINT):
        return '媒體'
    return '其他／未分類'

first_kind = collections.Counter()
any_gov = any_vendor = 0
unclass_hosts = collections.Counter()
for r in ROWS:
    srcs = [s.strip() for s in r['sources'].split('|') if s.strip()]
    kinds = [src_kind(u) for u in srcs]
    first_kind[kinds[0] if kinds else '其他／未分類'] += 1
    if '政府／CERT' in kinds:
        any_gov += 1
    if '廠商／研究' in kinds:
        any_vendor += 1
    if kinds and kinds[0] == '其他／未分類':
        h = urlparse(srcs[0]).netloc.lower()
        if h.startswith('www.'):
            h = h[4:]
        unclass_hosts[h] += 1

# ---------- VT
vt_type = collections.Counter(r['type'] for r in VT)
vt_scope = collections.Counter(r['scope'] for r in VT)
vt_flag = collections.Counter()
for r in VT:
    fs = [x for x in (r.get('flags') or '').split(';') if x]
    if not fs:
        vt_flag['（無旗標）'] += 1
    for f in fs:
        vt_flag[f] += 1
n_flagged = sum(1 for r in VT if r.get('flags'))
n_with_eid = sum(1 for r in VT if r.get('event_ids'))
n_with_inf = sum(1 for r in VT if r.get('event_ids_inferred') and not r.get('event_ids'))
n_no_eid = sum(1 for r in VT if not r.get('event_ids') and not r.get('event_ids_inferred'))


def mal_of(r):
    v = r.get('vt_malicious', '')
    try:
        return int(v)
    except ValueError:
        return None

mal_b = collections.Counter()
for r in VT:
    m = mal_of(r)
    if m is None:
        mal_b['無 VT 紀錄'] += 1
    elif m == 0:
        mal_b['0'] += 1
    elif m <= 3:
        mal_b['1–3'] += 1
    elif m <= 9:
        mal_b['4–9'] += 1
    else:
        mal_b['≥10'] += 1

# ---------- 國家排序：台中日韓優先，其餘依件數、再依區域與名稱
def cty_sort_key(c):
    if c in EAST_FIRST:
        return (0, EAST_FIRST.index(c))
    return (1, -ctyc[c], REGION.get(c, 'Ｚ'), c)

all_countries = sorted(set(list(ctyc) + list(src_tags) + list(also)), key=cty_sort_key)
TOP_XTAB = EAST_FIRST + ['美國', '英國', '全球']
# 其餘件數 ≥ 3 者也列入交叉表，避免表格過寬
for c, n in ctyc.most_common():
    if c not in TOP_XTAB and n >= 3:
        TOP_XTAB.append(c)

n911 = sum(cnt_m[m] for m in ('2026-09', '2026-10', '2026-11'))
tw = [r for r in ROWS if r['country'] == '台灣']
n_jan_aug = sum(cnt_m[m] for m in MONTHS[:8])
n_artex = sum(1 for r in ROWS if has_fw(r, 'ARTEX'))
n_artex_c = sum(1 for r in ROWS if fw_status(r, 'ARTEX') == '確認')
n_artex_s = sum(1 for r in ROWS if fw_status(r, 'ARTEX') == '疑似')

# ===================================================================== 圖
pngs = []
try:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib import font_manager as fm
    cand = [f for f in fm.findSystemFonts() if re.search(
        r'NotoSansCJK|NotoSansTC|Noto Sans CJK|wqy|PingFang|JhengHei', f, re.I)]
    if cand:
        fm.fontManager.addfont(cand[0])
        fam = fm.FontProperties(fname=cand[0]).get_name()
        plt.rcParams['font.sans-serif'] = [fam]
        plt.rcParams['font.family'] = 'sans-serif'
        plt.rcParams['axes.unicode_minus'] = False
        os.makedirs('images', exist_ok=True)

        # 類別橫條
        fig, ax = plt.subplots(figsize=(9.2, 4.6), dpi=140)
        vals = [catc[c] for c in CATS]
        colors = ['#c0392b', '#2980b9', '#e67e22', '#8e44ad', '#16a085', '#7f8c8d', '#d4ac0d']
        y = list(range(len(CATS)))[::-1]
        ax.barh(y, vals, color=colors, edgecolor='white')
        ax.set_yticks(y)
        ax.set_yticklabels([CSH[c] for c in CATS])
        for i, v in zip(y, vals):
            ax.text(v + 0.6, i, f'{v}（{pct(v, N)}）', va='center', fontsize=9)
        ax.set_xlabel('件數')
        ax.set_xlim(0, max(vals) * 1.28)
        ax.set_title(f'2026 年 AI 資安事件依類別（共 {N} 件；資料截止 {CUTOFF}）')
        ax.spines[['top', 'right']].set_visible(False)
        fig.tight_layout()
        fig.savefig('images/stats-category.png')
        plt.close()
        pngs.append('images/stats-category.png')

        # 國家橫條（件數前 12 名，含「全球」）
        topc = ctyc.most_common(12)
        fig, ax = plt.subplots(figsize=(9.2, 5.4), dpi=140)
        names = [c for c, _ in topc][::-1]
        vals = [n for _, n in topc][::-1]
        ax.barh(range(len(names)), vals, color='#2471a3', edgecolor='white')
        ax.set_yticks(range(len(names)))
        ax.set_yticklabels(names)
        for i, v in enumerate(vals):
            ax.text(v + 0.5, i, f'{v}（{pct(v, N)}）', va='center', fontsize=9)
        ax.set_xlabel('件數（受害／發布國）')
        ax.set_xlim(0, max(vals) * 1.28)
        ax.set_title(f'事件數最多的 12 個國家／地區（共 {N} 件；「全球」＝跨國或無單一受害國）')
        ax.spines[['top', 'right']].set_visible(False)
        fig.tight_layout()
        fig.savefig('images/stats-country.png')
        plt.close()
        pngs.append('images/stats-country.png')
except Exception as e:
    print('PNG skipped:', e, file=sys.stderr)

sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import plot_category_trends as ptrend
motion = ptrend.compute_motion(cat_m)
try:
    paths, _ = ptrend.render_all(cat_m, MAXD, N, 'images')
    for k in ('stacked', 'small', 'small_free', 'heatmap', 'period'):
        pngs.append(paths[k])
except Exception as e:
    print('category-trend PNG skipped:', e, file=sys.stderr)

# ===================================================================== markdown
o = []
w = o.append

w('# 2026 年 AI 資安事件統計總覽')
w('')
w(f'[← 回到總覽](README.md)｜資料：[`data/events.csv`](data/events.csv)（{N} 件）、[`data/vt-iocs.csv`](data/vt-iocs.csv)（{len(VT):,} 筆）｜資料截止 {CUTOFF}（最新事件日 {MAXD}）｜產生器：[`scripts/build_statistics.py`](scripts/build_statistics.py)')
w('')
w('> 本文**所有件數與百分比**都由腳本直接從上述 CSV 計算，並與 README 的短表一致。百分比以該表的分母計算，四捨五入至小數第 1 位，加總可能不是 100%。日期一律為**公開揭露日**，不是事件發生日。只做防禦與研究整理。')
w('')

# ---- 1 總覽
w('## 1. 總覽')
w('')
w(f'> 計算方式：`data/events.csv` 列數；可信度取 `credibility` 欄；截止日為整理日 {CUTOFF}，最新事件日取 `date` 欄最大值。')
w('')
w('| 項目 | 數字 |')
w('|---|---|')
w(f'| 收錄事件 | **{N}** |')
w(f'| 資料截止（台北時間） | {CUTOFF} |')
w(f'| 最新事件公開揭露日 | {MAXD} |')
w(f'| 可信度 高 | {cred["高"]}（{pct(cred["高"], N)}） |')
w(f'| 可信度 中 | {cred["中"]}（{pct(cred["中"], N)}） |')
w(f'| 可信度 低 | {cred["低"]}（{pct(cred["低"], N)}） |')
w(f'| 9–11 月 | {n911}（{pct(n911, N)}） |')
w(f'| 1–8 月 | {n_jan_aug}（{pct(n_jan_aug, N)}） |')
w(f'| 12 月（僅至 {MAXD}） | {cnt_m["2026-12"]}（{pct(cnt_m["2026-12"], N)}；不可與整月比較） |')
w(f'| `framework` 有值 | {sum(1 for r in ROWS if r["framework"])}（{pct(sum(1 for r in ROWS if r["framework"]), N)}） |')
w(f'| `models` 有值 | {n_with_models}（{pct(n_with_models, N)}；僅來源明載才填） |')
w(f'| ARTEX 相關（含疑似） | {n_artex}（確認 {n_artex_c}、疑似 {n_artex_s}） |')
w('')

# ---- 2 類別
w('## 2. 依類別')
w('')
w('> 計算方式：每件事件恰好一個 `category`，件數加總等於總事件數。')
w('')
w('| 類別 | 件數 | 占比 | 高 | 中 | 低 |')
w('|---|---:|---:|---:|---:|---:|')
for c in CATS:
    cr = collections.Counter(r['credibility'] for r in ROWS if r['category'] == c)
    w(f'| {c} | **{catc[c]}** | {pct(catc[c], N)} | {cr["高"]} | {cr["中"]} | {cr["低"]} |')
w(f'| **合計** | **{N}** | 100% | {cred["高"]} | {cred["中"]} | {cred["低"]} |')
w('')
w('```mermaid')
w('xychart-beta')
w(f'    title "依類別（共 {N} 件）"')
w('    x-axis [' + ', '.join(f'"{CSH[c]}"' for c in CATS) + ']')
w(f'    y-axis "件數" 0 --> {((max(catc[c] for c in CATS) // 10) + 1) * 10}')
w('    bar [' + ', '.join(str(catc[c]) for c in CATS) + ']')
w('```')
w('')
if 'images/stats-category.png' in pngs:
    w('![依類別](images/stats-category.png)')
    w('')

# ---- 3 月份
w('## 3. 依月份（公開揭露日）')
w('')
w('> 計算方式：以 `date` 的前 7 字（`YYYY-MM`）分月；僅知月份、沒有日的事件（如 `2026-02`）計入該月。12 月僅統計至最新事件日，不可與整月比較。')
w('')
w('| 月份 | 件數 | 占比 | 較上月 | 高 | 中 | 低 |')
w('|---|---:|---:|---:|---:|---:|---:|')
for i, m in enumerate(MONTHS):
    cr = collections.Counter(r['credibility'] for r in ROWS if mo(r) == m)
    if i == 0 or m == '2026-12':
        delta = '—'
    else:
        d = cnt_m[m] - cnt_m[MONTHS[i - 1]]
        delta = f'{d:+d}'
    lab = f'{m}*' if m == '2026-12' else m
    w(f'| {lab} | **{cnt_m[m]}** | {pct(cnt_m[m], N)} | {delta} | {cr["高"]} | {cr["中"]} | {cr["低"]} |')
w(f'| **合計** | **{N}** | 100% |  | {cred["高"]} | {cred["中"]} | {cred["低"]} |')
w('')
w(f'> \\* 2026-12 僅統計至 {MAXD}（資料截止 {CUTOFF}）。僅知月份（無日）的事件共 {sum(1 for r in ROWS if len(r["date"]) == 7)} 件，依其月份計入。')
w('')
w('```mermaid')
w('xychart-beta')
w(f'    title "每月事件數（公開揭露日；12 月僅至 {MAXD}）"')
w('    x-axis [' + ', '.join(f'"{lab}"' for lab in MLAB) + ']')
w(f'    y-axis "件數" 0 --> {((max(cnt_m.values()) // 10) + 1) * 10}')
w('    bar [' + ', '.join(str(cnt_m[m]) for m in MONTHS) + ']')
w('```')
w('')
w('### 3.1 各類別隨時間的變化')
w('')
w('堆疊長條適於看各月**總量與類別組成**（見 3.2），但不適於看**單一類別**自己怎麼變。以下圖表回答：哪一類成長最快、哪一類相對穩定、哪一類是近期才明顯增加。更完整的逐月敘述與階段分析見 [`monthly-trends.md`](monthly-trends.md)。')
w('')
if motion:
    w(ptrend.analysis_markdown(motion))
    w('')
if 'images/category-trend-small-multiples.png' in pngs:
    w('**小倍數圖（共用縱軸）**：每個類別一張小圖、七張共用同一縱軸，可直接比較各類高低與起伏。圖上標首見月與 1–8 月／9–11 月合計。空心點為 12 月（部分月份）。')
    w('')
    w('![各類別每月事件數（小倍數圖，共用縱軸）](images/category-trend-small-multiples.png)')
    w('')
    w('**小倍數圖（獨立縱軸）**：各圖縱軸尺度不同，只適於看該類自身起伏，**不能**用線的高低比較不同類的件數。')
    w('')
    w('![各類別每月事件數（小倍數圖，獨立縱軸）](images/category-trend-small-multiples-free-yaxis.png)')
    w('')
    w('**熱圖**：類別 × 月份，格內為件數，便於看出何時開始出現、何時變密。')
    w('')
    w('![類別 × 月份熱圖](images/category-month-heatmap.png)')
    w('')
    w('**月均比較**：各類 1–8 月月均相對 9–11 月月均（12 月不納入）；柱頂為倍率。這張圖最直接回答「哪一類成長最快」。倍率含蒐集偏誤，解釋見上方〔分析〕。')
    w('')
    w('![各類別月均：1–8 月相對 9–11 月](images/category-period-avg.png)')
    w('')
w('### 3.2 總量與組成')
w('')
w('堆疊長條只用來看各月合計與類別占比；單一類別的走勢見 3.1。')
w('')
if 'images/monthly-trend.png' in pngs:
    w('![每月事件總量與類別組成（堆疊長條）](images/monthly-trend.png)')
    w('')

# ---- 4 國家
w('## 4. 依國家／地區')
w('')
w('> 計算方式：「受害／發布」＝`country`（主檔所屬國家或發布國）；「歸因來源」＝`source_country_tags` 出現次數（一件可含多個標籤，含疑似）；「受波及」＝`also_affects` 出現次數。排序：台灣、中國、日本、韓國優先，其餘依受害／發布件數。跨國或無單一受害國者歸「全球」。')
w('')
w('| 國家／地區 | 區域 | 受害／發布 | 占比 | 歸因來源 | 受波及 |')
w('|---|---|---:|---:|---:|---:|')
for c in all_countries:
    w(f'| {clink(c)} | {REGION.get(c, "—")} | {ctyc[c]} | {pct(ctyc[c], N) if ctyc[c] else "—"} | {src_tags[c]} | {also[c]} |')
w(f'| **合計（事件）** |  | **{N}** | 100% |  |  |')
w('')
w('> 歸因統計只計入資料庫已標記的來源國；「說中文的操作者」等弱歸因亦計入（各事件欄位有註明強度），請勿直接解讀為國家行為。一件事件的歸因標籤數可以多於 1，故「歸因來源」加總不必等於事件數。')
w('')
w('```mermaid')
w('xychart-beta')
w('    title "事件數最多的國家／地區（受害／發布）"')
top12 = ctyc.most_common(12)
w('    x-axis [' + ', '.join(f'"{c}"' for c, _ in top12) + ']')
w(f'    y-axis "件數" 0 --> {((top12[0][1] // 10) + 1) * 10}')
w('    bar [' + ', '.join(str(n) for _, n in top12) + ']')
w('```')
w('')
if 'images/stats-country.png' in pngs:
    w('![依國家（前 12 名）](images/stats-country.png)')
    w('')

# 歸因來源單獨一表（非零）
w('### 4.1 被歸因為攻擊來源（含疑似）')
w('')
w('> 計算方式：與上表「歸因來源」欄相同，只列出大於 0 者，依次數排序。')
w('')
w('| 來源國 | 事件數（標籤次數） | 占全部事件 |')
w('|---|---:|---:|')
for c, n in src_tags.most_common():
    w(f'| {clink(c)} | {n} | {pct(n, N)} |')
w('')

# ---- 5 國家 × 類別
w('## 5. 國家 × 類別（主要國家）')
w('')
w('> 計算方式：以 `country` × `category` 交叉計數。先列台灣、中國、日本、韓國，再列件數較多的其他國家；其餘合併為「其他」。')
w('')
other_n = N - sum(ctyc[c] for c in TOP_XTAB)
w('| 國家 | ' + ' | '.join(CSH[c] for c in CATS) + ' | 合計 |')
w('|---|' + '---:|' * (len(CATS) + 1))
for c in TOP_XTAB:
    w(f'| {c} | ' + ' | '.join(str(cat_c[c][k]) for k in CATS) + f' | **{ctyc[c]}** |')
other_cat = collections.Counter(r['category'] for r in ROWS if r['country'] not in TOP_XTAB)
w('| 其他 | ' + ' | '.join(str(other_cat[k]) for k in CATS) + f' | **{other_n}** |')
w('| **合計** | ' + ' | '.join(str(catc[k]) for k in CATS) + f' | **{N}** |')
w('')

# ---- 6 月份 × 類別
w('## 6. 月份 × 類別')
w('')
w('> 計算方式：以公開揭露月（`date[:7]`）× `category` 交叉計數。')
w('')
w('| 月份 | ' + ' | '.join(CSH[c] for c in CATS) + ' | 合計 |')
w('|---|' + '---:|' * (len(CATS) + 1))
for m in MONTHS:
    lab = f'{m}*' if m == '2026-12' else m
    w(f'| {lab} | ' + ' | '.join(str(cat_m[m][k]) for k in CATS) + f' | **{cnt_m[m]}** |')
w('| **合計** | ' + ' | '.join(str(catc[k]) for k in CATS) + f' | **{N}** |')
w('')

# ---- 7 產業／受害類型
w('## 7. 依產業或受害類型')
w('')
w('資料沒有獨立的「產業」或「受害類型」欄位；`victims` 是自由描述（例如「台灣十餘家企業與網路平台（官方未公布名單）」），無法可靠自動分類，故**本節略過**，以免製造不準的產業統計。')
w('')
w('[`artex.md`](artex.md) 第五節有針對 ARTEX 子集、以人工閱讀報告後整理的受害產業描述，範圍小於本資料庫，且不是從單一欄位算出，故不在此重算。')
w('')

# ---- 8 框架
w('## 8. 依攻擊框架')
w('')
w(f'> 計算方式：讀取 `framework` 欄（`;` 分隔）。一件事件可含多個框架，故各列加總會大於「至少有一個框架的事件數」。`ARTEX?` 計入「疑似」。`HexStrike` 與 `HexStrike AI` 在資料裡是兩種寫法，下表合併為 HexStrike，原始分別為 HexStrike AI {fw_raw.get("HexStrike AI", 0)}、HexStrike {fw_raw.get("HexStrike", 0)}。')
w('')
n_has_fw = sum(1 for r in ROWS if r['framework'])
w('| 框架 | 確認 | 疑似 | 合計 | 占全部事件 | 占有框架事件 |')
w('|---|---:|---:|---:|---:|---:|')
for f, tot in fw_all.most_common():
    w(f'| {f} | {fw_conf[f]} | {fw_sus[f]} | **{tot}** | {pct(tot, N)} | {pct(tot, n_has_fw)} |')
w(f'| （事件至少標記一個框架） |  |  | **{n_has_fw}** | {pct(n_has_fw, N)} | 100% |')
w('')
w('```mermaid')
w('xychart-beta')
w('    title "框架出現次數（含疑似）"')
topfw = fw_all.most_common(8)
w('    x-axis [' + ', '.join(f'"{f}"' for f, _ in topfw) + ']')
w(f'    y-axis "件數" 0 --> {((topfw[0][1] // 10) + 1) * 10}')
w('    bar [' + ', '.join(str(n) for _, n in topfw) + ']')
w('```')
w('')

# ---- 9 模型
w('## 9. 依 AI 模型')
w('')
w('> 這裡有兩套數字，不可混用。**(A)** 與 [`models.md`](models.md) 完全相同：只計 14 筆有來源的實戰「行動」（同一行動被多家報導只算一次；不計官方支援清單、不計 FBI／Sophos／SentinelOne 等綜整報告）。「主力」＝來源寫明實際拿來跑攻擊；「出現」另含設定、試用、提及或拒絕攻擊。**(B)** 是 `events.csv` 的 `models` 欄提及次數（以家族關鍵字比對），分母是有填該欄的事件，不是行動數。')
w('')
w('### 9.1 實戰行動排行（與 models.md 一致，14 筆行動）')
w('')
# 同分同名次
ranked = []
for f in FAMILIES:
    ranked.append((camp_main[f], camp_appear[f], f))
# 排序：主力降序、出現降序、既定家族序
order = {f: i for i, f in enumerate(FAMILIES)}
ranked.sort(key=lambda x: (-x[0], -x[1], order[x[2]]))
w('| 排名 | 模型家族 | 主力使用（行動數） | 出現（含設定／試用／拒絕） | 占 14 筆行動（主力） |')
w('|---|---|---:|---:|---:|')
prev_main = None
rank_i = 0
shown = 0
for main, appear, f in ranked:
    shown += 1
    if prev_main != main:
        rank_i = shown
        prev_main = main
    label = f'**{f}**' if main else f
    rk = rank_i if main else '—'
    w(f'| {rk} | {label} | {main} | {appear} | {pct(main, len(CAMPAIGNS))} |')
w('')
w(f'納入的 14 筆行動與事件 ID：' + '、'.join(f'{n}（{i}）' for n, i, _m, _o in CAMPAIGNS) + '。詳細出處見 [`models.md`](models.md)。')
w('')
w('### 9.2 事件資料庫中的模型提及（events.csv 的 models 欄）')
w('')
w(f'> 計算方式：{n_with_models} 件有填 `models`（占全部 {pct(n_with_models, N)}）。以家族關鍵字（DeepSeek、Claude／Anthropic、GLM、Grok、Kimi、MiniMax、Qwen、GPT／ChatGPT／OpenAI、Gemma、Codex、Gemini）不區分大小寫比對；一件可命中多個家族。這不是「主力」統計，也包含「拒絕攻擊」「僅設定」「未確定」。')
w('')
w('| 模型家族 | 提及事件數 | 占有 models 欄事件 | 占全部事件 |')
w('|---|---:|---:|---:|')
for fam, n in mention_ev.most_common():
    w(f'| {fam} | {n} | {pct(n, n_with_models)} | {pct(n, N)} |')
w('')

# ---- 10 ARTEX
w('## 10. ARTEX：依月份、依國家')
w('')
w('> 計算方式：`framework` 含 `ARTEX` 或 `ARTEX?`。確認與疑似分列。國家取事件主檔 `country`。')
w('')
w('| 月份 | 確認 | 疑似 | 合計 | 占當月事件 |')
w('|---|---:|---:|---:|---:|')
for m in MONTHS:
    rs = [r for r in ROWS if mo(r) == m]
    c = sum(1 for r in rs if fw_status(r, 'ARTEX') == '確認')
    s = sum(1 for r in rs if fw_status(r, 'ARTEX') == '疑似')
    lab = f'{m}*' if m == '2026-12' else m
    w(f'| {lab} | {c} | {s} | **{c + s}** | {pct(c + s, cnt_m[m]) if cnt_m[m] else "—"} |')
w(f'| **合計** | **{n_artex_c}** | **{n_artex_s}** | **{n_artex}** | {pct(n_artex, N)} |')
w('')
artex_cty = collections.Counter()
artex_cty_c = collections.Counter()
artex_cty_s = collections.Counter()
for r in ROWS:
    st = fw_status(r, 'ARTEX')
    if not st:
        continue
    artex_cty[r['country']] += 1
    if st == '確認':
        artex_cty_c[r['country']] += 1
    else:
        artex_cty_s[r['country']] += 1
w('| 國家／地區 | 確認 | 疑似 | 合計 | 占該國事件 |')
w('|---|---:|---:|---:|---:|')
for c, tot in sorted(artex_cty.items(), key=lambda kv: (-kv[1], cty_sort_key(kv[0]))):
    w(f'| {clink(c)} | {artex_cty_c[c]} | {artex_cty_s[c]} | **{tot}** | {pct(tot, ctyc[c])} |')
w(f'| **合計** | **{n_artex_c}** | **{n_artex_s}** | **{n_artex}** | {pct(n_artex, N)} |')
w('')
w('ARTEX 專題（能力、歸因、IOC、偵測建議）見 [`artex.md`](artex.md)；VirusTotal 佐證見 [`vt-enrichment.md`](vt-enrichment.md)。')
w('')

# ---- 11 9–11 月
w('## 11. 9–11 月焦點')
w('')
w(f'> 計算方式：公開揭露日在 2026-09、2026-10、2026-11 的事件，共 {n911} 件，占全部 {pct(n911, N)}。此期間為深度蒐集期，與 1–8 月的差距不能直接當成攻擊量的倍數，見「限制」。')
w('')
rs911 = [r for r in ROWS if mo(r) in ('2026-09', '2026-10', '2026-11')]
cat911 = collections.Counter(r['category'] for r in rs911)
cty911 = collections.Counter(r['country'] for r in rs911)
fw911 = collections.Counter(fw_norm(f.rstrip('?')) for r in rs911 for f in tags(r['framework']))
w('| 月份 | 件數 | 占 9–11 月 | 占全年 | 代理入侵 | ARTEX 相關 |')
w('|---|---:|---:|---:|---:|---:|')
for m in ('2026-09', '2026-10', '2026-11'):
    art = sum(1 for r in ROWS if mo(r) == m and has_fw(r, 'ARTEX'))
    w(f'| {m} | **{cnt_m[m]}** | {pct(cnt_m[m], n911)} | {pct(cnt_m[m], N)} | {cat_m[m]["AI代理自動化入侵"]} | {art} |')
w(f'| **合計** | **{n911}** | 100% | {pct(n911, N)} | {cat911["AI代理自動化入侵"]} | {sum(1 for r in rs911 if has_fw(r, "ARTEX"))} |')
w('')
w('| 類別 | 9–11 月 | 占 9–11 月 | 其餘月份 | 占其餘月份 |')
w('|---|---:|---:|---:|---:|')
rest = N - n911
for c in CATS:
    a = cat911[c]
    b = catc[c] - a
    w(f'| {c} | {a} | {pct(a, n911)} | {b} | {pct(b, rest)} |')
w('')
w('| 國家／地區 | 9–11 月 | 占 9–11 月 | 占該國全年 |')
w('|---|---:|---:|---:|')
for c, n in sorted(cty911.items(), key=lambda kv: (-kv[1], cty_sort_key(kv[0]))):
    if n < 2:
        continue
    w(f'| {clink(c)} | {n} | {pct(n, n911)} | {pct(n, ctyc[c])} |')
w('')

# ---- 12 台灣
w('## 12. 台灣專表')
w('')
w(f'> 計算方式：主檔 `country` 為「台灣」的事件，共 {len(tw)} 件（占全部 {pct(len(tw), N)}）。另有 {also["台灣"]} 件主檔在他國／全球但 `also_affects` 含台灣；{src_tags["台灣"]} 件的 `source_country_tags` 含台灣（多為詐團機房所在地，不是「國家行為」）。')
w('')
w('| 項目 | 數字 |')
w('|---|---|')
w(f'| 台灣主檔事件 | **{len(tw)}**（{pct(len(tw), N)}） |')
twcred = collections.Counter(r['credibility'] for r in tw)
w(f'| 可信度 | 高 {twcred["高"]}、中 {twcred["中"]}、低 {twcred["低"]} |')
w(f'| 9–11 月 | {sum(1 for r in tw if mo(r) in ("2026-09","2026-10","2026-11"))}（占台灣 {pct(sum(1 for r in tw if mo(r) in ("2026-09","2026-10","2026-11")), len(tw))}） |')
w(f'| ARTEX 相關 | {sum(1 for r in tw if has_fw(r, "ARTEX"))}（確認 {sum(1 for r in tw if fw_status(r, "ARTEX")=="確認")}、疑似 {sum(1 for r in tw if fw_status(r, "ARTEX")=="疑似")}） |')
w('')
w('### 12.1 依類別')
w('')
w('| 類別 | 件數 | 占台灣 | 占該類全年 |')
w('|---|---:|---:|---:|')
twcat = collections.Counter(r['category'] for r in tw)
for c in CATS:
    if twcat[c]:
        w(f'| {c} | {twcat[c]} | {pct(twcat[c], len(tw))} | {pct(twcat[c], catc[c])} |')
w(f'| **合計** | **{len(tw)}** | 100% |  |')
w('')
w('### 12.2 依月份')
w('')
w('| 月份 | 件數 | 占台灣 | 類別分布 |')
w('|---|---:|---:|---|')
twm = collections.Counter(mo(r) for r in tw)
for m in MONTHS:
    rs = [r for r in tw if mo(r) == m]
    if not rs:
        continue
    dist = '、'.join(f'{CSH[c]} {n}' for c, n in collections.Counter(r["category"] for r in rs).items() if n)
    lab = f'{m}*' if m == '2026-12' else m
    w(f'| {lab} | {len(rs)} | {pct(len(rs), len(tw))} | {dist} |')
w('')
w('完整事件列表見 [`countries/taiwan/README.md`](countries/taiwan/README.md)。')
w('')

# ---- 13 VT
w('## 13. VirusTotal IoC 統計')
w('')
w(f'> 計算方式：讀取 [`data/vt-iocs.csv`](data/vt-iocs.csv) 共 {len(VT):,} 筆（查詢時間見該檔 `vt_query_time` 欄，為 2026-12-04 09:40–09:58 台北時間）。使用前請先讀 [`vt-enrichment.md`](vt-enrichment.md) 的限制：GameHook 雜湊不是惡意樣本、四個成員相同的 collection 只算一個來源、請勿整批封鎖。')
w('')
w('### 13.1 依類型與範圍')
w('')
w('| 類型 | 筆數 | 占比 |')
w('|---|---:|---:|')
for t, n in vt_type.most_common():
    w(f'| {t} | {n} | {pct(n, len(VT))} |')
w(f'| **合計** | **{len(VT)}** | 100% |')
w('')
w('| 範圍（scope） | 筆數 | 占比 | 說明 |')
w('|---|---:|---:|---|')
w(f'| repo | {vt_scope["repo"]} | {pct(vt_scope["repo"], len(VT))} | 來自本資料庫事件文件的 IoC，附 `event_ids` |')
w(f'| vt_pivot | {vt_scope["vt_pivot"]} | {pct(vt_scope["vt_pivot"], len(VT))} | VT collection 樞紐擴充；`event_ids_inferred` 為關鍵字推論 |')
w('')
w('### 13.2 依旗標')
w('')
w(f'> 一筆 IoC 可有多個旗標，故各列加總會大於「有旗標的筆數」（{n_flagged}，占 {pct(n_flagged, len(VT))}）。')
w('')
FLAG_NOTE = {
    '（無旗標）': '未加上列旗標',
    'low_detection': 'VT 惡意引擎 1–3',
    'no_detection': 'VT 惡意引擎 0',
    'shared_117_list': '屬成員完全相同的 117 筆清單（只算一個來源）',
    'shared_infra': '雲端／CDN 共用 IP，封鎖可能誤傷',
    'legit_service_host': '正常服務主機名稱（如 github.com），請勿整域封鎖',
    'no_vt_record': '當時查無 VT 報告',
    'suspected_legit_sideload': 'GameHook 雜湊：疑似被側載的合法簽章程式，非惡意樣本',
}
w('| 旗標 | 筆數 | 占全部 IoC | 說明 |')
w('|---|---:|---:|---|')
for f, n in vt_flag.most_common():
    w(f'| `{f}` | {n} | {pct(n, len(VT))} | {FLAG_NOTE.get(f, "")} |')
w('')
w('### 13.3 有無對應事件 ID')
w('')
w('> `event_ids` 為 repo 文件中的直接對應；`event_ids_inferred` 是依 collection 標題／關鍵字推論，可能有誤。')
w('')
w('| 情形 | 筆數 | 占比 |')
w('|---|---:|---:|')
w(f'| 有 `event_ids`（直接對應） | {n_with_eid} | {pct(n_with_eid, len(VT))} |')
w(f'| 僅有 `event_ids_inferred`（推論） | {n_with_inf} | {pct(n_with_inf, len(VT))} |')
w(f'| 兩者皆無 | {n_no_eid} | {pct(n_no_eid, len(VT))} |')
w('')
w('### 13.4 VT 惡意引擎數分佈')
w('')
w('| 惡意引擎數 | 筆數 | 占比 |')
w('|---|---:|---:|')
for k in ('無 VT 紀錄', '0', '1–3', '4–9', '≥10'):
    w(f'| {k} | {mal_b[k]} | {pct(mal_b[k], len(VT))} |')
w('')

# ---- 14 來源／可信度
w('## 14. 來源類型與可信度')
w('')
w('> 計算方式：可信度直接取 `credibility`。來源類型**不是**資料欄位，而是依「第一個來源網址」的網域分類：政府／CERT（`.gov`、各國 CERT／國安機關網域）、廠商／研究（Microsoft、CrowdStrike、Unit 42、Google、OpenAI 等）、媒體（路透、中央社、iThome 等）、其餘為其他／未分類。此分類可導出但並不完美（同一事件常同時有官方與媒體來源；部分官方說法只見媒體轉述）。')
w('')
w('| 第一個來源的類型 | 事件數 | 占比 |')
w('|---|---:|---:|')
for k in ('政府／CERT', '廠商／研究', '媒體', '其他／未分類'):
    w(f'| {k} | {first_kind[k]} | {pct(first_kind[k], N)} |')
w('')
w(f'若改看「任一來源」是否屬於該類：至少有一個政府／CERT 來源的事件 {any_gov} 件（{pct(any_gov, N)}）；至少有一個廠商／研究來源的 {any_vendor} 件（{pct(any_vendor, N)}）。')
w('')
if unclass_hosts:
    w('第一個來源被列為「其他／未分類」的網域（供核對，前 15 名）：')
    w('')
    w('| 網域 | 事件數 |')
    w('|---|---:|')
    for h, n in unclass_hosts.most_common(15):
        w(f'| `{h}` | {n} |')
    w('')
if not unclass_hosts:
    w('本版所有事件的第一個來源都已歸入上述三類。')
    w('')
w('### 14.1 可信度 × 類別')
w('')
w('| 類別 | 高 | 中 | 低 | 合計 |')
w('|---|---:|---:|---:|---:|')
for c in CATS:
    cr = collections.Counter(r['credibility'] for r in ROWS if r['category'] == c)
    w(f'| {c} | {cr["高"]} | {cr["中"]} | {cr["低"]} | {catc[c]} |')
w(f'| **合計** | {cred["高"]} | {cred["中"]} | {cred["低"]} | {N} |')
w('')

# ---- 15 限制
w('## 15. 限制')
w('')
w(f'1. **蒐集偏誤**：9–11 月是深度蒐集期（{n911} 件、月均 {n911/3:.1f}），1–8 月較淺（{n_jan_aug} 件、月均 {n_jan_aug/8:.1f}）。兩者差距不能直接解讀為攻擊量的真實倍數。詳見 [`monthly-trends.md`](monthly-trends.md) 的限制。')
w(f'2. **公開揭露日 ≠ 事件發生日**：本表以 `date`（公開揭露日）分月。例如台灣政府機關遭 AI 代理攻擊發生於 7 月、8 月才公開（TW-06）；FBI 稱 ARTEX 自 8 月起被惡意使用，相關專題多在 10–11 月才公開。')
w(f'3. **12 月為部分月份**：僅統計至 {MAXD}，{cnt_m["2026-12"]} 件不能與整月比較，也不能外推全月。')
w('4. **「全球」與歸因**：跨國事件歸「全球」，不會拆到各國；歸因含疑似與弱歸因，不可當成國家行為統計。')
w('5. **框架與模型**：`framework`／`models` 只在來源明載時填寫；沒填不代表沒有使用。模型主力排行只涵蓋 models.md 的 15 筆實戰行動，不是全部事件的普查。')
w('6. **產業略過**：沒有產業欄，不自行分類（見第 7 節）。')
w('7. **來源類型是推導的**：第 14 節依網域分類，官方內容經媒體轉述時，第一個來源可能被算成媒體。')
w('8. **VT IoC**：collection 樞紐查詢範圍仍是第四版 179 件快照；第五版 26 件、第六版 2 件與第七版多數事件尚未全面納入 IoC 查詢。第七版僅抽查 GL-54、GL-55、KR-17 的 6 筆去武化 IoC。旗標與限制見 [`vt-enrichment.md`](vt-enrichment.md)。')
w('')
w('## 16. 如何重現')
w('')
w('```bash')
w('python3 scripts/build_statistics.py')
w('# 讀取 data/events.csv、data/vt-iocs.csv，產生本檔並更新 README 短表')
w('# 亦呼叫 scripts/plot_category_trends.py，產生：')
w('#   images/monthly-trend.png（堆疊長條：總量與組成）')
w('#   images/category-trend-small-multiples.png（小倍數圖，共用縱軸）')
w('#   images/category-trend-small-multiples-free-yaxis.png（小倍數圖，獨立縱軸）')
w('#   images/category-month-heatmap.png')
w('#   images/category-period-avg.png')
w('#   以及 images/stats-category.png、stats-country.png')
w('# PNG 需 matplotlib 與 CJK 字型（如 Noto Sans CJK）；沒有時仍會產出 markdown')
w('```')
w('')

text = '\n'.join(o) + '\n'
text = re.sub(r'\n{3,}', '\n\n', text)
open('statistics.md', 'w', encoding='utf-8').write(text)
print('wrote statistics.md', len(text.splitlines()), 'lines; pngs=', pngs)

# ===================================================================== 更新 README 短表
def patch_readme():
    t = open('README.md', encoding='utf-8').read()
    banner = ('> 📊 **統計總覽**：類別、月份、國家、框架、模型、台灣專表與 VT IoC 等全部統計，'
              '由腳本從資料計算 → **[`statistics.md`](statistics.md)**\n>\n')
    if '統計總覽' not in t:
        t = t.replace('> 🔎 **VirusTotal', banner + '> 🔎 **VirusTotal', 1)
    # 摘要統計標題下加一句
    if '完整統計見' not in t:
        t = t.replace('## 摘要統計\n\n### 依類別',
                      '## 摘要統計\n\n完整統計（交叉表、框架、模型、台灣、VirusTotal IoC）見 **[`statistics.md`](statistics.md)**。\n\n### 依類別', 1)
    # 依類別表
    cat_tbl = ['| 類別 | 件數 | 占比 |', '|---|---:|---:|']
    for c in CATS:
        cat_tbl.append(f'| {c} | {catc[c]} | {pct(catc[c], N)} |')
    a0 = t.index('### 依類別')
    a1 = t.index('### 依月份')
    t = t[:a0] + '### 依類別\n\n' + '\n'.join(cat_tbl) + '\n\n' + t[a1:]
    # 依月份：不要寬長條欄，改占比 + mermaid
    mon_tbl = ['| 月份 | 件數 | 占比 |', '|---|---:|---:|']
    for m in MONTHS:
        lab = f'{m}*' if m == '2026-12' else m
        mon_tbl.append(f'| {lab} | {cnt_m[m]} | {pct(cnt_m[m], N)} |')
    mer = ['```mermaid', 'xychart-beta',
           f'    title "每月事件數（12 月僅至 {MAXD}）"',
           '    x-axis [' + ', '.join(f'"{lab}"' for lab in MLAB) + ']',
           f'    y-axis "件數" 0 --> {((max(cnt_m.values()) // 10) + 1) * 10}',
           '    bar [' + ', '.join(str(cnt_m[m]) for m in MONTHS) + ']',
           '```']
    note = (f'> \\* 2026-12 僅統計至 {MAXD}（資料截止 {CUTOFF}），不可與整月比較。'
            f'長條圖以 mermaid 另列，避免擠壓月份與件數欄。'
            f'各類別走勢（哪一類成長最快／相對穩定／近期才增加）見 [`monthly-trends.md`](monthly-trends.md) 第 2.2 節與 [`statistics.md`](statistics.md) 第 3.1 節。')
    new = '### 依月份（公開揭露日）\n\n' + '\n'.join(mon_tbl) + '\n\n' + '\n'.join(mer) + '\n\n' + note + '\n\n'
    a0 = t.index('### 依月份（公開揭露日）')
    a1 = t.index('### 被歸因為攻擊來源')
    t = t[:a0] + new + t[a1:]
    # 歸因表重算（保持連結）
    att_tbl = ['| 來源國 | 事件數 |', '|---|---:|']
    for c, n in src_tags.most_common():
        att_tbl.append(f'| {clink(c)} | {n} |')
    a0 = t.index('### 被歸因為攻擊來源')
    a1 = t.index('> 歸因統計只計入')
    t = t[:a0] + '### 被歸因為攻擊來源（含疑似）\n\n' + '\n'.join(att_tbl) + '\n\n' + t[a1:]
    open('README.md', 'w', encoding='utf-8').write(t)
    print('patched README.md')

patch_readme()
