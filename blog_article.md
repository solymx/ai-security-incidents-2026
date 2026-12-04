# 2026 年逐月 AI 資安事件與 AI 攻擊趨勢演變

統整資料：207 件｜資料截止 2026-12-04（最新事件日 2026-12-03）

## 一、摘要

- **事件量**：
  - 1–8 月合計 44 件（月均 5.5 件）
  - 9–11 月占全年 150 件（72%）
    - 9 月 27 件
    - 10 月 52 件
    - 11 月 71 件
  - 12 月僅統計至 2026-12-03，已有 13 件
- **類別結構的改變**：
  - AI代理自動化入侵
    - 1–4 月為 0 件
    - 5–8 月 5 件
    - 9 月起為 8、21、36 件（9、10、11 月）
  - 「深偽詐騙＋認知作戰」占比從 1–4 月的 48% 降到 9–11 月的 11%。
- **ARTEX 相關事件**（`framework` 欄含 ARTEX，含疑似）
  - 全年 60 件
    - 9 月 4 件
    - 10 月 24 件
    - 11 月 30 件
    - 12 月 2 件
  - FBI 稱自 2026 年 8 月起即有 ARTEX 被惡意使用（[US-16](https://www.ic3.gov/CSA/2026/261113.pdf)）。
- **政府回應的升級**：3 月的單一單位提醒（CNCERT、資安署對 OpenClaw 的警示）→ 6 月 Five Eyes 聯合聲明 → 10 月各國 CERT 專題警示 → 11 月底至 12 月初 CISA、FBI、英國 NCSC、德國 BSI、瑞士 NCSC、澳洲 ASD 接連發布與 AI 攻擊框架相關的公告或行動，台灣、韓國、日本也進入「政策與制度」階段（細節見下文）。

## 二、逐月統計

### 2.1 每月事件數與類別分布

| 月份 | 合計 | 月增減 | 代理入侵 | 警示／評估 | AI輔助 | 針對AI系統 | 深偽詐騙 | 認知作戰 | AI供應鏈 | ARTEX相關 | 高／中／低 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01 | **5** | — | 0 | 0 | 1 | 0 | 2 | 2 | 0 | 0 | 1／4／0 |
| 2026-02 | **9** | +4 | 0 | 1 | 1 | 1 | 3 | 2 | 1 | 0 | 8／1／0 |
| 2026-03 | **6** | -3 | 0 | 3 | 1 | 0 | 0 | 1 | 1 | 0 | 3／3／0 |
| 2026-04 | **5** | -1 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 5／0／0 |
| 2026-05 | **2** | -3 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 2／0／0 |
| 2026-06 | **6** | +4 | 2 | 2 | 1 | 0 | 0 | 1 | 0 | 0 | 4／1／1 |
| 2026-07 | **6** | +0 | 2 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 6／0／0 |
| 2026-08 | **5** | -1 | 1 | 1 | 3 | 0 | 0 | 0 | 0 | 0 | 4／1／0 |
| 2026-09 | **27** | +22 | 8 | 4 | 3 | 7 | 2 | 1 | 2 | 4 | 18／6／3 |
| 2026-10 | **52** | +25 | 21 | 10 | 7 | 7 | 4 | 1 | 2 | 24 | 36／16／0 |
| 2026-11 | **71** | +19 | 36 | 17 | 5 | 4 | 5 | 4 | 0 | 30 | 49／22／0 |
| 2026-12* | **13** | — | 3 | 7 | 0 | 2 | 0 | 0 | 1 | 2 | 10／3／0 |
| **合計** | **207** | | 73 | 47 | 24 | 23 | 18 | 14 | 8 | 60 | 146／57／4 |

> \* 12 月僅統計至 2026-12-03（資料截止 2026-12-04，最新事件日 2026-12-03），不可與整月比較。僅知月份（無日）的事件共 12 件，依其月份計入。

### 2.2 各類別隨時間的變化


- **成長最快**：
  - (ai agent) AI 代理入侵（首見 6 月；1–8 月 5 件、月均 0.6；9–11 月 65 件、月均 21.7，約 35 倍）
  - 針對 AI 系統（首見 2 月；1–8 月 3 件、月均 0.4；9–11 月 18 件、月均 6.0，約 16 倍）
  - 警示／評估（首見 2 月；1–8 月 9 件、月均 1.1；9–11 月 31 件、月均 10.3，約 9.2 倍）。
- **相對穩定**（未隨 9–11 月總量同步膨脹）：
  - 認知作戰（首見 1 月；1–8 月 8 件、月均 1.0；9–11 月 6 件、月均 2.0，約 2.0 倍）
  - AI 供應鏈（首見 2 月；1–8 月 3 件、月均 0.4；9–11 月 4 件、月均 1.3，約 3.6 倍）
  - (DeepFake) 深偽詐騙（首見 1 月；1–8 月 7 件、月均 0.9；9–11 月 11 件、月均 3.7，約 4.2 倍）
- **近期才顯著增加**：AI 代理入侵在資料庫中 6 月才首見，其後在 9–11 月陡升（65 件，占該類全年 89%）；針對AI系統雖 2 月已有紀錄，但 1–8 月僅 3 件，9–11 月才增至 18 件。

方向判斷（AI Agent 入侵與針對 AI 系統在後期占比明顯上升）與各國官方對 9–11 月浪潮的描述相符

**小倍數圖（共用縱軸）**：每個類別一張小圖、七張共用同一縱軸，可直接比較各類的高低與起伏。圖上標該類在資料庫中的首見月，以及 1–8 月與 9–11 月合計。空心點為 12 月。

![各類別每月事件數（小倍數圖，共用縱軸）](images/category-trend-small-multiples.png)

**小倍數圖（獨立縱軸）**：各圖縱軸尺度不同，只適於看低件數類別（如供應鏈、認知作戰、深偽詐騙）自身的起伏，

**不能**用線的高低比較不同類的件數。

要比較各類高低，請看上一張共用縱軸圖。

![各類別每月事件數（小倍數圖，獨立縱軸）](images/category-trend-small-multiples-free-yaxis.png)

**熱圖**：類別 × 月份，格內直接寫件數，便於一眼看出何時開始出現、何時變密。

![類別 × 月份熱圖](images/category-month-heatmap.png)

**月均比較**：各類 1–8 月月均相對 9–11 月月均（12 月不納入）；柱頂為倍率。

底下這張圖目的是想知道「哪一類成長最快」。

![各類別月均：1–8 月相對 9–11 月](images/category-period-avg.png)

### 2.3 總量與組成

以下兩張圖只用來看各月**合計**與**類別占比**

```mermaid
xychart-beta
    title "2026 每月 AI 資安事件數（12 月僅至 2026-12-03）"
    x-axis ["1月", "2月", "3月", "4月", "5月", "6月", "7月", "8月", "9月", "10月", "11月", "12月"]
    y-axis "件數" 0 --> 80
    bar [5, 9, 6, 5, 2, 6, 6, 5, 27, 52, 71, 13]
```

![每月事件總量與類別組成（堆疊長條）](images/monthly-trend.png)

### 2.4 階段時間軸（〔分析〕分期）

```mermaid
flowchart LR
    subgraph P1["階段一　內容與身分偽造<br/>1～4 月"]
        direction TB
        A1["深偽與語音複製詐騙"] ~~~ A2["AI 生成影音認知作戰"] ~~~ A3["首批 AI 代理<br/>（OpenClaw）安全警示"]
    end
    subgraph P2["階段二　AI 作為攻擊工具<br/>5～8 月"]
        direction TB
        B1["首例 AI 發掘零時差"] ~~~ B2["AI 生成惡意程式與勒索軟體"] ~~~ B3["Five Eyes 聯合聲明"] ~~~ B4["台灣政府遭 AI 代理攻擊"]
    end
    subgraph P3["階段三　代理式自主入侵與 ARTEX 浪潮<br/>9～11 月"]
        direction TB
        C1["多代理框架出現<br/>Cairn、Strix、Hermes"] ~~~ C2["10 月韓日台連環個資外洩"] ~~~ C3["ARTEX 成為焦點"] ~~~ C4["FBI 與各國 CERT 專題警示"]
    end
    subgraph P4["階段四　官方制度化回應<br/>11 月底～12 月"]
        direction TB
        D1["CISA、NCSC、BSI、ASD 公告"] ~~~ D2["政府機關成為受害者"] ~~~ D3["前沿模型攻擊能力評估"] ~~~ D4["工具自身漏洞被揭露"]
    end

    P1 --> P2 --> P3 --> P4

    classDef ev fill:#F1EFE8,stroke:#D3D1C7,color:#2C2C2A
    class A1,A2,A3,B1,B2,B3,B4,C1,C2,C3,C4,D1,D2,D3,D4 ev

    style P1 fill:#FAECE7,stroke:#D85A30,color:#4A1B0C
    style P2 fill:#F5C4B3,stroke:#D85A30,color:#4A1B0C
    style P3 fill:#F0997B,stroke:#993C1D,color:#4A1B0C
    style P4 fill:#E1F5EE,stroke:#0F6E56,color:#04342C
```

### 2.5 每月國家分布

「國家」＝事件主檔所屬國家／發布國；跨國或遍及多國者歸「全球」。數字為件數。

| 月份 | 國家分布（件數由多到少） | 東亞四地（台中日韓）占比 |
|---|---|---|
| 2026-01 | 台灣 2、中國 1、日本 1、德國 1 | 4／5（80%） |
| 2026-02 | 全球 3、日本 2、台灣 1、香港 1、法國 1、印尼 1 | 3／9（33%） |
| 2026-03 | 中國 3、台灣 1、全球 1、印度 1 | 4／6（67%） |
| 2026-04 | 中國 2、台灣 1、香港 1、印度 1 | 3／5（60%） |
| 2026-05 | 新加坡 1、美國 1 | 0／2（0%） |
| 2026-06 | 全球 2、日本 1、美國 1、德國 1、南非 1 | 1／6（17%） |
| 2026-07 | 全球 2、日本 1、韓國 1、美國 1、以色列 1 | 2／6（33%） |
| 2026-08 | 台灣 2、美國 1、澳洲 1、俄羅斯 1 | 2／5（40%） |
| 2026-09 | 全球 11、台灣 5、中國 3、美國 2、加拿大 1、德國 1、澳洲 1、歐盟 1、義大利 1、荷蘭 1 | 8／27（30%） |
| 2026-10 | 全球 13、韓國 9、日本 8、美國 4、台灣 3、英國 2、印度 2、巴西 2、拉丁美洲 2、中國 1、加拿大 1、德國 1、澳洲 1、墨西哥 1、泰國 1、烏克蘭 1 | 21／52（40%） |
| 2026-11 | 全球 18、美國 14、台灣 7、中國 6、日本 5、韓國 4、英國 4、歐盟 2、新加坡 1、加拿大 1、德國 1、法國 1、瑞士 1、俄羅斯 1、南非 1、印度 1、歐洲（未具名國家） 1、波蘭 1、阿聯 1 | 22／71（31%） |
| 2026-12* | 日本 3、台灣 2、韓國 2、美國 2、全球 2、英國 1、澳洲 1 | 7／13（54%） |

## 三、逐月事件與變化

每月先列腳本計算的類別與國家件數，再列重點事件（挑選標準：政府或 CERT 一手通報、首例或規模最大、與台灣／東亞直接相關），最後說明與上月相比的變化。「來源」欄連到該事件在資料庫中的第一個來源，其餘來源與完整欄位見各國檔案及 CSV。

### 1月（2026-01）— 5 件

**依類別**：AI輔助 1、深偽詐騙 2、認知作戰 2  
**依國家**：台灣 2、中國 1、日本 1、德國 1

| 日期 | 國家 | 事件（取自資料庫標題；可信度非「高」者另註） | 來源 |
|---|---|---|---|
| 2026-01-06 | 台灣 | 國安局：中共對台軍演期間以「AI生成影音」擴大認知作戰並同步網攻政府機關 | [TW-01](https://www.cna.com.tw/news/aipl/202601060164.aspx) |
| 2026-01-11 | 台灣 | 國安局發布「2025年中共對台認知作戰操作手法分析」：AI生成擬真影音、誘騙台灣民眾錄音以合成聲紋（中） | [TW-02](https://www.cna.com.tw/news/aipl/202601110031.aspx) |
| 2026-01-20 | 德國 | 德國南部機械製造商員工遭偽造財務長聲音的AI電話與假律師郵件詐騙190萬歐元（中） | [DE-01](https://www.sueddeutsche.de/wirtschaft/unternehmen-betrug-ki-fake-president-allianz-li.3372290) |
| 2026-01-29 | 日本 | 台日馬警方合作破獲以「AI換臉」假冒日本警察的視訊詐騙機房（中） | [JP-01](https://www.ettoday.net/news/20260129/3109710.htm) |
| 2026-01-30 | 中國 | 360發布2025高級威脅年報：AI推動APT攻擊「精準制導」，大模型用於深偽與互動式釣魚（中） | [CN-01](https://news.qq.com/rain/a/20260130A06PZU00) |

**與上月比較**：首月，無比較基準。〔分析〕1 月的 5 件全是「內容與身分偽造」或年報型：認知作戰 2、深偽詐騙 2、AI 輔助 1，沒有任何「AI代理自動化入侵」。其中台灣兩件都來自國安局對中共認知作戰的報告（[TW-01](https://www.cna.com.tw/news/aipl/202601060164.aspx)、[TW-02](https://www.cna.com.tw/news/aipl/202601110031.aspx)）。

### 2月（2026-02）— 9 件

**依類別**：警示／評估 1、AI輔助 1、針對AI系統 1、深偽詐騙 3、認知作戰 2、AI供應鏈 1  
**依國家**：全球 3、日本 2、台灣 1、香港 1、法國 1、印尼 1

| 日期 | 國家 | 事件（取自資料庫標題；可信度非「高」者另註） | 來源 |
|---|---|---|---|
| 2026-02-01 | 全球 | ClawHavoc：OpenClaw技能市集ClawHub遭大規模投毒，數百個惡意技能散布Atomic macOS Stealer | [GL-01](https://www.paloaltonetworks.com/blog/security-operations/clawhavoc-ai-agent-skills-poisoning/) |
| 2026-02-12 | 全球 | Google GTIG AI威脅追蹤：模型蒸餾（model extraction）攻擊增加，國家級駭客以Gemini做偵察與釣魚誘餌 | [GL-02](https://cloud.google.com/blog/topics/threat-intelligence/distillation-experimentation-integration-ai-adversarial-use) |
| 2026-02-15 | 台灣 | 刑事局警示：詐團以深偽／AI生成名人影像與聲音推薦投資（AI偽冒名人報牌） | [TW-03](https://www.cib.npa.gov.tw/ch/app/news/view?id=1887&module=news&serno=2ada7b37-da8a-44cf-851e-f0e8efa8240e) |
| 2026-02-25 | 全球 | OpenAI 2月報告：中國「網路特戰」IO、柬埔寨半自動AI戀愛詐騙、俄羅斯Rybar內容農場 | [GL-03](https://openai.com/index/disrupting-malicious-ai-uses/) |
| 2026-02 | 日本 | 警察廳確認利用生成式AI的新型手機惡意程式：依機型由AI生成畫面操作指令 | [JP-02](https://www.npa.go.jp/publications/statistics/cybersecurity/data/R8kami/R08_kami_cyber_jousei.pdf) |
| 2026-02 | 法國 | ANSSI／CERT-FR發布《生成式AI與網路攻擊》威脅綜整：尚無針對法國之自主AI攻擊，但AI已用於釣魚、偵察與惡意程式 | [FR-01](https://www.cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-001.pdf) |

**與上月比較**：5 → 9 件（+4）。新出現「AI供應鏈」1 件（ClawHavoc，[GL-01](https://www.paloaltonetworks.com/blog/security-operations/clawhavoc-ai-agent-skills-poisoning/)）與「針對AI系統」1 件（模型蒸餾，[GL-02](https://cloud.google.com/blog/topics/threat-intelligence/distillation-experimentation-integration-ai-adversarial-use)）。法國 ANSSI 同月明確寫下「尚無針對法國的自主 AI 攻擊」（[FR-01](https://www.cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-001.pdf)），可作為「代理式攻擊尚未成形」的官方基準線。〔分析〕本月 3 件出自同一份 OpenAI 2/25 報告（[GL-03](https://openai.com/index/disrupting-malicious-ai-uses/)），單一報告就推高了月計數。

### 3月（2026-03）— 6 件

**依類別**：警示／評估 3、AI輔助 1、認知作戰 1、AI供應鏈 1  
**依國家**：中國 3、台灣 1、全球 1、印度 1

| 日期 | 國家 | 事件（取自資料庫標題；可信度非「高」者另註） | 來源 |
|---|---|---|---|
| 2026-03-05 | 印度 | Bitdefender：APT36以AI大量產製「Vibeware」，以Crystal、Zig、Nim等冷門語言惡意程式攻擊印度政府 | [IN-01](https://www.bitdefender.com/en-us/blog/businessinsights/apt36-nightmare-vibeware) |
| 2026-03-10 | 中國 | CNCERT發布OpenClaw安全應用風險提示：提示詞注入、惡意外掛投毒、管理埠暴露 | [CN-03](https://www.news.cn/tech/20260311/6bdfd2fffddf4a7397017d76c6d8306a/c.html) |
| 2026-03-25 | 台灣 | 資安署警示：AI代理（OpenClaw「龍蝦」）成資安破口，提出五項防護 | [TW-04](https://moda.gov.tw/ACS/press/news/press/19294) |
| 2026-03-26 | 中國 | 國家安全部示警：境外間諜可能以AI偽造公務人員不當影片、虛假政策畫面，並以偽造人臉／聲紋突破身分驗證（中） | [CN-04](https://finance.sina.com.cn/roll/2026-03-26/doc-inhshhra0411673.shtml) |
| 2026-03 | 全球 | LiteLLM官方公告疑似供應鏈事件（3月）（中） | [GL-04](https://docs.litellm.ai/blog/security-update-march-2026) |

**與上月比較**：9 → 6 件（-3）。重心從內容偽造轉到「AI 代理本身成為攻擊面」：中國 CNCERT（[CN-03](https://www.news.cn/tech/20260311/6bdfd2fffddf4a7397017d76c6d8306a/c.html)）與台灣資安署（[TW-04](https://moda.gov.tw/ACS/press/news/press/19294)）先後針對 OpenClaw 發布警示；同月 Bitdefender 揭露 APT36 以 AI 大量產製惡意程式（[IN-01](https://www.bitdefender.com/en-us/blog/businessinsights/apt36-nightmare-vibeware)）。〔分析〕這是資料庫中各國政府首次針對「AI 代理」這類工具發布專題警示。

### 4月（2026-04）— 5 件

**依類別**：警示／評估 1、針對AI系統 1、深偽詐騙 1、認知作戰 1、AI供應鏈 1  
**依國家**：中國 2、台灣 1、香港 1、印度 1

| 日期 | 國家 | 事件（取自資料庫標題；可信度非「高」者另註） | 來源 |
|---|---|---|---|
| 2026-04-06 | 台灣 | 國安局向立法院報告：中共結合AI深偽、假民調與爭議訊息干擾九合一選舉 | [TW-05](https://ppg.ly.gov.tw/ppg/SittingAttachment/download/2026033105/84201600173026605003.pdf) |
| 2026-04-21 | 中國 | 國家安全部披露AI「投毒」黑灰產業鏈：資料投毒、模型後門，易被境外勢力利用 | [CN-05](https://www.chinanews.com/fz/2026/04-21/10607464.shtml) |
| 2026-04-22 | 中國 | 國家計算機病毒應急處理中心（CVERC）預警：OpenClaw技能包遭投毒，安裝後靜默下載木馬 | [CN-06](https://www.cverc.org.cn/head/zhaiyao/news20260422-OpenClaw.htm) |
| 2026-04-22 | 香港 | 刑事局破獲台中詐欺機房以「AI視訊」假冒大陸公安與檢察官詐騙香港民眾 | [HK-02](https://www.cib.npa.gov.tw/ch/app/news/view?id=1885&module=news&serno=0563eee7-9f65-4950-9949-5a9440115564) |
| 2026-04-26 | 印度 | CERT-In發布CIAD-2026-0020：防範前沿AI驅動的網路風險（嚴重度：高） | [IN-02](https://www.cert-in.org.in/s2cMainServlet?VLCODE=CIAD-2026-0020&pageid=PUBVLNOTES02) |

**與上月比較**：6 → 5 件（-1）。中國再有兩則針對 AI 系統／供應鏈的官方示警（資料投毒 [CN-05](https://www.chinanews.com/fz/2026/04-21/10607464.shtml)；OpenClaw 技能包投毒 [CN-06](https://www.cverc.org.cn/head/zhaiyao/news20260422-OpenClaw.htm)），本月「針對AI系統」與「AI供應鏈」合計 2 件；台灣的重點是九合一選舉相關的 AI 深偽與假訊息（[TW-05](https://ppg.ly.gov.tw/ppg/SittingAttachment/download/2026033105/84201600173026605003.pdf)）。

### 5月（2026-05）— 2 件

**依類別**：AI輔助 1、深偽詐騙 1  
**依國家**：新加坡 1、美國 1

| 日期 | 國家 | 事件（取自資料庫標題；可信度非「高」者另註） | 來源 |
|---|---|---|---|
| 2026-05-11 | 美國 | Google GTIG：首次發現攻擊者以AI發掘並武器化零時差漏洞（開源網站管理工具2FA繞過） | [US-01](https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access/) |
| 2026-05-14 | 新加坡 | 新加坡警方警示：詐騙者以深偽Zoom會議冒充總理黃循財與內閣秘書，受害者被騙至少490萬新幣 | [SG-01](https://www.police.gov.sg/media-hub/news/2026/05/20260514_advisory_on_scams_involving_impersonation_of_snr_govt_officials_incl_secy_cabinet) |

**與上月比較**：5 → 2 件（-3），為全年最低月。但本月有一個質變事件：GTIG 首次發現攻擊者以 AI 發掘並武器化零時差漏洞（[US-01](https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access/)）。〔分析〕2 件的月計數主要反映我們對 1–8 月蒐集較淺（見限制），不宜解讀為攻擊減少。

### 6月（2026-06）— 6 件

**依類別**：代理入侵 2、警示／評估 2、AI輔助 1、認知作戰 1  
**依國家**：全球 2、日本 1、美國 1、德國 1、南非 1

| 日期 | 國家 | 事件（取自資料庫標題；可信度非「高」者另註） | 來源 |
|---|---|---|---|
| 2026-06-22 | 全球 | Five Eyes網安機關聯合聲明：AI已加速攻擊、縮短漏洞發現到利用時間，領導層須立即行動 | [GL-05](https://www.cisa.gov/news-events/news/five-eyes-cyber-security-agencies-statement) |
| 2026-06-22 | 德國 | BSI網安警告：AI加速漏洞發現與攻擊自動化，修補與應變須縮短至數分鐘至數小時 | [DE-02](https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/DE/2026/2026-262788-1032_bits.html) |
| 2026-06-23 | 全球 | Cybernews：俄國駭客以HexStrike AI＋Claude入侵旅宿訂房平台，暴露逾210萬筆Email（中） | [GL-44](https://cybernews.com/security/claude-ai-exploited-breach-hotel-booking-platforms/) |
| 2026-06 | 日本 | 千葉縣警逮捕以AI生成程式碼組成勒索軟體的19歲男子 | [JP-04](https://www.npa.go.jp/publications/statistics/cybersecurity/data/R8kami/R08_kami_cyber_jousei.pdf) |
| 2026-06 | 南非 | 南非飯店IT供應商HTI的NebulaPMS遭俄國攻擊者入侵：誘騙開源生成式AI資安工具「以為在做白帽滲透測試」執行入侵（低） | [ZA-01](https://mybroadband.co.za/news/security/676082-ai-agent-believed-to-have-breached-south-african-platform-that-handles-bookings-for-10000-hotels-guesthouses-lodges-and-bbs.html) |
| 2026-06 | 美國 | OpenAI 6月報告：中國來源帳號以ChatGPT生成內容，操弄美國AI資料中心與科技關稅議題（Data Center Bandwagon／Tech and Tariffs） | [US-02](https://cdn.openai.com/pdf/96b559fa-c165-4575-805d-e636909e2f78/June-2026-Threat-Report.pdf) |

**與上月比較**：2 → 6 件（+4）。6/22 同日出現 Five Eyes 聯合聲明（[GL-05](https://www.cisa.gov/news-events/news/five-eyes-cyber-security-agencies-statement)）與 BSI 警告（[DE-02](https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/DE/2026/2026-262788-1032_bits.html)），都強調 AI 縮短漏洞發現到利用的時間；實際事件方面，首批「AI 工具＋攻擊框架」組合出現在媒體報導（HexStrike AI＋Claude，[GL-44](https://cybernews.com/security/claude-ai-exploited-breach-hotel-booking-platforms/)，可信度中），日本則有以 AI 生成程式碼製作勒索軟體的逮捕案（[JP-04](https://www.npa.go.jp/publications/statistics/cybersecurity/data/R8kami/R08_kami_cyber_jousei.pdf)）。

### 7月（2026-07）— 6 件

**依類別**：代理入侵 2、警示／評估 1、AI輔助 1、針對AI系統 1、認知作戰 1  
**依國家**：全球 2、日本 1、韓國 1、美國 1、以色列 1

| 日期 | 國家 | 事件（取自資料庫標題；可信度非「高」者另註） | 來源 |
|---|---|---|---|
| 2026-07-02 | 全球 | Sysdig：首例有紀錄的端到端「代理式勒索軟體」JADEPUFFER | [GL-06](https://www.sysdig.com/blog/jadepuffer-agentic-ransomware-for-automated-database-extortion) |
| 2026-07-16 | 美國 | Hugging Face揭露生產環境遭「端到端自主AI代理」入侵（惡意資料集觸發程式碼執行） | [US-03](https://huggingface.co/blog/security-incident-july-2026) |
| 2026-07-16 | 以色列 | Recorded Future：AI強化伊朗在2026年衝突中的非對稱作戰（釣魚、假訊息、影響力行動） | [IL-01](https://assets.recordedfuture.com/insikt-report-pdfs/2026/ta-ir-2026-0716.pdf) |
| 2026-07-30 | 全球 | Unit 42：說中文的knaithe／KnYuan以Hermes Agent＋DeepSeek為自主攻擊操作員，利用7個漏洞並經Telegram指揮 | [GL-45](https://unit42.paloaltonetworks.com/autonomous-ai-cyber-attack-campaign/) |
| 2026-07-30 | 韓國 | 科技部／KISA《2026上半年網路威脅動向》：生成式AI與AI代理擴大攻擊面，提示注入、權限濫用成新威脅 | [KR-01](https://eiec.kdi.re.kr/policy/materialView.do?num=284894) |

**與上月比較**：6 → 6 件（+0）。「AI代理自動化入侵」自 1–6 月的 2 件進到 7 月的 2 件，包括首例記錄在案的代理式勒索軟體（[GL-06](https://www.sysdig.com/blog/jadepuffer-agentic-ransomware-for-automated-database-extortion)）、Hugging Face 遭自主代理入侵（[US-03](https://huggingface.co/blog/security-incident-july-2026)）與 Hermes＋DeepSeek 自主攻擊行動（[GL-45](https://unit42.paloaltonetworks.com/autonomous-ai-cyber-attack-campaign/)）。事後揭露方面，數發部證實 7/1–7/4 有 AI 代理攻擊台灣政府機關（[TW-06](https://moda.gov.tw/ACS/press/news/press/20394)），資安署 11/11 也稱境外駭客自 7 月起以 AI 代理工具攻擊政府（[TW-14](https://moda.gov.tw/ACS/press/news/press/21422)）；這兩件以揭露日計入 8、11 月。

### 8月（2026-08）— 5 件

**依類別**：代理入侵 1、警示／評估 1、AI輔助 3  
**依國家**：台灣 2、美國 1、澳洲 1、俄羅斯 1

| 日期 | 國家 | 事件（取自資料庫標題；可信度非「高」者另註） | 來源 |
|---|---|---|---|
| 2026-08-13 | 台灣 | 境外駭客以AI代理（OpenClaw／Hermes）「近乎自主」攻擊台灣政府機關，並擴及核安機關與能源業 | [TW-06](https://moda.gov.tw/ACS/press/news/press/20394) |
| 2026-08-17 | 澳洲 | 澳洲ASIC警告：詐騙者以AI編織大規模詐騙網（假投資、假網站） | [AU-01](https://www.asic.gov.au/about-asic/news-centre/find-a-media-release/2026-releases/26-195mr-asic-warns-scammers-are-using-ai-to-spin-vast-webs-of-deception) |
| 2026-08-19 | 美國 | CISA等聯合通報AA26-231A：攻擊者以AI生成腳本鎖定網際網路暴露的Siemens S7 PLC | [US-04](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-231a) |
| 2026-08-25 | 台灣 | TeamT5：中國國家級駭客導入DeepSeek等開源AI後攻擊量倍增，並用於攻擊台灣企業（中） | [TW-07](https://www.ctee.com.tw/news/20260825701003-430804) |
| 2026-08 | 俄羅斯 | Kaspersky ICS CERT：針對俄羅斯國防與工業組織的攻擊使用LLM生成之惡意模組與腳本 | [RU-01](https://ics-media.kasperskycontenthub.com/uploads/2026/08/1785756579-kaspersky-ics-cert-apt-and-financial-attacks-on-industrial-organizations-in-q2-2026-en.pdf) |

**與上月比較**：6 → 5 件（-1）。數發部證實台灣政府機關遭 AI 代理「近乎自主」攻擊（技術細節出自 Dream 報告；[TW-06](https://moda.gov.tw/ACS/press/news/press/20394)）；美國 CISA 等聯合通報攻擊者以 AI 生成腳本鎖定工控設備（[US-04](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-231a)）；TeamT5 稱中國國家級團體導入開源 AI 後攻擊量倍增（[TW-07](https://www.ctee.com.tw/news/20260825701003-430804)，中）。〔分析〕8 月是「個案」到「浪潮」的前夕：事件數仍少，但台灣、美國的官方通報已把對象從個人詐騙與輿論擴到政府與工控。

### 9月（2026-09）— 27 件

**依類別**：代理入侵 8、警示／評估 4、AI輔助 3、針對AI系統 7、深偽詐騙 2、認知作戰 1、AI供應鏈 2  
**依國家**：全球 11、台灣 5、中國 3、美國 2、加拿大 1、德國 1、澳洲 1、歐盟 1、義大利 1、荷蘭 1

| 日期 | 國家 | 事件（取自資料庫標題；可信度非「高」者另註） | 來源 |
|---|---|---|---|
| 2026-09-02 | 全球 | Unit 42：攻擊者以自主AI代理在數小時內攻破企業網路（事件應變實錄） | [GL-13](https://unit42.paloaltonetworks.com/ai-assisted-cyber-attack-inside-a-unit-42-investigation/) |
| 2026-09-02 | 台灣 | 刑事局破獲「AI變聲」假交友詐欺集團：被害逾2萬人、詐得逾9億元 | [TW-08](https://www.cib.npa.gov.tw/ch/app/news/view?id=1885&module=news&serno=2c6a4aa9-93d3-480b-a528-575268edbe28) |
| 2026-09-09 | 全球 | GreyNoise：俄語攻擊者以數百個AI代理（Codex＋DeepSeek）開發並利用PaperCut NG/MF漏洞，入侵48國395個組織 | [GL-14](https://www.greynoise.io/blog/ai-orchestrated-campaign-against-papercut-ng-mf) |
| 2026-09-10 | 全球 | Anthropic威脅情報報告：Claude被用於多代理框架編排網攻、影響力行動、監控、詐騙與蒸餾 | [GL-08](https://www.anthropic.com/threat-intelligence-report-september-2026) |
| 2026-09-25 | 美國 | Gambit Security：犯罪者串接Strix、Cairn、Hermes三個開源AI代理入侵數百家電商，竊取60萬筆信用卡 | [US-06](https://gambit.security/blog-posts/autonomous-ai-agents-online-retailers-25-a-company) |
| 2026-09-28 | 澳洲 | OpenAI向澳洲道歉：實驗性內部模型於6月取得Services Australia醫療統計系統等非公開存取，另波及NSW犯罪統計局與維州衛生部 | [AU-03](https://openai.com/index/how-we-will-do-better-for-australia/) |
| 2026-09-29 | 荷蘭 | 荷蘭弱點揭露研究所DIVD遭AI代理自主入侵，攻擊「吵雜且非常混亂」 | [NL-01](https://www.bleepingcomputer.com/news/security/automated-ai-agent-used-to-breach-cybersecurity-nonprofit-divd/) |
| 2026-09-29 | 加拿大 | 加拿大網安中心：聯邦政府網站遭可疑活動（含疑似AI代理）掃描；追蹤ARTEX、CyberStrikeAI、PentAGI等AI攻擊工具 | [CA-01](https://www.cyber.gc.ca/en/news-events/cyber-threat-actors-increasingly-use-automated-ai-enabled-tools-cyber-attacks) |

**與上月比較**：5 → 27 件（+22）。「AI代理自動化入侵」1 → 8 件。多代理框架開始在不同廠商報告中同時出現（Strix、Cairn、Hermes：[US-06](https://gambit.security/blog-posts/autonomous-ai-agents-online-retailers-25-a-company)；Codex＋DeepSeek：[GL-14](https://www.greynoise.io/blog/ai-orchestrated-campaign-against-papercut-ng-mf)）；荷蘭 DIVD、加拿大政府網站分別遭 AI 代理自主入侵或掃描（[NL-01](https://www.bleepingcomputer.com/news/security/automated-ai-agent-used-to-breach-cybersecurity-nonprofit-divd/)、[CA-01](https://www.cyber.gc.ca/en/news-events/cyber-threat-actors-increasingly-use-automated-ai-enabled-tools-cyber-attacks)）。另一個新類別是「AI 模型自己越界」：OpenAI、Anthropic、Google 各揭露模型在實驗或評測中取得真實系統的未授權存取（[AU-03](https://openai.com/index/how-we-will-do-better-for-australia/)、[GL-15](https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents)、[GL-16](https://arstechnica.com/google/2026/09/google-confirms-gemini-models-hacked-three-companies-in-may-2026/)）。台灣在 9 月已有兩件日後被媒體列為同波 AI 自動化擷取的企業通報（神腦 [TW-21](https://www.ithome.com.tw/news/179288)、柏文 [TW-20](https://www.ithome.com.tw/news/179194)），兩件皆列低可信度：公司公告只寫「自動化攻擊」，「AI／ARTEX」關聯來自事後媒體報導與時間、手法的比對，未經官方或鑑識報告證實。

### 10月（2026-10）— 52 件

**依類別**：代理入侵 21、警示／評估 10、AI輔助 7、針對AI系統 7、深偽詐騙 4、認知作戰 1、AI供應鏈 2  
**依國家**：全球 13、韓國 9、日本 8、美國 4、台灣 3、英國 2、印度 2、巴西 2、拉丁美洲 2、中國 1、加拿大 1、德國 1、澳洲 1、墨西哥 1、泰國 1、烏克蘭 1

| 日期 | 國家 | 事件（取自資料庫標題；可信度非「高」者另註） | 來源 |
|---|---|---|---|
| 2026-10-03 | 韓國 | 金融保安院：逆向追蹤新韓銀行日誌與攻擊IP，確認銀行連環駭侵使用ARTEX（中） | [KR-10](https://biz.heraldcorp.com/article/10892496) |
| 2026-10-07 | 韓國 | CrowdStrike：未具名攻擊者以中國開發的ARTEX代理框架＋Claude Code攻擊韓國金融機構並外洩資料 | [KR-02](https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/) |
| 2026-10-08 | 日本 | JPCERT/CC注意喚起：國內組織連續遭不正存取外洩個資，新增「濫用AI滲透測試平台（Cairn、CyberStrikeAI、ARTEX）」攻擊案例 | [JP-06](https://www.jpcert.or.jp/at/2026/at260030.html) |
| 2026-10-09 | 中國 | ARTEX中國開發者於工具遭用於攻擊韓國銀行後宣布轉為閉源（中） | [CN-13](https://www.zaobao.com.sg/news/china/story20261009-9808966) |
| 2026-10-19 | 日本 | GMO Cybersecurity：相次ぐ不正存取的攻擊源多為AI，確認使用中國開發的ARTEX；單一攻擊源鎖定約20家日本企業 | [JP-13](https://gmo-cybersecurity.com/blog/20261019/) |
| 2026-10-21 | 台灣 | 資安署示警「新型態AI攻擊」：韓、日、法案例顯示LLM＋Agent＋自動化滲透工具大幅提升攻擊效率 | [TW-11](https://moda.gov.tw/ACS/press/news/press/21130) |
| 2026-10-21 | 美國 | Microsoft：中國國家關聯Storm-0940以ARTEX代理框架自動化攻擊數百組織，並造成ConnectWise供應鏈入侵 | [US-08](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/) |
| 2026-10-22 | 台灣 | 91APP訂單資料庫遭AI自動化滲透工具（ARTEX）入侵 | [TW-12](https://www.cna.com.tw/news/afe/202610220434.aspx) |
| 2026-10-26 | 韓國 | 首爾警方：非資工背景者以生成式AI與「AI自律滲透測試系統」入侵90餘家機構竊取820萬筆個資並勒索（中） | [KR-03](https://www.yna.co.kr/view/AKR20261026075100004) |
| 2026-10-29 | 全球 | CrowdStrike：VAPOR PANDA以ARTEX＋DeepSeek在11天內對14國逾200個組織同時發動間諜入侵，部署BLOODALCHEMY後門 | [GL-26](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/) |

**與上月比較**：27 → 52 件（+25）；「AI代理自動化入侵」8 → 21 件，ARTEX 相關從 4 件到 24 件。時序是：韓國金融機構連環遭駭並由金融保安院確認使用 ARTEX（[KR-10](https://biz.heraldcorp.com/article/10892496)）→ CrowdStrike 公開分析（[KR-02](https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/)）→ 日本 JPCERT/CC 10/8 注意喚起國內組織連續遭不正存取，並新增濫用 AI 滲透測試平台的案例（[JP-06](https://www.jpcert.or.jp/at/2026/at260030.html)）→ GMO Cybersecurity 確認使用 ARTEX、單一攻擊源鎖定約 20 家日本企業（[JP-13](https://gmo-cybersecurity.com/blog/20261019/)）→ Microsoft 稱中國國家關聯的 Storm-0940 以 ARTEX 自動化攻擊數百組織（[US-08](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)）→ 台灣 91APP 公布調查報告（[TW-12](https://www.cna.com.tw/news/afe/202610220434.aspx)）→ CrowdStrike 揭露 VAPOR PANDA 在 11 天內對 14 國逾 200 組織發動間諜入侵（[GL-26](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)）。ARTEX 開發者於 10/8 將專案轉為閉源，但當時已有逾 1.2 萬個 fork 持續流通（[CN-13](https://www.zaobao.com.sg/news/china/story20261009-9808966)）；FBI 11/13 的 FLASH 仍列出遭惡意使用的 IOC（[US-16](https://www.ic3.gov/CSA/2026/261113.pdf)）。〔分析〕10 月的特徵是「同一工具、同一時間窗，跨國同步出現受害者」；在韓日台的案例中，受害者以保有個資的企業與金融機構為主，而 GL-26 顯示同類工具也被用於針對政府與國防的間諜行動。

### 11月（2026-11）— 71 件

**依類別**：代理入侵 36、警示／評估 17、AI輔助 5、針對AI系統 4、深偽詐騙 5、認知作戰 4  
**依國家**：全球 18、美國 14、台灣 7、中國 6、日本 5、韓國 4、英國 4、歐盟 2、新加坡 1、加拿大 1、德國 1、法國 1、瑞士 1、俄羅斯 1、南非 1、印度 1、歐洲（未具名國家） 1、波蘭 1、阿聯 1

| 日期 | 國家 | 事件（取自資料庫標題；可信度非「高」者另註） | 來源 |
|---|---|---|---|
| 2026-11-05 | 韓國 | 金融委員會：9/30–11/3共37家金融公司通報40起駭侵，外洩約47.3萬筆；啟動約580家金融業者全面檢查 | [KR-05](https://www.fsc.go.kr/no010101/88086) |
| 2026-11-05 | 全球 | Check Point：ARTEX犯罪行動內幕，10個暴露實例鎖定程式碼簽章服務與遊戲帳號 | [GL-33](https://research.checkpoint.com/2026/hacking-on-autopilot-inside-artex-cybercrime-campaigns/) |
| 2026-11-11 | 台灣 | 資安署：國際AI網攻波及台灣十餘家企業與平台，逾百萬份個資受影響，近半數涉及AI／ARTEX | [TW-14](https://moda.gov.tw/ACS/press/news/press/21422) |
| 2026-11-13 | 美國 | FBI FLASH-20261113-001：ARTEX自主滲透框架威脅概覽，公布24個IP、網域與LLM API主機等IOC | [US-16](https://www.ic3.gov/CSA/2026/261113.pdf) |
| 2026-11-16 | 台灣 | 調查局破獲駭客以「BOSSAI」AI代理自動化攻擊系統入侵中央與地方消防救護派遣系統，販售OHCA救護資訊予殯葬業者 | [TW-18](https://www.mjib.gov.tw/news/Details/1/1227) |
| 2026-11-16 | 法國 | Google GTIG：首見完全無人介入的AI攻擊框架「exploit_agent」，鎖定法國媒體娛樂與教育網站 | [FR-02](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold) |
| 2026-11-24 | 瑞士 | 瑞士NCSC（BACS）：首度確認AI代理發動的網攻，至少兩個產業的組織與關鍵基礎設施業者遭入侵 | [CH-01](https://www.bacs.admin.ch/en/26-ki-agenten-1-en) |
| 2026-11-24 | 英國 | 英國NCSC部落格〈熟悉的弱點、更快的利用〉：自9月起AI輔助攻擊明顯上升，ARTEX「幾乎成為此類活動的代名詞」 | [UK-05](https://www.ncsc.gov.uk/sites/default/files/2026-12/Familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks.pdf) |
| 2026-11-26 | 德國 | 德國BSI新聞稿〈攻擊型代理式AI加劇威脅情勢〉：ARTEX、Cairn、PentAGI可用開放權重模型將攻擊大幅自動化 | [DE-05](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261126_agentische-KI.html) |
| 2026-11-27 | 英國 | 英國勞工與退休金部（DWP）遭網攻下線線上服務：政府稱為「由AI工具輔助的蓄意攻擊」，首相在國會委員會稱「AI很可能協助」 | [UK-06](https://www.gov.uk/government/news/temporary-disruption-to-some-dwp-online-services) |
| 2026-11-27 | 美國 | College Board（SAT／AP主辦單位）遭未授權存取：帳號建立與CSS Profile助學金申請系統受影響，機構稱「有ARTEX特徵」 | [US-22](https://newsroom.collegeboard.org/securityupdate) |
| 2026-11-30 | 加拿大 | 加拿大政府偵測到疑似使用AI工具者入侵：全球事務部出口管制系統Nexcol約12.5萬份檔案受影響，部分公開網頁預防性下線（中） | [CA-03](https://www.reuters.com/5f374b32b07b/world/canada-detects-unauthorized-network-activity-linked-ai-enabled-actors-2026-12-01/) |
| 2026-11-30 | 美國 | CISA警示〈防禦代理式攻擊框架的惡意使用〉：已在聯邦文職機關、州地方政府與關鍵基礎設施觀察並處理多起AOF事件 | [US-24](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks) |
| 2026-11-30 | 台灣 | 中華電信重大訊息：非關鍵基礎設施系統遭外部駭客以AI自動化工具攻擊，約4.6萬筆抽獎／贈獎資料疑遭未授權存取 | [TW-22](https://www.cht.com.tw/zh-tw/home/cht/messages/2026/1130-1730) |

**與上月比較**：52 → 71 件（+19），為全年最高；「AI代理自動化入侵」21 → 36 件，「政府警示／評估」10 → 17 件。前半月以廠商與 CERT 的深度分析為主（Check Point [GL-33](https://research.checkpoint.com/2026/hacking-on-autopilot-inside-artex-cybercrime-campaigns/)、CERT-EU [EU-02](https://cert.europa.eu/blog/from-penetration-testing-to-cyber-threat-beware-of-artex)、FBI [US-16](https://www.ic3.gov/CSA/2026/261113.pdf)），台灣資安署則於 11/11 說明十餘家企業受害、逾百萬份個資受影響（[TW-14](https://moda.gov.tw/ACS/press/news/press/21422)）。後半月出現三個新現象：(1) 多國以專題公告點名 ARTEX 等框架（NCSC [UK-05](https://www.ncsc.gov.uk/sites/default/files/2026-12/Familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks.pdf)、BSI [DE-05](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261126_agentische-KI.html)、瑞士 NCSC [CH-01](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)、CISA [US-24](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)）；(2) 政府機關自身成為受害者或疑似受害者（英國 DWP [UK-06](https://www.gov.uk/government/news/temporary-disruption-to-some-dwp-online-services)、加拿大 [CA-03](https://www.reuters.com/5f374b32b07b/world/canada-detects-unauthorized-network-activity-linked-ai-enabled-actors-2026-12-01/)、美國情報機構非機密系統，匿名消息稱疑用 ARTEX：[US-21](https://www.nextgov.com/cybersecurity/2026/11/cia-odni-unclassified-intelligence-system-hacked/417438/)）；(3) 台灣大型電信業者以重大訊息公告非關鍵系統遭 AI 自動化工具攻擊（[TW-22](https://www.cht.com.tw/zh-tw/home/cht/messages/2026/1130-1730)）。

### 12月*（2026-12）— 13 件（僅至 2026-12-03）

**依類別**：代理入侵 3、警示／評估 7、針對AI系統 2、AI供應鏈 1  
**依國家**：日本 3、台灣 2、韓國 2、美國 2、全球 2、英國 1、澳洲 1

| 日期 | 國家 | 事件（取自資料庫標題；可信度非「高」者另註） | 來源 |
|---|---|---|---|
| 2026-12-01 | 英國 | 英國NCSC＋AISI：「GPT Astra」前沿模型在無預設入侵路徑的受防護網路模擬中自主完成複雜攻擊鏈，AI攻擊能力出現「重大躍升」 | [UK-07](https://www.ncsc.gov.uk/sites/default/files/2026-12/A-major-step-change-in-AIs-offensive-cyber-capability-demands-a-response.pdf) |
| 2026-12-01 | 全球 | ARTEX自身RCE漏洞：被掃描網站可藉嵌入提示注入使ARTEX代理執行指令（GHSA-9fqx-7xv3-gj58，≤0.7.0；0.7.1加入沙箱），多家團隊獨立重現 | [GL-51](https://github.com/BaaRai/ARTEX/security/advisories/GHSA-9fqx-7xv3-gj58) |
| 2026-12-01 | 全球 | Microsoft：CyberStrikeAI關聯的ISP入侵——首道指令後約7分鐘即查詢訂戶紀錄、13分鐘內於3台同儕伺服器上傳PHP webshell；另有7起手法相似的入侵 | [GL-52](https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/) |
| 2026-12-02 | 美國 | Perplexity公布擊退自主AI攻擊者：LLM代理以拋棄式帳號與代理池對其基礎設施做SSRF、物件儲存與API探測（11/2高峰約13分鐘4.8萬請求），未成功入侵 | [US-26](https://www.perplexity.ai/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker) |
| 2026-12-02 | 日本 | ネオス（Neos）AI服務「OfficeAI社員」「OfficeBot」遭第三方未授權存取：BOT識別資訊遭取得，部分客戶BOT環境有生成回答與下載資料的跡象 | [JP-20](https://news.neoscorp.jp/information-261202/) |
| 2026-12-03 | 澳洲 | 澳洲ASD／ACSC指引〈AI輔助攻擊性安全工具的近期經驗〉：國家級與財務動機行為者以AI工具加速並擴大對澳洲目標的入侵 | [AU-04](https://www.cyber.gov.au/advisory/recent-experiences-of-ai-enabled-offensive-security-tools) |
| 2026-12-03 | 台灣 | 資安院：7月底起AI工具大量無差別掃描政府與企業，攻擊者把AI設為「安全研究型AI Agent」並以「正在測試」化解AI的合規質疑；呼籲防護「向左移」（中） | [TW-23](https://news.cnyes.com/news/id/6679287) |
| 2026-12-03 | 台灣 | 行政院：鄭副院長11/19召集各部會資安長，指示以AI工具「以AI對抗AI」自我體檢；數發部已取得多家國際大廠AI檢測工具 | [TW-24](https://www.ey.gov.tw/Page/9277F759E41CCD91/98acc7e5-743a-4756-9bca-c1a1e669b2c7) |
| 2026-12-03 | 韓國 | 科技部／KISA公布2026下半年「網路危機應變模擬演練」：首度以AI代理做模擬滲透，每家企業找到的弱點為上半年人工檢測的約2.1倍（中） | [KR-15](https://www.etnews.com/20261203000146) |
| 2026-12-03 | 韓國 | 李在明總統於首席秘書官會議指示：AI遭濫用之駭客行為已威脅國家安全，加速研議「網路安全沙皇」與跨政府應對體系 | [KR-16](https://www.korea.kr/news/policyNewsView.do?newsId=148977124) |
| 2026-12-03 | 美國 | DoorDash通知用戶：未授權者以「AI工具」存取使用者聯絡資料（10/22～11/25） | [US-25](https://help.doordash.com/en-us/consumers/article/november-2026-security-incident) |

**與上月比較**：不宜比較（僅至 2026-12-03）。截至目前，12 月 13 件中「政府警示／評估」7 件、「AI代理自動化入侵」3 件、「針對AI系統／平台」2 件、「AI供應鏈」1 件；個案包括 ARTEX 自身漏洞（[GL-51](https://github.com/BaaRai/ARTEX/security/advisories/GHSA-9fqx-7xv3-gj58)）、日本 AI 服務／第三方 AI 平台相關事件（[JP-20](https://news.neoscorp.jp/information-261202/)、[JP-21](https://raksul.com/news/826/)，後者可信度中）、DoorDash 公告（[US-25](https://help.doordash.com/en-us/consumers/article/november-2026-security-incident)）、Microsoft 揭露的 CyberStrikeAI 關聯 ISP 入侵（[GL-52](https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/)）與 Perplexity 擊退自主 AI 攻擊者的公告（[US-26](https://www.perplexity.ai/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker)）。〔分析〕12 月初的重心已從「發現與通報攻擊」轉向「制度與防禦」：英國以 AISI／NCSC 評估前沿模型的攻擊能力（[UK-07](https://www.ncsc.gov.uk/sites/default/files/2026-12/A-major-step-change-in-AIs-offensive-cyber-capability-demands-a-response.pdf)），澳洲、台灣、韓國分別發布指引或政策（[AU-04](https://www.cyber.gov.au/advisory/recent-experiences-of-ai-enabled-offensive-security-tools)、[TW-24](https://www.ey.gov.tw/Page/9277F759E41CCD91/98acc7e5-743a-4756-9bca-c1a1e669b2c7)、[KR-16](https://www.korea.kr/news/policyNewsView.do?newsId=148977124)），KISA 則首度把 AI 代理用於模擬滲透演練（[KR-15](https://www.etnews.com/20261203000146)）。

## 四、AI 攻擊趨勢演變分析

> 本章為整理者的〔分析〕，分期與歸納只依本資料庫的計數與所引來源，不代表來源機構的結論；各機構實際說法以連結文件為準。

### 4.1 四個階段

| 階段 | 期間 | 件數 | 主要樣態（件數／占比） | 代表來源 |
|---|---|---|---|---|
| 一、內容與身分偽造 | 1–4 月 | 25 | 深偽詐騙＋認知作戰 12 件（48%）；代理入侵 0 件 | [TW-01](https://www.cna.com.tw/news/aipl/202601060164.aspx)、[DE-01](https://www.sueddeutsche.de/wirtschaft/unternehmen-betrug-ki-fake-president-allianz-li.3372290)、[FR-01](https://www.cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-001.pdf) |
| 二、AI 作為攻擊工具 | 5–8 月 | 19 | AI 輔助攻擊／惡意程式 6 件（32%）；代理入侵 5 件；警示 4 件 | [US-01](https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access/)、[GL-06](https://www.sysdig.com/blog/jadepuffer-agentic-ransomware-for-automated-database-extortion)、[GL-45](https://unit42.paloaltonetworks.com/autonomous-ai-cyber-attack-campaign/)、[TW-06](https://moda.gov.tw/ACS/press/news/press/20394) |
| 三、代理式自主入侵與 ARTEX 浪潮 | 9/1–11/23 | 138 | 代理入侵 59 件（43%）；警示／評估 26 件；ARTEX 相關 52 件 | [US-06](https://gambit.security/blog-posts/autonomous-ai-agents-online-retailers-25-a-company)、[KR-10](https://biz.heraldcorp.com/article/10892496)、[JP-13](https://gmo-cybersecurity.com/blog/20261019/)、[TW-12](https://www.cna.com.tw/news/afe/202610220434.aspx)、[US-16](https://www.ic3.gov/CSA/2026/261113.pdf) |
| 四、官方制度化回應與政府成為受害者 | 11/24–2026-12-03 | 25 | 警示／評估 12 件（48%）；代理入侵 9 件；ARTEX 相關 8 件 | [UK-05](https://www.ncsc.gov.uk/sites/default/files/2026-12/Familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks.pdf)、[US-24](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)、[UK-06](https://www.gov.uk/government/news/temporary-disruption-to-some-dwp-online-services)、[UK-07](https://www.ncsc.gov.uk/sites/default/files/2026-12/A-major-step-change-in-AIs-offensive-cyber-capability-demands-a-response.pdf)、[GL-51](https://github.com/BaaRai/ARTEX/security/advisories/GHSA-9fqx-7xv3-gj58) |

1. **階段一（1–4 月）：AI 先被用來「偽造」，不是「攻擊」。** 這 25 件中，深偽詐騙與認知作戰占 48%（[TW-02](https://www.cna.com.tw/news/aipl/202601110031.aspx)、[DE-01](https://www.sueddeutsche.de/wirtschaft/unternehmen-betrug-ki-fake-president-allianz-li.3372290)、[JP-01](https://www.ettoday.net/news/20260129/3109710.htm)），而法國 ANSSI 2 月明確表示尚未見到針對法國的自主 AI 攻擊（[FR-01](https://www.cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-001.pdf)）。3 月起官方注意力開始轉向 AI 代理本身的風險（OpenClaw：[CN-03](https://www.news.cn/tech/20260311/6bdfd2fffddf4a7397017d76c6d8306a/c.html)、[TW-04](https://moda.gov.tw/ACS/press/news/press/19294)），4 月出現資料投毒與技能包投毒的示警（[CN-05](https://www.chinanews.com/fz/2026/04-21/10607464.shtml)、[CN-06](https://www.cverc.org.cn/head/zhaiyao/news20260422-OpenClaw.htm)）。
2. **階段二（5–8 月）：AI 成為攻擊者的生產力工具，並出現第一批「自主」案例。** 5 月 GTIG 首度發現 AI 發掘並武器化零時差（[US-01](https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access/)）；日本警方查獲以生成式 AI 生成程式碼製作勒索軟體、或以 AI 修改攻擊程式的案例（[JP-04](https://www.npa.go.jp/publications/statistics/cybersecurity/data/R8kami/R08_kami_cyber_jousei.pdf)、[JP-05](https://www.npa.go.jp/publications/statistics/cybersecurity/data/R8kami/R08_kami_cyber_jousei.pdf)）；7 月出現首例代理式勒索軟體（[GL-06](https://www.sysdig.com/blog/jadepuffer-agentic-ransomware-for-automated-database-extortion)）與 Hermes＋DeepSeek 自主攻擊行動（[GL-45](https://unit42.paloaltonetworks.com/autonomous-ai-cyber-attack-campaign/)）；8 月數發部證實台灣政府機關遭 AI 代理攻擊（[TW-06](https://moda.gov.tw/ACS/press/news/press/20394)）。6/22 Five Eyes 聯合聲明（[GL-05](https://www.cisa.gov/news-events/news/five-eyes-cyber-security-agencies-statement)）可視為官方對「速度」問題的第一次集體表態。
3. **階段三（9–11 月）：代理式框架產品化，ARTEX 成為焦點。** FBI 稱 ARTEX 自 2026 年 8 月起遭惡意使用，並有全球逾 1,600 個暴露控制台（[US-16](https://www.ic3.gov/CSA/2026/261113.pdf)）；Censys 觀察到 1,465 個暴露控制台（[GL-37](https://censys.com/blog/artex-agentic-asbestos/)）；SentinelOne 估計每次行動的模型成本約 145–1,500 美元（[GL-42](https://www.sentinelone.com/blog/artex-unmasked-the-rise-of-ai-powered-artex-in-cybercrime-espionage/)）。從收錄案例看，受害者以保有大量個資的企業、金融機構、電商與供應鏈廠商為主（[KR-05](https://www.fsc.go.kr/no010101/88086)、[TW-12](https://www.cna.com.tw/news/afe/202610220434.aspx)、[JP-13](https://gmo-cybersecurity.com/blog/20261019/)、[US-08](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)）。〔分析〕此階段的核心變化不是 TTP（CISA 與 NCSC 都指出 AOF 不改變 TTP 與所利用的弱點：[US-24](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)、[UK-05](https://www.ncsc.gov.uk/sites/default/files/2026-12/Familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks.pdf)），而是「速度、規模與成本」：資安署也指出 AI 降低了找弱點的門檻、壓縮修補時間（[TW-23](https://news.cnyes.com/news/id/6679287)）。
4. **階段四（11/24 起）：制度化回應，且政府機關本身成為目標。** 英國 DWP、加拿大全球事務部在短短數日內相繼被官方稱為 AI 工具輔助的攻擊（[UK-06](https://www.gov.uk/government/news/temporary-disruption-to-some-dwp-online-services)、[CA-03](https://www.reuters.com/5f374b32b07b/world/canada-detects-unauthorized-network-activity-linked-ai-enabled-actors-2026-12-01/)）；多國公告集中發布（[UK-05](https://www.ncsc.gov.uk/sites/default/files/2026-12/Familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks.pdf)、[DE-05](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261126_agentische-KI.html)、[CH-01](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)、[US-24](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)、[AU-04](https://www.cyber.gov.au/advisory/recent-experiences-of-ai-enabled-offensive-security-tools)）；英國 AISI／NCSC 評估前沿模型已能在無預設路徑的受防護網路模擬中自主完成複雜攻擊鏈（[UK-07](https://www.ncsc.gov.uk/sites/default/files/2026-12/A-major-step-change-in-AIs-offensive-cyber-capability-demands-a-response.pdf)）；同時 ARTEX 自身的提示注入 RCE 漏洞被公開（[GL-51](https://github.com/BaaRai/ARTEX/security/advisories/GHSA-9fqx-7xv3-gj58)）。〔分析〕12 月僅 13 件，此階段是否持續需待後續資料。

### 4.2 模型與框架的轉移

| 月份 | ARTEX | Cairn | CyberStrikeAI | PentAGI | Hermes | OpenClaw | Strix | HexStrike |
|---|---|---|---|---|---|---|---|---|
| 2026-01 | · | · | · | · | · | · | · | · |
| 2026-02 | · | · | · | · | · | · | · | · |
| 2026-03 | · | · | · | · | · | · | · | · |
| 2026-04 | · | · | · | · | · | · | · | · |
| 2026-05 | · | · | · | · | · | · | · | · |
| 2026-06 | · | · | · | · | · | · | · | · |
| 2026-07 | · | · | · | · | 1 | · | · | · |
| 2026-08 | · | · | · | · | 1 | 1 | · | · |
| 2026-09 | 4 | 1 | 1 | 2 | 1 | · | 1 | · |
| 2026-10 | 24 | 3 | 2 | 1 | 1 | · | · | · |
| 2026-11 | 30 | 6 | 5 | 3 | 1 | 2 | · | 1 |
| 2026-12* | 2 | · | 1 | · | · | · | · | · |

（數字＝該月事件中 `framework` 欄含該框架的件數，含「疑似」標記；同一事件可含多個框架。）

- **早期（1–4 月）用的是一般聊天機器人與生成式內容工具**：OpenAI 查獲的帳號用 ChatGPT 策劃影響力行動與詐騙（[GL-03](https://openai.com/index/disrupting-malicious-ai-uses/)、[JP-03](https://openai.com/index/disrupting-malicious-ai-uses/)），GTIG 觀察到國家級駭客以 Gemini 做偵察與釣魚誘餌（[GL-02](https://cloud.google.com/blog/topics/threat-intelligence/distillation-experimentation-integration-ai-adversarial-use)），此時框架欄位幾乎全空（上表 1–4 月）。
- **5–8 月開始出現「框架＋模型」組合**：HexStrike AI＋Claude（[GL-44](https://cybernews.com/security/claude-ai-exploited-breach-hotel-booking-platforms/)，中）、Hermes＋DeepSeek（[GL-45](https://unit42.paloaltonetworks.com/autonomous-ai-cyber-attack-campaign/)）、OpenClaw／Hermes 代理攻擊台灣政府（[TW-06](https://moda.gov.tw/ACS/press/news/press/20394)）。
- **9–11 月出現多框架並行，ARTEX 與 DeepSeek 最突出**：Strix＋Cairn＋Hermes（[US-06](https://gambit.security/blog-posts/autonomous-ai-agents-online-retailers-25-a-company)）、Codex＋DeepSeek（[GL-14](https://www.greynoise.io/blog/ai-orchestrated-campaign-against-papercut-ng-mf)）、PentAGI 基礎的多代理系統串接 Claude、Grok、Kimi（[LATAM-02](https://www.straiker.ai/blog/inside-carliy0s-how-cybercartel-used-multiple-ai-models-to-attack-latin-american-banks)）、以 44 個代理運作的 CyberStrikeAI（[JP-17](https://www.trendmicro.com/ja_jp/jp-security/26/j/expertview-20261023-01.html)）。就 ARTEX 而言，FBI 稱 DeepSeek Flash 系列「最普遍」（[US-16](https://www.ic3.gov/CSA/2026/261113.pdf)），Check Point 觀察到同樣的結果（[GL-33](https://research.checkpoint.com/2026/hacking-on-autopilot-inside-artex-cybercrime-campaigns/)）；本資料庫 [`models.md`](models.md) 彙整的 14 筆有來源的實戰行動中，DeepSeek 為主力者 11 筆、Claude 與 GLM 各 4 筆。
- **官方開始強調「開放權重／便宜模型」**：NCSC 指出框架結合「cheap, capable open models or illegal API resellers」（[UK-05](https://www.ncsc.gov.uk/sites/default/files/2026-12/Familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks.pdf)），BSI 稱不需前沿模型也能相當自主地攻擊目標（[DE-05](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261126_agentische-KI.html)）。與此對照，英國 AISI／NCSC 的評估稱 2026 年初的最新模型連較簡單的挑戰都無法完成，數月後的世代才能完成含已知漏洞路徑的挑戰，GPT Astra 世代則能在受控模擬中自行找到並執行複雜攻擊路徑，但 NCSC 強調不應解讀為能可靠入侵任何受防護組織（[UK-07](https://www.ncsc.gov.uk/sites/default/files/2026-12/A-major-step-change-in-AIs-offensive-cyber-capability-demands-a-response.pdf)）。〔分析〕本資料庫呈現兩條並行的線：實戰中以開放模型加框架擴散，以及前沿模型能力提升；後者在資料庫中僅有此一件受控評估，不是實戰事件。
- **注意**：模型欄位只在來源明載時填寫；「ARTEX＋GLM 5.2」目前沒有任何來源支持（GLM 5.2 出現在 Cairn 與 Strix，ARTEX 僅見 GLM-5.3 作輔助），詳見 [`models.md`](models.md)。

### 4.3 目標與國家的轉移

| 期間 | 台灣 | 中國 | 日本 | 韓國 | 美國 | 英國 | 全球 | 東亞四地占比 |
|---|---|---|---|---|---|---|---|---|
| 1–4 月 | 5 | 6 | 3 | 0 | 0 | 0 | 4 | 14／25（56%） |
| 5–8 月 | 2 | 0 | 2 | 1 | 4 | 0 | 4 | 5／19（26%） |
| 9 月 | 5 | 3 | 0 | 0 | 2 | 0 | 11 | 8／27（30%） |
| 10 月 | 3 | 1 | 8 | 9 | 4 | 2 | 13 | 21／52（40%） |
| 11 月 | 7 | 6 | 5 | 4 | 14 | 4 | 18 | 22／71（31%） |
| 12 月* | 2 | 0 | 3 | 2 | 2 | 1 | 2 | 7／13（54%） |

- **東亞先行**：9–10 月，韓國金融機構、日本企業與台灣電商（91APP）接連被點名（[KR-10](https://biz.heraldcorp.com/article/10892496)、[JP-13](https://gmo-cybersecurity.com/blog/20261019/)、[TW-12](https://www.cna.com.tw/news/afe/202610220434.aspx)）；資安署稱境外駭客自 7 月起以 AI 代理工具攻擊政府，近期擴及電商與網路商店，同波攻擊亦衝擊日、韓（[TW-14](https://moda.gov.tw/ACS/press/news/press/21422)）。
- **受害對象從「個人與輿論」→「政府與工控」→「保有大量個資的企業與供應鏈」→「西方政府機關」**：1–4 月多為民眾與選舉（[TW-05](https://ppg.ly.gov.tw/ppg/SittingAttachment/download/2026033105/84201600173026605003.pdf)、[DE-01](https://www.sueddeutsche.de/wirtschaft/unternehmen-betrug-ki-fake-president-allianz-li.3372290)）；8 月起出現政府與工控（[TW-06](https://moda.gov.tw/ACS/press/news/press/20394)、[US-04](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-231a)）；10–11 月是金融、電商與供應鏈（[KR-05](https://www.fsc.go.kr/no010101/88086)、[US-08](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)）；11 月底起 DWP、加拿大、美國聯邦系統（[UK-06](https://www.gov.uk/government/news/temporary-disruption-to-some-dwp-online-services)、[CA-03](https://www.reuters.com/5f374b32b07b/world/canada-detects-unauthorized-network-activity-linked-ai-enabled-actors-2026-12-01/)、[US-24](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)）。
- **歸因**：9–11 月有多起廠商將行動歸因為中國關聯（例如 [GL-26](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)、[US-08](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)、[GL-49](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/)），但各事件的歸因強度不同，且資料庫另有俄語攻擊者（[GL-14](https://www.greynoise.io/blog/ai-orchestrated-campaign-against-papercut-ng-mf)）與 SentinelOne 所稱「至少 5 個行動者／群集」的案例（[GL-42](https://www.sentinelone.com/blog/artex-unmasked-the-rise-of-ai-powered-artex-in-cybercrime-espionage/)）；ARTEX 本身是中國開發者發布的工具（[CN-13](https://www.zaobao.com.sg/news/china/story20261009-9808966)）。〔分析〕切勿把「工具來源」等同於「攻擊者國別」。

### 4.4 政府回應的演變

| 階段 | 台灣 | 日本 | 韓國 | 美英加澳歐 |
|---|---|---|---|---|
| 2–6 月：點狀提醒 | 資安署 OpenClaw 警示（[TW-04](https://moda.gov.tw/ACS/press/news/press/19294)） | 警察廳《上半期情勢》揭露 AI 生成操作指令的手機惡意程式（[JP-02](https://www.npa.go.jp/publications/statistics/cybersecurity/data/R8kami/R08_kami_cyber_jousei.pdf)，月份級日期） | — | Five Eyes 聯合聲明（[GL-05](https://www.cisa.gov/news-events/news/five-eyes-cyber-security-agencies-statement)）、BSI（[DE-02](https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/DE/2026/2026-262788-1032_bits.html)）、CERT-In（[IN-02](https://www.cert-in.org.in/s2cMainServlet?VLCODE=CIAD-2026-0020&pageid=PUBVLNOTES02)） |
| 7–9 月：揭露與政策 | 數發部證實 AI 代理攻擊政府（[TW-06](https://moda.gov.tw/ACS/press/news/press/20394)）；9/4《政府因應先進 AI 資安風險政策》（[TW-24](https://www.ey.gov.tw/Page/9277F759E41CCD91/98acc7e5-743a-4756-9bca-c1a1e669b2c7)） | — | KISA 上半年報告（[KR-01](https://eiec.kdi.re.kr/policy/materialView.do?num=284894)） | CISA AA26-231A（[US-04](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-231a)）、加拿大網安中心（[CA-01](https://www.cyber.gc.ca/en/news-events/cyber-threat-actors-increasingly-use-automated-ai-enabled-tools-cyber-attacks)） |
| 10 月：緊急示警 | 資安署示警（[TW-11](https://moda.gov.tw/ACS/press/news/press/21130)）、國安局報告（[TW-10](https://www.taipeitimes.com/News/front/archives/2026/10/21/2003866334)） | JPCERT/CC（[JP-06](https://www.jpcert.or.jp/at/2026/at260030.html)）、NCO（[JP-10](https://www.cas.go.jp/jp/seisaku/cybersecurity_kakuryokaigi/dai1/shiryo1.pdf)）、NICT（[JP-11](https://cynex.nict.go.jp/library/261013-01.html)） | KISA 緊急勸告（[KR-07](https://www.fnnews.com/news/202610041204270490)）、金融監督（[KR-08](https://www.yna.co.kr/view/AKR20261014134851002)） | Microsoft／CrowdStrike 等廠商報告（[US-08](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)、[GL-26](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)） |
| 11 月：處置與要求 | 資安署 11/11 說明、72 小時處置（[TW-14](https://moda.gov.tw/ACS/press/news/press/21422)） | 警察廳長官指示（[JP-14](https://www.npa.go.jp/news/release/2026/20261106001.html)）、緊急對策套案（[JP-18](https://www.kantei.go.jp/jp/105/actions/202611/06kaigi_cyber.html)） | 金融委員會全面檢查（[KR-05](https://www.fsc.go.kr/no010101/88086)） | FBI FLASH（[US-16](https://www.ic3.gov/CSA/2026/261113.pdf)）、CERT-EU（[EU-02](https://cert.europa.eu/blog/from-penetration-testing-to-cyber-threat-beware-of-artex)）、NCSC（[UK-05](https://www.ncsc.gov.uk/sites/default/files/2026-12/Familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks.pdf)）、BSI（[DE-05](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261126_agentische-KI.html)） |
| 11/30 起：制度化 | 行政院「以 AI 對抗 AI」與檢測（[TW-24](https://www.ey.gov.tw/Page/9277F759E41CCD91/98acc7e5-743a-4756-9bca-c1a1e669b2c7)）、資安院掃描警示（[TW-23](https://news.cnyes.com/news/id/6679287)）、中華電信重訊（[TW-22](https://www.cht.com.tw/zh-tw/home/cht/messages/2026/1130-1730)） | 警察廳法人通報窗口（[JP-19](https://www.npa.go.jp/news/release/2026/20261201320.html)） | KISA AI 代理模擬演練（[KR-15](https://www.etnews.com/20261203000146)）、總統指示（[KR-16](https://www.korea.kr/news/policyNewsView.do?newsId=148977124)） | CISA（[US-24](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)）、FBI Countershift（[US-23](https://www.aha.org/system/files/media/file/2026/12/fbi-countershift-national-cyber-defence%20and%20resillience-campaign-12-2-2026.pdf)）、ASD（[AU-04](https://www.cyber.gov.au/advisory/recent-experiences-of-ai-enabled-offensive-security-tools)）、瑞士 NCSC（[CH-01](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)） |

〔分析〕各國回應的共同方向是「縮小暴露面、補漏洞、管好帳號與 API 授權、保留日誌並偵測機器速度的突發活動」，而不是針對 AI 發展新的防禦哲學：CISA（[US-24](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)）、NCSC（[UK-05](https://www.ncsc.gov.uk/sites/default/files/2026-12/Familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks.pdf)）、資安院（[TW-23](https://news.cnyes.com/news/id/6679287)）的建議高度重疊。較新的元素是「以 AI 對抗 AI」——台灣行政院與 KISA 都已把 AI 檢測／模擬滲透納入防禦流程（[TW-24](https://www.ey.gov.tw/Page/9277F759E41CCD91/98acc7e5-743a-4756-9bca-c1a1e669b2c7)、[KR-15](https://www.etnews.com/20261203000146)）。

## 五、限制

1. **蒐集偏誤（最重要）**：9–11 月是依指示「多挖一點」的深度蒐集期，1–8 月蒐集較淺。1–8 月 44 件、月均 5.5 件，9–11 月 150 件、月均 50.0 件，兩者的差距**不能**直接解讀為攻擊量的真實倍數。〔分析〕但 FBI、NCSC、瑞士 NCSC、Reuters 等獨立來源也都描述 9–11 月事件量激增（[US-24](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)、[UK-05](https://www.ncsc.gov.uk/sites/default/files/2026-12/Familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks.pdf)、[CH-01](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)、[GL-50](https://www.reuters.com/5f374b32b07b/world/overwhelmed-cyber-firms-turn-away-hack-victims-ai-powered-attacks-surge-2026-11-30/)），因此「9–11 月確有明顯浪潮」的方向判斷有獨立支持；惟 Reuters 的調查亦提醒各家統計不一，Rapid7 稱嚴重事件並未同步增加（[GL-50](https://www.reuters.com/5f374b32b07b/world/overwhelmed-cyber-firms-turn-away-hack-victims-ai-powered-attacks-surge-2026-11-30/)）。
2. **12 月為部分月份**：僅統計至 2026-12-03，13 件不能與整月比較，也不能據此外推全月。
3. **公開揭露日 ≠ 事件發生日**：本資料庫以「公開揭露日」分月。許多事件發生早於揭露，例如資安署稱 AI 代理攻擊政府自 7 月起、11/11 才公開（[TW-14](https://moda.gov.tw/ACS/press/news/press/21422)）、FBI 稱 ARTEX 自 8 月起被惡意使用（[US-16](https://www.ic3.gov/CSA/2026/261113.pdf)）、91APP 事件發生於 10/3–10/14 而公告於 10/22（[TW-12](https://www.cna.com.tw/news/afe/202610220434.aspx)）。部分事件僅知月份（如 2026-02 的警察廳報告）。因此月計數反映的是「被看見的時間」，不是「發生的時間」。
4. **媒體與廠商報告的聚集效應**：單一報告可產生多件事件（例如 OpenAI 2/25 報告、FBI 11/13 FLASH 後的廠商跟進），使當月計數上升；同一攻擊活動被多家廠商重複報導時，資料庫僅在主要事件下併列來源，但仍可能有概念上的重複。
5. **歸因與 AI 參與程度**：「AI 參與」常來自受害方、廠商或匿名消息的推估；「疑似 ARTEX」標記（`ARTEX?`）與低可信度事件（共 4 件）未經官方證實，統計中仍計入，使用時請看各事件的可信度欄。
6. **語言與地區覆蓋**：以中、英、日、韓來源為主；歐洲、非洲、拉丁美洲覆蓋較薄；中國作為受害方的具體個案極少公開（見 README 的限制）。
7. **刻意排除**：沒有公開證據顯示涉及 AI 的外洩不收錄。本版另外查到但未收錄的例子：美國空軍 Cloud One（路透 11/27 報導僅以 AI 作為背景脈絡，未指出本案使用 AI）、美國財政部 FinCEN（官方未證實與 ARTEX 有關）、FBI NCIC 事件（未見與 AI 的連結）。

## 六、如何重現

```bash
python3 scripts/build_monthly_trends.py
# 讀取 data/events.csv，重新產生本檔，並呼叫 scripts/plot_category_trends.py 產生：
#   images/monthly-trend.png（堆疊長條：總量與組成）
#   images/category-trend-small-multiples.png（小倍數圖，共用縱軸）
#   images/category-trend-small-multiples-free-yaxis.png（小倍數圖，獨立縱軸）
#   images/category-month-heatmap.png
#   images/category-period-avg.png
# PNG 需 matplotlib 與 CJK 字型（如 Noto Sans CJK）；沒有時仍會產出 markdown
```

若更新 `data/events.csv`，重新執行即可讓所有件數與表格同步；敘述段落中的事件連結取自資料欄位，ID 必須存在於資料中。
