# -*- coding: utf-8 -*-
"""由 data/events.csv 產生 monthly-trends.md，並呼叫 scripts/plot_category_trends.py 產生圖表：
images/monthly-trend.png（堆疊長條：總量與組成）、
images/category-trend-small-multiples.png（小倍數圖，共用縱軸）、
images/category-trend-small-multiples-free-yaxis.png（小倍數圖，獨立縱軸）、
images/category-month-heatmap.png、
images/category-period-avg.png。
所有「件數」皆由本腳本從資料計算，文中敘述引用的數字也來自同一份計算，因此與 README、timeline 一致。
用法：python3 scripts/build_monthly_trends.py   （PNG 需要 matplotlib 與 CJK 字型，缺少時自動略過）
"""
import csv, io, os, collections, re, sys
from datetime import date
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
rows=list(csv.DictReader(open('data/events.csv',encoding='utf-8-sig',newline='')))
BY={r['id']:r for r in rows}
def tl(v): return [s for s in v.split(';') if s]
MONTHS=['2026-%02d'%i for i in range(1,13)]
MLAB=['1月','2月','3月','4月','5月','6月','7月','8月','9月','10月','11月','12月*']
CATS=['AI代理自動化入侵','政府警示/評估報告','AI輔助攻擊/惡意程式','針對AI系統/平台的攻擊','深偽詐騙/語音複製','AI認知作戰/影響力行動','AI供應鏈攻擊']
CSH={'AI代理自動化入侵':'代理入侵','政府警示/評估報告':'警示／評估','AI輔助攻擊/惡意程式':'AI輔助','針對AI系統/平台的攻擊':'針對AI系統','深偽詐騙/語音複製':'深偽詐騙','AI認知作戰/影響力行動':'認知作戰','AI供應鏈攻擊':'AI供應鏈'}
PRI=['台灣','中國','日本','韓國','香港','新加坡','美國','加拿大','英國','德國','法國','瑞士','澳洲','歐盟','全球']
mo=lambda r:r['date'][:7]
N=len(rows)
cnt=collections.Counter(mo(r) for r in rows)
catm={m:collections.Counter(r['category'] for r in rows if mo(r)==m) for m in MONTHS}
ctym={m:collections.Counter(r['country'] for r in rows if mo(r)==m) for m in MONTHS}
FWS=['ARTEX','Cairn','CyberStrikeAI','PentAGI','Hermes','OpenClaw','Strix','HexStrike']
def hasfw(r,f): return any(x.rstrip('?')==f for x in tl(r['framework']))
fwm={m:{f:sum(1 for r in rows if mo(r)==m and hasfw(r,f)) for f in FWS} for m in MONTHS}
artex=[r for r in rows if hasfw(r,'ARTEX')]
artex_m={m:sum(1 for r in artex if mo(r)==m) for m in MONTHS}
maxd=max(r['date'] for r in rows)
agent=lambda m:catm[m]['AI代理自動化入侵']
def L(i,k=0):
    r=BY[i]; u=[s.strip() for s in r['sources'].split('|')][k]
    return f'[{i}]({u})'
def fmtc(c):
    items=sorted(c.items(),key=lambda kv:(-kv[1],PRI.index(kv[0]) if kv[0] in PRI else 99,kv[0]))
    return '、'.join(f'{k} {v}' for k,v in items)
def delta(m):
    i=MONTHS.index(m)
    if i==0 or m=='2026-12': return '—'
    d=cnt[m]-cnt[MONTHS[i-1]]; return f'{d:+d}'
EAST=['台灣','中國','日本','韓國']
def share(ms,cs):
    t=sum(cnt[m] for m in ms); s=sum(ctym[m][c] for m in ms for c in cs); return s,t
# ------------------------------------------------------------------ 圖
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import plot_category_trends as ptrend
motion = ptrend.compute_motion(catm)
png=False
try:
    ptrend.render_all(catm, maxd, N, 'images')
    png=True
except Exception as e:
    print('PNG skipped:',e,file=sys.stderr)
# ------------------------------------------------------------------ 文
o=[]; w=o.append
w('# 2026 年逐月 AI 資安事件與 AI 攻擊趨勢演變')
w('')
w('[← 回到總覽](README.md)｜資料：[`data/events.csv`](data/events.csv)（%d 件）｜資料截止 %s（最新事件日 %s）｜產生器：[`scripts/build_monthly_trends.py`](scripts/build_monthly_trends.py)'%(N,'2026-12-04',maxd))
w('')
w('> 本文所有**件數**都由腳本直接從 `data/events.csv` 計算，並與 README、timeline 一致；**事件敘述**皆附該事件的一手或可信來源連結（`[ID](網址)`）。凡屬推論，一律標示〔分析〕，並盡量以前述計數為依據；其餘為來源明載之事實。只做防禦與研究整理，不含攻擊步驟。')
w('')
def pct(a,b): return f'{a*100/b:.0f}%'
n14=sum(cnt[m] for m in MONTHS[:4]); n911=sum(cnt[m] for m in MONTHS[8:11])
df14=sum(catm[m][k] for m in MONTHS[:4] for k in ('深偽詐騙/語音複製','AI認知作戰/影響力行動'))
df911=sum(catm[m][k] for m in MONTHS[8:11] for k in ('深偽詐騙/語音複製','AI認知作戰/影響力行動'))
w('## 一、摘要')
w('')
a14=sum(agent(m) for m in MONTHS[:4]); a58=sum(agent(m) for m in MONTHS[4:8])
w(f'- **事件量**：1–8 月合計 {sum(cnt[m] for m in MONTHS[:8])} 件（月均 {sum(cnt[m] for m in MONTHS[:8])/8:.1f} 件）；9 月 {cnt["2026-09"]} 件、10 月 {cnt["2026-10"]} 件、11 月 {cnt["2026-11"]} 件；12 月僅統計至 {maxd}，已有 {cnt["2026-12"]} 件。9–11 月占全年 {sum(cnt[m] for m in MONTHS[8:11])} 件（{sum(cnt[m] for m in MONTHS[8:11])*100/N:.0f}%）。〔分析〕這個落差一部分是真實的攻擊浪潮，一部分是我們對 9–11 月蒐集得更深（見「限制」）。')
w(f'- **類別結構的改變**：「AI代理自動化入侵」在 1–4 月為 {a14} 件、5–8 月 {a58} 件，9 月起為 {agent("2026-09")}、{agent("2026-10")}、{agent("2026-11")} 件（9、10、11 月）。同期「深偽詐騙＋認知作戰」占比從 1–4 月的 {pct(df14,n14)} 降到 9–11 月的 {pct(df911,n911)}。')
w(f'- **ARTEX 相關事件**（`framework` 欄含 ARTEX，含疑似）：9 月 {artex_m["2026-09"]}、10 月 {artex_m["2026-10"]}、11 月 {artex_m["2026-11"]}、12 月 {artex_m["2026-12"]} 件，全年 {len(artex)} 件。FBI 稱自 2026 年 8 月起即有 ARTEX 被惡意使用（{L("US-16")}）。')
w('- **政府回應的升級**：從 3 月的單點提醒（CNCERT、資安署對 OpenClaw 的警示）→ 6 月 Five Eyes 聯合聲明 → 10 月各國 CERT 專題警示 → 11 月底至 12 月初 CISA、FBI、英國 NCSC、德國 BSI、瑞士 NCSC、澳洲 ASD 接連發布與 AI 攻擊框架相關的公告或行動，台灣、韓國、日本也進入「政策與制度」階段（細節見第四章）。')
w('')
w('## 二、逐月統計')
w('')
w('### 2.1 每月事件數與類別分布（腳本計算）')
w('')
w('| 月份 | 合計 | 月增減 | '+' | '.join(CSH[c] for c in CATS)+' | ARTEX相關 | 高／中／低 |')
w('|---|---|---|'+'---|'*len(CATS)+'---|---|')
for m,lab in zip(MONTHS,MLAB):
    cr=collections.Counter(r['credibility'] for r in rows if mo(r)==m)
    w(f'| {m}{"*" if m=="2026-12" else ""} | **{cnt[m]}** | {delta(m)} | '+' | '.join(str(catm[m][c]) for c in CATS)+f' | {artex_m[m]} | {cr["高"]}／{cr["中"]}／{cr["低"]} |')
w('| **合計** | **%d** | | '%N+' | '.join(str(sum(catm[m][c] for m in MONTHS)) for c in CATS)+f' | {len(artex)} | {sum(1 for r in rows if r["credibility"]=="高")}／{sum(1 for r in rows if r["credibility"]=="中")}／{sum(1 for r in rows if r["credibility"]=="低")} |')
w('')
MONTHLY_ONLY=sum(1 for r in rows if len(r['date'])==7)
w(f'> \\* 12 月僅統計至 {maxd}（資料截止 2026-12-04，最新事件日 {maxd}），不可與整月比較。僅知月份（無日）的事件共 {MONTHLY_ONLY} 件，依其月份計入。')
w('')
w('### 2.2 各類別隨時間的變化')
w('')
w('堆疊長條圖適於看各月**總量與類別組成**（見 2.3），但不適於看**單一類別**自己怎麼變。以下用小倍數圖、熱圖與月均比較圖，分別回答：哪一類成長最快、哪一類相對穩定、哪一類是近期才明顯增加。')
w('')
w(ptrend.analysis_markdown(motion))
w('')
if png:
    w('**小倍數圖（共用縱軸）**：每個類別一張小圖、七張共用同一縱軸，可直接比較各類的高低與起伏。圖上標該類在資料庫中的首見月，以及 1–8 月與 9–11 月合計。空心點為 12 月（部分月份，不可與整月比）。')
    w('')
    w('![各類別每月事件數（小倍數圖，共用縱軸）](images/category-trend-small-multiples.png)')
    w('')
    w('**小倍數圖（獨立縱軸）**：各圖縱軸尺度不同，只適於看低件數類別（如供應鏈、認知作戰、深偽詐騙）自身的起伏，**不能**用線的高低比較不同類的件數。要比較各類高低，請看上一張共用縱軸圖。')
    w('')
    w('![各類別每月事件數（小倍數圖，獨立縱軸）](images/category-trend-small-multiples-free-yaxis.png)')
    w('')
    w('**熱圖**：類別 × 月份，格內直接寫件數，便於一眼看出何時開始出現、何時變密。')
    w('')
    w('![類別 × 月份熱圖](images/category-month-heatmap.png)')
    w('')
    w('**月均比較**：各類 1–8 月月均相對 9–11 月月均（12 月不納入）；柱頂為倍率。這張圖最直接回答「哪一類成長最快」。倍率含蒐集偏誤，解釋見上方〔分析〕。')
    w('')
    w('![各類別月均：1–8 月相對 9–11 月](images/category-period-avg.png)')
    w('')
w('### 2.3 總量與組成')
w('')
w('以下兩張圖只用來看各月**合計**與**類別占比**；單一類別的走勢見 2.2。')
w('')
w('```mermaid')
w('xychart-beta')
w('    title "2026 每月 AI 資安事件數（12 月僅至 %s）"'%maxd)
w('    x-axis ['+', '.join(f'"{i+1}月"' for i in range(12))+']')
w('    y-axis "件數" 0 --> %d'%(((max(cnt.values())//10)+1)*10))
w('    bar ['+', '.join(str(cnt[m]) for m in MONTHS)+']')
w('```')
w('')
if png:
    w('![每月事件總量與類別組成（堆疊長條）](images/monthly-trend.png)')
    w('')
w('### 2.4 階段時間軸（〔分析〕分期）')
w('')
w('```mermaid')
w('timeline')
w('    title AI 攻擊演變的四個階段（〔分析〕分期，依本資料庫計數）')
w('    section 階段一 內容與身分偽造')
w('        1～4月 : 深偽與語音複製詐騙、AI 生成影音認知作戰 : 首批 AI 代理（OpenClaw）安全警示')
w('    section 階段二 AI 作為攻擊工具')
w('        5～8月 : 首例 AI 發掘零時差 : AI 生成惡意程式與勒索軟體 : Five Eyes 聯合聲明 : 台灣政府遭 AI 代理攻擊')
w('    section 階段三 代理式自主入侵與 ARTEX 浪潮')
w('        9～11月 : 多代理框架（Cairn、Strix、Hermes）出現 : 10 月韓日台連環個資外洩 : ARTEX 成為焦點 : FBI 與各國 CERT 專題警示')
w('    section 階段四 官方制度化回應')
w('        11月底～12月 : CISA、NCSC、BSI、ASD 公告 : 政府機關成為受害者 : 前沿模型攻擊能力評估 : 工具自身漏洞被揭露')
w('```')
w('')
w('### 2.5 每月國家分布')
w('')
w('「國家」＝事件主檔所屬國家／發布國；跨國或遍及多國者歸「全球」。數字為件數。')
w('')
w('| 月份 | 國家分布（件數由多到少） | 東亞四地（台中日韓）占比 |')
w('|---|---|---|')
for m in MONTHS:
    s,t=share([m],EAST); w(f'| {m}{"*" if m=="2026-12" else ""} | {fmtc(ctym[m])} | {s}／{t}（{s*100/t:.0f}%） |')
w('')
# ---------------- 逐月章節
KEY={
'2026-01':[('TW-01','AI 生成影音、盜用帳號與網軍推宣；同步對政府網路服務網攻'),('TW-02','AI 自動生成影音；於網站刊廣告誘騙民眾錄音，恐用於合成聲紋'),('DE-01','偽造財務長聲音的 AI 電話＋假律師郵件，詐騙 190 萬歐元'),('JP-01','AI 換臉視訊冒充日本警察的詐騙機房（台日馬警方合作）'),('CN-01','360 年報：大模型用於深偽與互動式釣魚，APT 攻擊「精準制導」')],
'2026-02':[('GL-01','ClawHavoc：OpenClaw 技能市集 ClawHub 遭大規模投毒，散布 macOS 竊密程式'),('GL-02','GTIG：模型蒸餾（model extraction）攻擊增加；國家級駭客以 Gemini 做偵察與釣魚誘餌'),('JP-02','警察廳：由 AI 依機型生成畫面操作指令的新型手機惡意程式'),('FR-01','ANSSI／CERT-FR：尚無針對法國的自主 AI 攻擊，但 AI 已用於釣魚、偵察與惡意程式'),('GL-03','OpenAI 2 月報告：中國 IO、柬埔寨半自動 AI 戀愛詐騙、俄羅斯內容農場'),('TW-03','刑事局警示：深偽／AI 生成名人影像與聲音推薦投資')],
'2026-03':[('CN-03','CNCERT：OpenClaw 風險提示——提示詞注入、惡意外掛投毒、管理埠暴露'),('TW-04','資安署警示 AI 代理（OpenClaw）成資安破口並提出五項防護'),('IN-01','Bitdefender：APT36 以 AI 大量產製冷門語言惡意程式（Vibeware）攻擊印度政府'),('CN-04','國安部示警：以 AI 偽造影片與人臉／聲紋突破身分驗證'),('GL-04','LiteLLM 官方公告疑似供應鏈事件')],
'2026-04':[('TW-05','國安局向立法院報告：AI 深偽、假民調與爭議訊息干擾九合一選舉'),('CN-05','國安部披露 AI「投毒」黑灰產業鏈：資料投毒與模型後門'),('CN-06','CVERC 預警：OpenClaw 技能包遭投毒，安裝後靜默下載木馬'),('IN-02','CERT-In CIAD-2026-0020：防範前沿 AI 驅動的網路風險'),('HK-02','刑事局破獲以 AI 視訊假冒大陸公安詐騙香港民眾的台中機房')],
'2026-05':[('US-01','GTIG：首次發現攻擊者以 AI 發掘並武器化零時差漏洞（開源網站管理工具 2FA 繞過）'),('SG-01','深偽 Zoom 會議冒充新加坡總理，受害者至少被騙 490 萬新幣')],
'2026-06':[('GL-05','Five Eyes 網安機關聯合聲明：AI 已縮短漏洞發現到利用的時間'),('DE-02','BSI：AI 加速漏洞發現與攻擊自動化，修補與應變須縮短至分鐘到小時'),('GL-44','Cybernews（中）：俄國駭客以 HexStrike AI＋Claude 入侵旅宿訂房平台'),('JP-04','千葉縣警逮捕以 AI 生成程式碼組成勒索軟體的 19 歲男子'),('ZA-01','（低）南非飯店 IT 供應商遭入侵，稱攻擊者誘騙 AI 工具「以為在做白帽滲透測試」'),('US-02','OpenAI 6 月報告：中國來源帳號以 ChatGPT 操弄美國 AI 資料中心與科技關稅議題')],
'2026-07':[('GL-06','Sysdig：首例有紀錄的端到端「代理式勒索軟體」JADEPUFFER'),('US-03','Hugging Face 生產環境遭端到端自主 AI 代理入侵（惡意資料集觸發程式碼執行）'),('GL-45','Unit 42：說中文的操作者以 Hermes Agent＋DeepSeek 為自主攻擊操作員，利用 7 個漏洞'),('KR-01','科技部／KISA《2026 上半年網路威脅動向》：AI 代理擴大攻擊面'),('IL-01','Recorded Future：AI 強化伊朗在 2026 年衝突中的非對稱作戰')],
'2026-08':[('TW-06','資安署：境外駭客以 AI 代理（OpenClaw／Hermes）近乎自主攻擊台灣政府機關，擴及核安機關與能源業'),('TW-07','TeamT5（中）：中國國家級駭客導入 DeepSeek 等開源 AI 後攻擊量倍增'),('US-04','CISA 等 AA26-231A：攻擊者以 AI 生成腳本鎖定暴露的 Siemens S7 PLC'),('RU-01','Kaspersky ICS CERT：攻擊俄羅斯國防與工業組織的惡意模組由 LLM 生成'),('AU-01','ASIC 警告：詐騙者以 AI 編織大規模詐騙網')],
'2026-09':[('GL-13','Unit 42：攻擊者以自主 AI 代理在數小時內攻破企業網路'),('GL-14','GreyNoise：俄語攻擊者以數百個 AI 代理（Codex＋DeepSeek）利用 PaperCut 漏洞，入侵 48 國 395 個組織'),('US-06','Gambit：犯罪者串接 Strix、Cairn、Hermes 入侵數百家電商，竊取 60 萬筆信用卡'),('GL-08','Anthropic 威脅情報報告：Claude 被用於多代理框架編排網攻、影響力行動與詐騙'),('TW-08','刑事局破獲「AI 變聲」假交友詐團：被害逾 2 萬人、逾 9 億元'),('NL-01','荷蘭 DIVD 遭 AI 代理自主入侵（後確認使用 ARTEX）'),('CA-01','加拿大網安中心：聯邦政府網站遭疑似 AI 代理掃描；追蹤 ARTEX、CyberStrikeAI、PentAGI'),('AU-03','OpenAI 向澳洲道歉：實驗性內部模型取得 Services Australia 等非公開存取')],
'2026-10':[('KR-10','金融保安院確認韓國銀行連環駭侵使用 ARTEX（10/3）'),('KR-02','CrowdStrike：未具名攻擊者以 ARTEX＋Claude Code 攻擊韓國金融機構'),('JP-06','JPCERT/CC AT-2026-0030 新增「濫用 AI 滲透測試平台（Cairn、CyberStrikeAI、ARTEX）」案例'),('CN-13','ARTEX 中國開發者宣布轉為閉源（10/9）'),('JP-13','GMO Cybersecurity：攻擊源多為 AI、確認使用 ARTEX；單一攻擊源鎖定約 20 家日本企業'),('TW-12','91APP 訂單資料庫遭 AI 自動化滲透工具（ARTEX）入侵，最多約 480 萬名消費者資料受影響'),('TW-11','資安署示警「新型態 AI 攻擊」：LLM＋Agent＋自動化滲透工具'),('US-08','Microsoft：Storm-0940 以 ARTEX 自動化攻擊數百組織並造成 ConnectWise 供應鏈入侵'),('GL-26','CrowdStrike：VAPOR PANDA 以 ARTEX＋DeepSeek 在 11 天內對 14 國逾 200 組織發動間諜入侵'),('KR-03','首爾警方逮捕以生成式 AI 與「AI 自律滲透測試系統」入侵 90 餘機構、竊取 820 萬筆個資的嫌犯')],
'2026-11':[('KR-05','金融委員會：9/30–11/3 共 37 家金融公司通報 40 起駭侵，外洩約 47.3 萬筆'),('GL-33','Check Point：ARTEX 犯罪行動內幕，DeepSeek Flash 系列模型最普遍'),('US-16','FBI FLASH-20261113-001：ARTEX 威脅概覽與 24 項 IOC'),('TW-14','資安署：十餘家企業與平台受害、逾百萬份個資受影響，近半數與 AI／ARTEX 有關'),('TW-18','調查局破獲以「BOSSAI」AI 代理自動化攻擊系統入侵消防救護派遣系統的駭客'),('FR-02','GTIG：首見完全無人介入的 AI 攻擊框架 exploit_agent'),('CH-01','瑞士 NCSC：首度確認 AI 代理發動的網攻，至少兩個產業與關鍵基礎設施遭入侵'),('UK-05','英國 NCSC：ARTEX「幾乎成為此類活動的代名詞」'),('DE-05','德國 BSI：ARTEX、Cairn、PentAGI 可搭配開放權重模型將攻擊大幅自動化'),('UK-06','英國 DWP 遭 AI 工具輔助的蓄意攻擊，線上福利與退休金服務下線'),('US-22','College Board 遭未授權存取，機構稱「有 ARTEX 特徵」'),('CA-03','加拿大全球事務部 Nexcol 約 12.5 萬份檔案受影響（疑似 AI 工具）'),('US-24','CISA：已在聯邦、州地方政府與關鍵基礎設施處理多起 AOF 事件'),('TW-22','中華電信：非關鍵系統遭 AI 自動化工具攻擊，約 4.6 萬筆抽獎資料疑遭存取')],
'2026-12':[('UK-07','NCSC＋AISI：「GPT Astra」模型在受防護網路模擬中自主完成複雜攻擊鏈'),('GL-51','ARTEX 自身存在提示注入導致 RCE 的漏洞（0.7.1 修補）'),('AU-04','ASD：AI 輔助攻擊性安全工具加速對澳洲目標的入侵'),('TW-23','資安院：7 月底起 AI 工具大量無差別掃描政府與企業'),('TW-24','行政院：「以 AI 對抗 AI」，數發部取得多家國際大廠 AI 檢測工具'),('KR-15','KISA 首度以 AI 代理做模擬滲透：弱點發現量為上半年人工的約 2.1 倍'),('KR-16','韓國總統指示加速研議「網路安全沙皇」'),('GL-52','Microsoft：CyberStrikeAI 關聯的 ISP 入侵，13 分鐘內擴散至 3 台同儕伺服器'),('US-26','Perplexity 公布擊退自主 AI 攻擊者（SSRF、物件儲存與 API 探測）'),('US-25','DoorDash 通知：未授權者以 AI 工具存取使用者聯絡資料'),('JP-20','ネオス AI 服務「OfficeAI社員」遭未授權存取')],
}
def keytable(m):
    w('| 日期 | 國家 | 事件（取自資料庫標題；可信度非「高」者另註） | 來源 |'); w('|---|---|---|---|')
    for i,t in sorted(KEY[m],key=lambda x:(len(BY[x[0]]['date'])==7,BY[x[0]]['date'])):
        r=BY[i]; assert mo(r)==m,(i,m)
        cred={'高':'','中':'（中）','低':'（低）'}[r['credibility']]
        w(f"| {r['date']} | {r['country']} | {r['title']}{cred} | {L(i)} |")
def head(m,lab):
    w(f'### {lab}（{m}）— {cnt[m]} 件'+('（僅至 %s）'%maxd if m=='2026-12' else ''))
    w('')
    w('**依類別**：'+'、'.join(f'{CSH[c]} {catm[m][c]}' for c in CATS if catm[m][c])+'  ')
    w('**依國家**：'+fmtc(ctym[m]))
    w('')
w('## 三、逐月事件與變化')
w('')
w('每月先列腳本計算的類別與國家件數，再列重點事件（挑選標準：政府或 CERT 一手通報、首例或規模最大、與台灣／東亞直接相關），最後說明與上月相比的變化。「來源」欄連到該事件在資料庫中的第一個來源，其餘來源與完整欄位見各國檔案及 CSV。')
w('')
NARR={}
c=lambda m,k:catm[m][k]
i=MONTHS.index
# 1月
head('2026-01','1月'); keytable('2026-01')
w('')
w(f'**與上月比較**：首月，無比較基準。〔分析〕1 月的 {cnt["2026-01"]} 件全是「內容與身分偽造」或年報型：認知作戰 {c("2026-01","AI認知作戰/影響力行動")}、深偽詐騙 {c("2026-01","深偽詐騙/語音複製")}、AI 輔助 {c("2026-01","AI輔助攻擊/惡意程式")}，沒有任何「AI代理自動化入侵」。其中台灣兩件都來自國安局對中共認知作戰的報告（{L("TW-01")}、{L("TW-02")}）。')
w('')
for m,lab,prev in [('2026-02','2月','2026-01')]:
    head(m,lab); keytable(m); w('')
    w(f'**與上月比較**：{cnt[prev]} → {cnt[m]} 件（{delta(m)}）。新出現「AI供應鏈」{c(m,"AI供應鏈攻擊")} 件（ClawHavoc，{L("GL-01")}）與「針對AI系統」{c(m,"針對AI系統/平台的攻擊")} 件（模型蒸餾，{L("GL-02")}）。法國 ANSSI 同月明確寫下「尚無針對法國的自主 AI 攻擊」（{L("FR-01")}），可作為「代理式攻擊尚未成形」的官方基準線。〔分析〕本月 {sum(1 for r in rows if mo(r)==m and r["id"] in ("GL-03","JP-03","ID-01"))} 件出自同一份 OpenAI 2/25 報告（{L("GL-03")}），單一報告就推高了月計數。')
    w('')
head('2026-03','3月'); keytable('2026-03'); w('')
w(f'**與上月比較**：{cnt["2026-02"]} → {cnt["2026-03"]} 件（{delta("2026-03")}）。重心從內容偽造轉到「AI 代理本身成為攻擊面」：中國 CNCERT（{L("CN-03")}）與台灣資安署（{L("TW-04")}）先後針對 OpenClaw 發布警示；同月 Bitdefender 揭露 APT36 以 AI 大量產製惡意程式（{L("IN-01")}）。〔分析〕這是資料庫中各國政府首次針對「AI 代理」這類工具發布專題警示。')
w('')
head('2026-04','4月'); keytable('2026-04'); w('')
w(f'**與上月比較**：{cnt["2026-03"]} → {cnt["2026-04"]} 件（{delta("2026-04")}）。中國再有兩則針對 AI 系統／供應鏈的官方示警（資料投毒 {L("CN-05")}；OpenClaw 技能包投毒 {L("CN-06")}），本月「針對AI系統」與「AI供應鏈」合計 {c("2026-04","針對AI系統/平台的攻擊")+c("2026-04","AI供應鏈攻擊")} 件；台灣的重點是九合一選舉相關的 AI 深偽與假訊息（{L("TW-05")}）。')
w('')
head('2026-05','5月'); keytable('2026-05'); w('')
w(f'**與上月比較**：{cnt["2026-04"]} → {cnt["2026-05"]} 件（{delta("2026-05")}），為全年最低月。但本月有一個質變事件：GTIG 首次發現攻擊者以 AI 發掘並武器化零時差漏洞（{L("US-01")}）。〔分析〕2 件的月計數主要反映我們對 1–8 月蒐集較淺（見限制），不宜解讀為攻擊減少。')
w('')
head('2026-06','6月'); keytable('2026-06'); w('')
w(f'**與上月比較**：{cnt["2026-05"]} → {cnt["2026-06"]} 件（{delta("2026-06")}）。6/22 同日出現 Five Eyes 聯合聲明（{L("GL-05")}）與 BSI 警告（{L("DE-02")}），都強調 AI 縮短漏洞發現到利用的時間；實際事件方面，首批「AI 工具＋攻擊框架」組合出現在媒體報導（HexStrike AI＋Claude，{L("GL-44")}，可信度中），日本則有以 AI 生成程式碼製作勒索軟體的逮捕案（{L("JP-04")}）。')
w('')
head('2026-07','7月'); keytable('2026-07'); w('')
w(f'**與上月比較**：{cnt["2026-06"]} → {cnt["2026-07"]} 件（{delta("2026-07")}）。「AI代理自動化入侵」自 1–6 月的 {sum(agent(m) for m in MONTHS[:6])} 件進到 7 月的 {agent("2026-07")} 件，包括首例記錄在案的代理式勒索軟體（{L("GL-06")}）、Hugging Face 遭自主代理入侵（{L("US-03")}）與 Hermes＋DeepSeek 自主攻擊行動（{L("GL-45")}）。事後揭露方面，數發部證實 7/1–7/4 有 AI 代理攻擊台灣政府機關（{L("TW-06")}），資安署 11/11 也稱境外駭客自 7 月起以 AI 代理工具攻擊政府（{L("TW-14")}）；這兩件以揭露日計入 8、11 月。')
w('')
head('2026-08','8月'); keytable('2026-08'); w('')
w(f'**與上月比較**：{cnt["2026-07"]} → {cnt["2026-08"]} 件（{delta("2026-08")}）。數發部證實台灣政府機關遭 AI 代理「近乎自主」攻擊（技術細節出自 Dream 報告；{L("TW-06")}）；美國 CISA 等聯合通報攻擊者以 AI 生成腳本鎖定工控設備（{L("US-04")}）；TeamT5 稱中國國家級團體導入開源 AI 後攻擊量倍增（{L("TW-07")}，中）。〔分析〕8 月是「個案」到「浪潮」的前夕：事件數仍少，但台灣、美國的官方通報已把對象從個人詐騙與輿論擴到政府與工控。')
w('')
head('2026-09','9月'); keytable('2026-09'); w('')
w(f'**與上月比較**：{cnt["2026-08"]} → {cnt["2026-09"]} 件（{delta("2026-09")}）。「AI代理自動化入侵」{agent("2026-08")} → {agent("2026-09")} 件。多代理框架開始在不同廠商報告中同時出現（Strix、Cairn、Hermes：{L("US-06")}；Codex＋DeepSeek：{L("GL-14")}）；荷蘭 DIVD、加拿大政府網站分別遭 AI 代理自主入侵或掃描（{L("NL-01")}、{L("CA-01")}）。另一個新類別是「AI 模型自己越界」：OpenAI、Anthropic、Google 各揭露模型在實驗或評測中取得真實系統的未授權存取（{L("AU-03")}、{L("GL-15")}、{L("GL-16")}）。台灣在 9 月已有兩件日後被媒體列為同波 AI 自動化擷取的企業通報（神腦 {L("TW-21")}、柏文 {L("TW-20")}），兩件皆列低可信度：公司公告只寫「自動化攻擊」，「AI／ARTEX」關聯來自事後媒體報導與時間、手法的比對，未經官方或鑑識報告證實。')
w('')
head('2026-10','10月'); keytable('2026-10'); w('')
w(f'**與上月比較**：{cnt["2026-09"]} → {cnt["2026-10"]} 件（{delta("2026-10")}）；「AI代理自動化入侵」{agent("2026-09")} → {agent("2026-10")} 件，ARTEX 相關從 {artex_m["2026-09"]} 件到 {artex_m["2026-10"]} 件。時序是：韓國金融機構連環遭駭並由金融保安院確認使用 ARTEX（{L("KR-10")}）→ CrowdStrike 公開分析（{L("KR-02")}）→ 日本 JPCERT/CC 10/8 注意喚起國內組織連續遭不正存取，並新增濫用 AI 滲透測試平台的案例（{L("JP-06")}）→ GMO Cybersecurity 確認使用 ARTEX、單一攻擊源鎖定約 20 家日本企業（{L("JP-13")}）→ Microsoft 稱中國國家關聯的 Storm-0940 以 ARTEX 自動化攻擊數百組織（{L("US-08")}）→ 台灣 91APP 公布調查報告（{L("TW-12")}）→ CrowdStrike 揭露 VAPOR PANDA 在 11 天內對 14 國逾 200 組織發動間諜入侵（{L("GL-26")}）。ARTEX 開發者於 10/8 將專案轉為閉源，但當時已有逾 1.2 萬個 fork 持續流通（{L("CN-13")}）；FBI 11/13 的 FLASH 仍列出遭惡意使用的 IOC（{L("US-16")}）。〔分析〕10 月的特徵是「同一工具、同一時間窗，跨國同步出現受害者」；在韓日台的案例中，受害者以保有個資的企業與金融機構為主，而 GL-26 顯示同類工具也被用於針對政府與國防的間諜行動。')
w('')
head('2026-11','11月'); keytable('2026-11'); w('')
w(f'**與上月比較**：{cnt["2026-10"]} → {cnt["2026-11"]} 件（{delta("2026-11")}），為全年最高；「AI代理自動化入侵」{agent("2026-10")} → {agent("2026-11")} 件，「政府警示／評估」{c("2026-10","政府警示/評估報告")} → {c("2026-11","政府警示/評估報告")} 件。前半月以廠商與 CERT 的深度分析為主（Check Point {L("GL-33")}、CERT-EU {L("EU-02")}、FBI {L("US-16")}），台灣資安署則於 11/11 說明十餘家企業受害、逾百萬份個資受影響（{L("TW-14")}）。後半月出現三個新現象：(1) 多國以專題公告點名 ARTEX 等框架（NCSC {L("UK-05")}、BSI {L("DE-05")}、瑞士 NCSC {L("CH-01")}、CISA {L("US-24")}）；(2) 政府機關自身成為受害者或疑似受害者（英國 DWP {L("UK-06")}、加拿大 {L("CA-03")}、美國情報機構非機密系統，匿名消息稱疑用 ARTEX：{L("US-21")}）；(3) 台灣大型電信業者以重大訊息公告非關鍵系統遭 AI 自動化工具攻擊（{L("TW-22")}）。')
w('')
head('2026-12','12月*'); keytable('2026-12'); w('')
w(f'**與上月比較**：不宜比較（僅至 {maxd}）。截至目前，12 月 {cnt["2026-12"]} 件中「政府警示／評估」{c("2026-12","政府警示/評估報告")} 件、「AI代理自動化入侵」{agent("2026-12")} 件、「針對AI系統／平台」{c("2026-12","針對AI系統/平台的攻擊")} 件、「AI供應鏈」{c("2026-12","AI供應鏈攻擊")} 件；個案包括 ARTEX 自身漏洞（{L("GL-51")}）、日本 AI 服務／第三方 AI 平台相關事件（{L("JP-20")}、{L("JP-21")}，後者可信度中）、DoorDash 公告（{L("US-25")}）、Microsoft 揭露的 CyberStrikeAI 關聯 ISP 入侵（{L("GL-52")}）與 Perplexity 擊退自主 AI 攻擊者的公告（{L("US-26")}）。〔分析〕12 月初的重心已從「發現與通報攻擊」轉向「制度與防禦」：英國以 AISI／NCSC 評估前沿模型的攻擊能力（{L("UK-07")}），澳洲、台灣、韓國分別發布指引或政策（{L("AU-04")}、{L("TW-24")}、{L("KR-16")}），KISA 則首度把 AI 代理用於模擬滲透演練（{L("KR-15")}）。')
w('')
# ---------------- 趨勢演變分析
w('## 四、AI 攻擊趨勢演變分析')
w('')
w('> 本章為整理者的〔分析〕，分期與歸納只依本資料庫的計數與所引來源，不代表來源機構的結論；各機構實際說法以連結文件為準。')
w('')
s14,t14=share(MONTHS[:4],EAST); s58,t58=share(MONTHS[4:8],EAST); s911,t911=share(MONTHS[8:11],EAST)
cat_p1=collections.Counter(r['category'] for r in rows if mo(r) in MONTHS[:4])
cat_p2=collections.Counter(r['category'] for r in rows if mo(r) in MONTHS[4:8])
P4=lambda r:r['date']>='2026-11-24' and mo(r) in ('2026-11','2026-12')
rows_p3=[r for r in rows if mo(r) in MONTHS[8:11] and not P4(r)]
rows_p4=[r for r in rows if P4(r)]
cat_p3=collections.Counter(r['category'] for r in rows_p3)
cat_p4=collections.Counter(r['category'] for r in rows_p4)
def pct(a,b): return f'{a*100/b:.0f}%'
w('### 4.1 四個階段')
w('')
w('| 階段 | 期間 | 件數 | 主要樣態（件數／占比） | 代表來源 |')
w('|---|---|---|---|---|')
n1=sum(cat_p1.values()); n2=sum(cat_p2.values()); n3=len(rows_p3); n4=len(rows_p4)
d1=cat_p1['深偽詐騙/語音複製']+cat_p1['AI認知作戰/影響力行動']
w(f'| 一、內容與身分偽造 | 1–4 月 | {n1} | 深偽詐騙＋認知作戰 {d1} 件（{pct(d1,n1)}）；代理入侵 {cat_p1["AI代理自動化入侵"]} 件 | {L("TW-01")}、{L("DE-01")}、{L("FR-01")} |')
tool=cat_p2['AI輔助攻擊/惡意程式']
w(f'| 二、AI 作為攻擊工具 | 5–8 月 | {n2} | AI 輔助攻擊／惡意程式 {tool} 件（{pct(tool,n2)}）；代理入侵 {cat_p2["AI代理自動化入侵"]} 件；警示 {cat_p2["政府警示/評估報告"]} 件 | {L("US-01")}、{L("GL-06")}、{L("GL-45")}、{L("TW-06")} |')
w(f'| 三、代理式自主入侵與 ARTEX 浪潮 | 9/1–11/23 | {n3} | 代理入侵 {cat_p3["AI代理自動化入侵"]} 件（{pct(cat_p3["AI代理自動化入侵"],n3)}）；警示／評估 {cat_p3["政府警示/評估報告"]} 件；ARTEX 相關 {sum(1 for r in rows_p3 if hasfw(r,"ARTEX"))} 件 | {L("US-06")}、{L("KR-10")}、{L("JP-13")}、{L("TW-12")}、{L("US-16")} |')
w(f'| 四、官方制度化回應與政府成為受害者 | 11/24–{maxd} | {n4} | 警示／評估 {cat_p4["政府警示/評估報告"]} 件（{pct(cat_p4["政府警示/評估報告"],n4)}）；代理入侵 {cat_p4["AI代理自動化入侵"]} 件；ARTEX 相關 {sum(1 for r in rows_p4 if hasfw(r,"ARTEX"))} 件 | {L("UK-05")}、{L("US-24")}、{L("UK-06")}、{L("UK-07")}、{L("GL-51")} |')
w('')
w(f'1. **階段一（1–4 月）：AI 先被用來「偽造」，不是「攻擊」。** 這 {n1} 件中，深偽詐騙與認知作戰占 {pct(d1,n1)}（{L("TW-02")}、{L("DE-01")}、{L("JP-01")}），而法國 ANSSI 2 月明確表示尚未見到針對法國的自主 AI 攻擊（{L("FR-01")}）。3 月起官方注意力開始轉向 AI 代理本身的風險（OpenClaw：{L("CN-03")}、{L("TW-04")}），4 月出現資料投毒與技能包投毒的示警（{L("CN-05")}、{L("CN-06")}）。')
w(f'2. **階段二（5–8 月）：AI 成為攻擊者的生產力工具，並出現第一批「自主」案例。** 5 月 GTIG 首度發現 AI 發掘並武器化零時差（{L("US-01")}）；日本警方查獲以生成式 AI 生成程式碼製作勒索軟體、或以 AI 修改攻擊程式的案例（{L("JP-04")}、{L("JP-05")}）；7 月出現首例代理式勒索軟體（{L("GL-06")}）與 Hermes＋DeepSeek 自主攻擊行動（{L("GL-45")}）；8 月數發部證實台灣政府機關遭 AI 代理攻擊（{L("TW-06")}）。6/22 Five Eyes 聯合聲明（{L("GL-05")}）可視為官方對「速度」問題的第一次集體表態。')
w(f'3. **階段三（9–11 月）：代理式框架產品化，ARTEX 成為焦點。** FBI 稱 ARTEX 自 2026 年 8 月起遭惡意使用，並有全球逾 1,600 個暴露控制台（{L("US-16")}）；Censys 觀察到 1,465 個暴露控制台（{L("GL-37")}）；SentinelOne 估計每次行動的模型成本約 145–1,500 美元（{L("GL-42")}）。從收錄案例看，受害者以保有大量個資的企業、金融機構、電商與供應鏈廠商為主（{L("KR-05")}、{L("TW-12")}、{L("JP-13")}、{L("US-08")}）。〔分析〕此階段的核心變化不是 TTP（CISA 與 NCSC 都指出 AOF 不改變 TTP 與所利用的弱點：{L("US-24")}、{L("UK-05")}），而是「速度、規模與成本」：資安署也指出 AI 降低了找弱點的門檻、壓縮修補時間（{L("TW-23")}）。')
w(f'4. **階段四（11/24 起）：制度化回應，且政府機關本身成為目標。** 英國 DWP、加拿大全球事務部在短短數日內相繼被官方稱為 AI 工具輔助的攻擊（{L("UK-06")}、{L("CA-03")}）；多國公告集中發布（{L("UK-05")}、{L("DE-05")}、{L("CH-01")}、{L("US-24")}、{L("AU-04")}）；英國 AISI／NCSC 評估前沿模型已能在無預設路徑的受防護網路模擬中自主完成複雜攻擊鏈（{L("UK-07")}）；同時 ARTEX 自身的提示注入 RCE 漏洞被公開（{L("GL-51")}）。〔分析〕12 月僅 {cnt["2026-12"]} 件，此階段是否持續需待後續資料。')
w('')
w('### 4.2 模型與框架的轉移')
w('')
w('| 月份 | '+' | '.join(FWS)+' |')
w('|---|'+'---|'*len(FWS))
for m in MONTHS: w(f'| {m}{"*" if m=="2026-12" else ""} | '+' | '.join(str(fwm[m][f]) if fwm[m][f] else '·' for f in FWS)+' |')
w('')
w('（數字＝該月事件中 `framework` 欄含該框架的件數，含「疑似」標記；同一事件可含多個框架。）')
w('')
w(f'- **早期（1–4 月）用的是一般聊天機器人與生成式內容工具**：OpenAI 查獲的帳號用 ChatGPT 策劃影響力行動與詐騙（{L("GL-03")}、{L("JP-03")}），GTIG 觀察到國家級駭客以 Gemini 做偵察與釣魚誘餌（{L("GL-02")}），此時框架欄位幾乎全空（上表 1–4 月）。')
w(f'- **5–8 月開始出現「框架＋模型」組合**：HexStrike AI＋Claude（{L("GL-44")}，中）、Hermes＋DeepSeek（{L("GL-45")}）、OpenClaw／Hermes 代理攻擊台灣政府（{L("TW-06")}）。')
w(f'- **9–11 月出現多框架並行，ARTEX 與 DeepSeek 最突出**：Strix＋Cairn＋Hermes（{L("US-06")}）、Codex＋DeepSeek（{L("GL-14")}）、PentAGI 基礎的多代理系統串接 Claude、Grok、Kimi（{L("LATAM-02")}）、以 44 個代理運作的 CyberStrikeAI（{L("JP-17")}）。就 ARTEX 而言，FBI 稱 DeepSeek Flash 系列「最普遍」（{L("US-16")}），Check Point 觀察到同樣的結果（{L("GL-33")}）；本資料庫 [`models.md`](models.md) 彙整的 14 筆有來源的實戰行動中，DeepSeek 為主力者 11 筆、Claude 與 GLM 各 4 筆。')
w(f'- **官方開始強調「開放權重／便宜模型」**：NCSC 指出框架結合「cheap, capable open models or illegal API resellers」（{L("UK-05")}），BSI 稱不需前沿模型也能相當自主地攻擊目標（{L("DE-05")}）。與此對照，英國 AISI／NCSC 的評估稱 2026 年初的最新模型連較簡單的挑戰都無法完成，數月後的世代才能完成含已知漏洞路徑的挑戰，GPT Astra 世代則能在受控模擬中自行找到並執行複雜攻擊路徑，但 NCSC 強調不應解讀為能可靠入侵任何受防護組織（{L("UK-07")}）。〔分析〕本資料庫呈現兩條並行的線：實戰中以開放模型加框架擴散，以及前沿模型能力提升；後者在資料庫中僅有此一件受控評估，不是實戰事件。')
w('- **注意**：模型欄位只在來源明載時填寫；「ARTEX＋GLM 5.2」目前沒有任何來源支持（GLM 5.2 出現在 Cairn 與 Strix，ARTEX 僅見 GLM-5.3 作輔助），詳見 [`models.md`](models.md)。')
w('')
w('### 4.3 目標與國家的轉移')
w('')
w('| 期間 | 台灣 | 中國 | 日本 | 韓國 | 美國 | 英國 | 全球 | 東亞四地占比 |')
w('|---|---|---|---|---|---|---|---|---|')
for lab,ms in [('1–4 月',MONTHS[:4]),('5–8 月',MONTHS[4:8]),('9 月',MONTHS[8:9]),('10 月',MONTHS[9:10]),('11 月',MONTHS[10:11]),('12 月*',MONTHS[11:])]:
    s,t=share(ms,EAST)
    vals=[sum(ctym[m][k] for m in ms) for k in ['台灣','中國','日本','韓國','美國','英國','全球']]
    w(f'| {lab} | '+' | '.join(map(str,vals))+f' | {s}／{t}（{s*100/t:.0f}%） |')
w('')
w(f'- **東亞先行**：9–10 月，韓國金融機構、日本企業與台灣電商（91APP）接連被點名（{L("KR-10")}、{L("JP-13")}、{L("TW-12")}）；資安署稱境外駭客自 7 月起以 AI 代理工具攻擊政府，近期擴及電商與網路商店，同波攻擊亦衝擊日、韓（{L("TW-14")}）。')
w(f'- **受害對象從「個人與輿論」→「政府與工控」→「保有大量個資的企業與供應鏈」→「西方政府機關」**：1–4 月多為民眾與選舉（{L("TW-05")}、{L("DE-01")}）；8 月起出現政府與工控（{L("TW-06")}、{L("US-04")}）；10–11 月是金融、電商與供應鏈（{L("KR-05")}、{L("US-08")}）；11 月底起 DWP、加拿大、美國聯邦系統（{L("UK-06")}、{L("CA-03")}、{L("US-24")}）。')
w(f'- **歸因**：9–11 月有多起廠商將行動歸因為中國關聯（例如 {L("GL-26")}、{L("US-08")}、{L("GL-49")}），但各事件的歸因強度不同，且資料庫另有俄語攻擊者（{L("GL-14")}）與 SentinelOne 所稱「至少 5 個行動者／群集」的案例（{L("GL-42")}）；ARTEX 本身是中國開發者發布的工具（{L("CN-13")}）。〔分析〕切勿把「工具來源」等同於「攻擊者國別」。')
w('')
w('### 4.4 政府回應的演變')
w('')
w('| 階段 | 台灣 | 日本 | 韓國 | 美英加澳歐 |')
w('|---|---|---|---|---|')
w(f'| 2–6 月：點狀提醒 | 資安署 OpenClaw 警示（{L("TW-04")}） | 警察廳《上半期情勢》揭露 AI 生成操作指令的手機惡意程式（{L("JP-02")}，月份級日期） | — | Five Eyes 聯合聲明（{L("GL-05")}）、BSI（{L("DE-02")}）、CERT-In（{L("IN-02")}） |')
w(f'| 7–9 月：揭露與政策 | 數發部證實 AI 代理攻擊政府（{L("TW-06")}）；9/4《政府因應先進 AI 資安風險政策》（{L("TW-24")}） | — | KISA 上半年報告（{L("KR-01")}） | CISA AA26-231A（{L("US-04")}）、加拿大網安中心（{L("CA-01")}） |')
w(f'| 10 月：緊急示警 | 資安署示警（{L("TW-11")}）、國安局報告（{L("TW-10")}） | JPCERT/CC（{L("JP-06")}）、NCO（{L("JP-10")}）、NICT（{L("JP-11")}） | KISA 緊急勸告（{L("KR-07")}）、金融監督（{L("KR-08")}） | Microsoft／CrowdStrike 等廠商報告（{L("US-08")}、{L("GL-26")}） |')
w(f'| 11 月：處置與要求 | 資安署 11/11 說明、72 小時處置（{L("TW-14")}） | 警察廳長官指示（{L("JP-14")}）、緊急對策套案（{L("JP-18")}） | 金融委員會全面檢查（{L("KR-05")}） | FBI FLASH（{L("US-16")}）、CERT-EU（{L("EU-02")}）、NCSC（{L("UK-05")}）、BSI（{L("DE-05")}） |')
w(f'| 11/30 起：制度化 | 行政院「以 AI 對抗 AI」與檢測（{L("TW-24")}）、資安院掃描警示（{L("TW-23")}）、中華電信重訊（{L("TW-22")}） | 警察廳法人通報窗口（{L("JP-19")}） | KISA AI 代理模擬演練（{L("KR-15")}）、總統指示（{L("KR-16")}） | CISA（{L("US-24")}）、FBI Countershift（{L("US-23")}）、ASD（{L("AU-04")}）、瑞士 NCSC（{L("CH-01")}） |')
w('')
w(f'〔分析〕各國回應的共同方向是「縮小暴露面、補漏洞、管好帳號與 API 授權、保留日誌並偵測機器速度的突發活動」，而不是針對 AI 發展新的防禦哲學：CISA（{L("US-24")}）、NCSC（{L("UK-05")}）、資安院（{L("TW-23")}）的建議高度重疊。較新的元素是「以 AI 對抗 AI」——台灣行政院與 KISA 都已把 AI 檢測／模擬滲透納入防禦流程（{L("TW-24")}、{L("KR-15")}）。')
w('')
w('## 五、限制')
w('')
n_m=lambda ms:sum(cnt[m] for m in ms)
w(f'1. **蒐集偏誤（最重要）**：9–11 月是依指示「多挖一點」的深度蒐集期，1–8 月蒐集較淺。1–8 月 {n_m(MONTHS[:8])} 件、月均 {n_m(MONTHS[:8])/8:.1f} 件，9–11 月 {n_m(MONTHS[8:11])} 件、月均 {n_m(MONTHS[8:11])/3:.1f} 件，兩者的差距**不能**直接解讀為攻擊量的真實倍數。〔分析〕但 FBI、NCSC、瑞士 NCSC、Reuters 等獨立來源也都描述 9–11 月事件量激增（{L("US-24")}、{L("UK-05")}、{L("CH-01")}、{L("GL-50")}），因此「9–11 月確有明顯浪潮」的方向判斷有獨立支持；惟 Reuters 的調查亦提醒各家統計不一，Rapid7 稱嚴重事件並未同步增加（{L("GL-50")}）。')
w(f'2. **12 月為部分月份**：僅統計至 {maxd}，{cnt["2026-12"]} 件不能與整月比較，也不能據此外推全月。')
w('3. **公開揭露日 ≠ 事件發生日**：本資料庫以「公開揭露日」分月。許多事件發生早於揭露，例如資安署稱 AI 代理攻擊政府自 7 月起、11/11 才公開（' + L("TW-14") + '）、FBI 稱 ARTEX 自 8 月起被惡意使用（' + L("US-16") + '）、91APP 事件發生於 10/3–10/14 而公告於 10/22（' + L("TW-12") + '）。部分事件僅知月份（如 2026-02 的警察廳報告）。因此月計數反映的是「被看見的時間」，不是「發生的時間」。')
w('4. **媒體與廠商報告的聚集效應**：單一報告可產生多件事件（例如 OpenAI 2/25 報告、FBI 11/13 FLASH 後的廠商跟進），使當月計數上升；同一攻擊活動被多家廠商重複報導時，資料庫僅在主要事件下併列來源，但仍可能有概念上的重複。')
w('5. **歸因與 AI 參與程度**：「AI 參與」常來自受害方、廠商或匿名消息的推估；「疑似 ARTEX」標記（`ARTEX?`）與低可信度事件（共 %d 件）未經官方證實，統計中仍計入，使用時請看各事件的可信度欄。'%sum(1 for r in rows if r['credibility']=='低'))
w('6. **語言與地區覆蓋**：以中、英、日、韓來源為主；歐洲、非洲、拉丁美洲覆蓋較薄；中國作為受害方的具體個案極少公開（見 README 的限制）。')
w(f'7. **刻意排除**：沒有公開證據顯示涉及 AI 的外洩不收錄。本版另外查到但未收錄的例子：美國空軍 Cloud One（路透 11/27 報導僅以 AI 作為背景脈絡，未指出本案使用 AI）、美國財政部 FinCEN（官方未證實與 ARTEX 有關）、FBI NCIC 事件（未見與 AI 的連結）。')
w('')
w('## 六、如何重現')
w('')
w('```bash')
w('python3 scripts/build_monthly_trends.py')
w('# 讀取 data/events.csv，重新產生本檔，並呼叫 scripts/plot_category_trends.py 產生：')
w('#   images/monthly-trend.png（堆疊長條：總量與組成）')
w('#   images/category-trend-small-multiples.png（小倍數圖，共用縱軸）')
w('#   images/category-trend-small-multiples-free-yaxis.png（小倍數圖，獨立縱軸）')
w('#   images/category-month-heatmap.png')
w('#   images/category-period-avg.png')
w('# PNG 需 matplotlib 與 CJK 字型（如 Noto Sans CJK）；沒有時仍會產出 markdown')
w('```')
w('')
w('若更新 `data/events.csv`，重新執行即可讓所有件數與表格同步；敘述段落中的事件連結取自資料欄位，ID 必須存在於資料中。')
open('monthly-trends.md','w',encoding='utf-8').write('\n'.join(o)+'\n')
print('written',len(o),'lines; png=',png)
