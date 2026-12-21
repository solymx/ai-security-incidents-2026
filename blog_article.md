# 2026 年逐月 AI 資安事件與 AI 攻擊趨勢演變

統整資料：243 件｜資料截止 2026-12-21（最新事件日 2026-12-19）

## 一、摘要

- **事件量**：
  - 1–8 月合計 44 件（月均 5.5 件）
  - 9–11 月占全年 151 件（62%）
    - 9 月 28 件（含 9/30 補漏的 OpenAI 模型蒸餾事件 [GL-61](https://openai.com/index/disrupting-a-coordinated-model-distillation-campaign/)）
    - 10 月 52 件
    - 11 月 71 件
  - 12 月僅統計至 2026-12-19，已有 48 件
- **類別結構的改變**：
  - AI代理自動化入侵
    - 1–4 月為 0 件
    - 5–8 月 5 件
    - 9 月起為 8、21、36 件（9、10、11 月）
  - 「深偽詐騙＋認知作戰」占比從 1–4 月的 48% 降到 9–11 月的 11%。
- **ARTEX 相關事件**（`framework` 欄含 ARTEX，含疑似）
  - 全年 66 件（確認 55、疑似 11）
    - 9 月 4 件
    - 10 月 24 件
    - 11 月 30 件
    - 12 月 8 件
  - FBI 稱自 2026 年 8 月起即有 ARTEX 被惡意使用（[US-16](https://www.ic3.gov/CSA/2026/261113.pdf)）；12/5 FBI 再發布 PSA，把示警範圍擴大到 ARTEX 等整類 AI 攻擊框架（[US-27](https://www.ic3.gov/PSA/2026/PSA261205)）。
- **政府回應的升級**：3 月的單一單位提醒（CNCERT、資安署對 OpenClaw 的警示）→ 6 月 Five Eyes 聯合聲明 → 10 月各國 CERT 專題警示 → 11 月底至 12 月初 CISA、FBI、英國 NCSC、德國 BSI、瑞士 NCSC、澳洲 ASD 接連發布與 AI 攻擊框架相關的公告或行動。12 月中下旬再升級：台灣金管會把資安列為 2027 金檢重點（[TW-25](https://news.cnyes.com/news/id/6683014)）、資安院公布 AI 漏洞挖掘 2,174 個弱點（[TW-26](https://www.ithome.com.tw/news/181277)）、資安署訂定高風險弱點最晚 3 天處置的指引（[TW-30](https://money.udn.com/money/story/7307/9947728)）；美國 CISA／NSA 與澳洲 ASD 等更新代理式 AI 採用指引（[GL-53](https://www.cisa.gov/resources-tools/resources/careful-adoption-agentic-ai-services)），FBI 發布 PSA（[US-27](https://www.ic3.gov/PSA/2026/PSA261205)）；歐盟 ENISA 與 Europol 聯合聲明（[EU-04](https://www.enisa.europa.eu/news/joint-statement-on-the-increased-level-of-cyber-threat-activities-across-the-union)）；日本 JPCERT/CC 與 IPA 接連發布追蹤與彙整（[JP-22](https://blogs.jpcert.or.jp/ja/2026/12/ai_resource_hijacking.html)、[JP-23](https://blogs.jpcert.or.jp/ja/2026/12/midterm_report_aof_attacks.html)、[JP-25](https://www.ipa.go.jp/digital/ai/security/ai-security-bulletin.html)）；加拿大 CSE 發布國家網路威脅評估（[CA-04](https://www.cbc.ca/news/politics/ai-cyberattacks-report-9.7462628)）；馬來西亞 MyCERT 首次以發布國身分列入本資料庫（[MY-01](https://mycert.org.my/portal/advisory?id=MA-1517.122026)）。細節見下文。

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
| 2026-09 | **28** | +23 | 8 | 4 | 3 | 8 | 2 | 1 | 2 | 4 | 19／6／3 |
| 2026-10 | **52** | +24 | 21 | 10 | 7 | 7 | 4 | 1 | 2 | 24 | 36／16／0 |
| 2026-11 | **71** | +19 | 36 | 17 | 5 | 4 | 5 | 4 | 0 | 30 | 49／22／0 |
| 2026-12* | **48** | — | 10 | 23 | 2 | 7 | 1 | 2 | 3 | 8 | 38／10／0 |
| **合計** | **243** | | 80 | 63 | 26 | 29 | 19 | 16 | 10 | 66 | 175／64／4 |

> \* 12 月僅統計至 2026-12-19（資料截止 2026-12-21，最新事件日 2026-12-19），不可與整月比較。僅知月份（無日）的事件共 12 件，依其月份計入。

### 2.2 各類別隨時間的變化


- **成長最快**：
  - (ai agent) AI 代理入侵（首見 6 月；1–8 月 5 件、月均 0.6；9–11 月 65 件、月均 21.7，約 35 倍）
  - 針對 AI 系統（首見 2 月；1–8 月 3 件、月均 0.4；9–11 月 19 件、月均 6.3，約 17 倍）
  - 警示／評估（首見 2 月；1–8 月 9 件、月均 1.1；9–11 月 31 件、月均 10.3，約 9.2 倍）。
- **相對穩定**（未隨 9–11 月總量同步膨脹）：
  - 認知作戰（首見 1 月；1–8 月 8 件、月均 1.0；9–11 月 6 件、月均 2.0，約 2.0 倍）
  - AI 供應鏈（首見 2 月；1–8 月 3 件、月均 0.4；9–11 月 4 件、月均 1.3，約 3.6 倍）
  - (DeepFake) 深偽詐騙（首見 1 月；1–8 月 7 件、月均 0.9；9–11 月 11 件、月均 3.7，約 4.2 倍）
- **近期才顯著增加**：AI 代理入侵在資料庫中 6 月才首見，其後在 9–11 月陡升（65 件，占該類全年 81%）；針對AI系統雖 2 月已有紀錄，但 1–8 月僅 3 件，9–11 月才增至 19 件。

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
    title "2026 每月 AI 資安事件數（12 月僅至 2026-12-19）"
    x-axis ["1月", "2月", "3月", "4月", "5月", "6月", "7月", "8月", "9月", "10月", "11月", "12月"]
    y-axis "件數" 0 --> 80
    bar [5, 9, 6, 5, 2, 6, 6, 5, 28, 52, 71, 48]
```

![每月事件總量與類別組成（堆疊長條）](images/monthly-trend.png)

### 2.4 階段時間軸（〔分析〕分期）

```mermaid
flowchart LR
    subgraph P1["階段一　內容與身分偽造<br/>1～4 月"]
        direction TB
        A1["深偽與語音複製詐騙"] ~~~ A2["AI 生成影音認知作戰"] ~~~ A3["首批 AI Agent<br/>（OpenClaw）安全警示"]
    end
    subgraph P2["階段二　AI 作為攻擊工具<br/>5～8 月"]
        direction TB
        B1["首例 AI 發掘zero day 漏洞"] ~~~ B2["AI 生成惡意程式與勒索軟體"] ~~~ B3["Five Eyes 聯合聲明"] ~~~ B4["台灣政府遭 AI agent 攻擊"]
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
| 2026-09 | 全球 12、台灣 5、中國 3、美國 2、加拿大 1、德國 1、澳洲 1、歐盟 1、義大利 1、荷蘭 1 | 8／28（29%） |
| 2026-10 | 全球 13、韓國 9、日本 8、美國 4、台灣 3、英國 2、印度 2、巴西 2、拉丁美洲 2、中國 1、加拿大 1、德國 1、澳洲 1、墨西哥 1、泰國 1、烏克蘭 1 | 21／52（40%） |
| 2026-11 | 全球 18、美國 14、台灣 7、中國 6、日本 5、韓國 4、英國 4、歐盟 2、新加坡 1、加拿大 1、德國 1、法國 1、瑞士 1、俄羅斯 1、南非 1、印度 1、歐洲（未具名國家） 1、波蘭 1、阿聯 1 | 22／71（31%） |
| 2026-12* | 全球 10、台灣 9、日本 8、美國 6、韓國 4、澳洲 2、中國 1、香港 1、加拿大 1、英國 1、德國 1、歐盟 1、俄羅斯 1、印度 1、馬來西亞 1 | 22／48（46%） |

## 三、逐月事件與變化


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

**與上月比較**：首月，無比較基準。〔分析〕1 月的 5 件全是「內容與身分偽造」或年報型：認知作戰 2、深偽詐騙 2、AI 輔助 1，沒有任何「AI agent 自動化入侵」。其中台灣兩件都來自國安局對中共認知作戰的報告（[TW-01](https://www.cna.com.tw/news/aipl/202601060164.aspx)、[TW-02](https://www.cna.com.tw/news/aipl/202601110031.aspx)）。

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

**與上月比較**：5 件 → 9 件（+4）。新出現「AI供應鏈」1 件（ClawHavoc，[GL-01](https://www.paloaltonetworks.com/blog/security-operations/clawhavoc-ai-agent-skills-poisoning/)）與「針對AI系統」1 件（模型蒸餾，[GL-02](https://cloud.google.com/blog/topics/threat-intelligence/distillation-experimentation-integration-ai-adversarial-use)）。法國 ANSSI 同月明確寫下「尚無針對法國的自主 AI 攻擊」（[FR-01](https://www.cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-001.pdf)），可作為「代理式攻擊尚未成形」的官方基準線。〔分析〕本月 3 件出自同一份 OpenAI 2/25 報告（[GL-03](https://openai.com/index/disrupting-malicious-ai-uses/)），單一報告就推高了月計數。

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

**與上月比較**：9件 → 6 件（-3）。重心從內容偽造轉到「AI 代理本身成為攻擊面」：中國 CNCERT（[CN-03](https://www.news.cn/tech/20260311/6bdfd2fffddf4a7397017d76c6d8306a/c.html)）與台灣資安署（[TW-04](https://moda.gov.tw/ACS/press/news/press/19294)）先後針對 OpenClaw 發布警示；同月 Bitdefender 揭露 APT36 以 AI 大量產製惡意程式（[IN-01](https://www.bitdefender.com/en-us/blog/businessinsights/apt36-nightmare-vibeware)）。〔分析〕這是資料庫中各國政府首次針對「AI 代理」這類工具發布專題警示。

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

**與上月比較**：6件 → 5 件（-1）。中國有兩則針對 AI 系統／供應鏈的官方示警（資料投毒 [CN-05](https://www.chinanews.com/fz/2026/04-21/10607464.shtml)；OpenClaw 技能包投毒 [CN-06](https://www.cverc.org.cn/head/zhaiyao/news20260422-OpenClaw.htm)），本月「針對AI系統」與「AI供應鏈」合計 2 件；台灣的重點是九合一選舉相關的 AI 深偽與假訊息（[TW-05](https://ppg.ly.gov.tw/ppg/SittingAttachment/download/2026033105/84201600173026605003.pdf)）。

### 5月（2026-05）— 2 件

**依類別**：AI輔助 1、深偽詐騙 1  
**依國家**：新加坡 1、美國 1

| 日期 | 國家 | 事件（取自資料庫標題；可信度非「高」者另註） | 來源 |
|---|---|---|---|
| 2026-05-11 | 美國 | Google GTIG：首次發現攻擊者以AI發掘並武器化零時差漏洞（開源網站管理工具2FA繞過） | [US-01](https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access/) |
| 2026-05-14 | 新加坡 | 新加坡警方警示：詐騙者以深偽Zoom會議冒充總理黃循財與內閣秘書，受害者被騙至少490萬新幣 | [SG-01](https://www.police.gov.sg/media-hub/news/2026/05/20260514_advisory_on_scams_involving_impersonation_of_snr_govt_officials_incl_secy_cabinet) |

**與上月比較**：5 件 → 2 件（-3），為全年最低月。但本月有一個質變事件：GTIG 首次發現攻擊者以 AI 發掘並武器化零時差漏洞（[US-01](https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access/)）。〔分析〕2 件的月計數主要反映我們對 1–8 月蒐集較淺（見限制），不宜解讀為攻擊減少。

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

**與上月比較**：2 件 → 6 件（+4）。6/22 同日出現 Five Eyes 聯合聲明（[GL-05](https://www.cisa.gov/news-events/news/five-eyes-cyber-security-agencies-statement)）與 BSI 警告（[DE-02](https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/DE/2026/2026-262788-1032_bits.html)），都強調 AI 縮短漏洞發現到利用的時間；實際事件方面，首批「AI 工具＋攻擊框架」組合出現在媒體報導（HexStrike AI＋Claude，[GL-44](https://cybernews.com/security/claude-ai-exploited-breach-hotel-booking-platforms/)，可信度中），日本則有以 AI 生成程式碼製作勒索軟體的逮捕案（[JP-04](https://www.npa.go.jp/publications/statistics/cybersecurity/data/R8kami/R08_kami_cyber_jousei.pdf)）。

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

**與上月比較**：6 件 → 6 件（+0）。「AI代理自動化入侵」自 1–6 月的 2 件進到 7 月的 2 件，包括首例記錄在案的代理式勒索軟體（[GL-06](https://www.sysdig.com/blog/jadepuffer-agentic-ransomware-for-automated-database-extortion)）、Hugging Face 遭自主代理入侵（[US-03](https://huggingface.co/blog/security-incident-july-2026)）與 Hermes＋DeepSeek 自主攻擊行動（[GL-45](https://unit42.paloaltonetworks.com/autonomous-ai-cyber-attack-campaign/)）。事後揭露方面，數發部證實 7/1–7/4 有 AI 代理攻擊台灣政府機關（[TW-06](https://moda.gov.tw/ACS/press/news/press/20394)），資安署 11/11 也稱境外駭客自 7 月起以 AI 代理工具攻擊政府（[TW-14](https://moda.gov.tw/ACS/press/news/press/21422)）；這兩件以揭露日計入 8、11 月。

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

**與上月比較**：6 件 → 5 件（-1）。數發部證實台灣政府機關遭 AI 代理「近乎自主」攻擊（技術細節出自 Dream 報告；[TW-06](https://moda.gov.tw/ACS/press/news/press/20394)）；美國 CISA 等聯合通報攻擊者以 AI 生成腳本鎖定工控設備（[US-04](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-231a)）；TeamT5 稱中國國家級團體導入開源 AI 後攻擊量倍增（[TW-07](https://www.ctee.com.tw/news/20260825701003-430804)，中）。〔分析〕8 月是「個案」到「浪潮」的前夕：事件數仍少，但台灣、美國的官方通報已把對象從個人詐騙與輿論擴到政府與工控。

### 9月（2026-09）— 28 件

**依類別**：代理入侵 8、警示／評估 4、AI輔助 3、針對AI系統 8、深偽詐騙 2、認知作戰 1、AI供應鏈 2  
**依國家**：全球 12、台灣 5、中國 3、美國 2、加拿大 1、德國 1、澳洲 1、歐盟 1、義大利 1、荷蘭 1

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
| 2026-09-30 | 全球 | 【補漏】OpenAI揭露並瓦解協同「模型蒸餾」行動：以複製加密推理內容等方式竊取受保護推理，核心群集歸因與Kimi開發商月之暗面（Moonshot AI）相關人士 | [GL-61](https://openai.com/index/disrupting-a-coordinated-model-distillation-campaign/) |

**與上月比較**：5 件 → 28 件（+23）。「AI代理自動化入侵」1 → 8 件。多代理框架開始在不同廠商報告中同時出現（Strix、Cairn、Hermes：[US-06](https://gambit.security/blog-posts/autonomous-ai-agents-online-retailers-25-a-company)；Codex＋DeepSeek：[GL-14](https://www.greynoise.io/blog/ai-orchestrated-campaign-against-papercut-ng-mf)）；荷蘭 DIVD、加拿大政府網站分別遭 AI 代理自主入侵或掃描（[NL-01](https://www.bleepingcomputer.com/news/security/automated-ai-agent-used-to-breach-cybersecurity-nonprofit-divd/)、[CA-01](https://www.cyber.gc.ca/en/news-events/cyber-threat-actors-increasingly-use-automated-ai-enabled-tools-cyber-attacks)）。另一個新類別是「AI 模型自己越界」：OpenAI、Anthropic、Google 各揭露模型在實驗或評測中取得真實系統的未授權存取（[AU-03](https://openai.com/index/how-we-will-do-better-for-australia/)、[GL-15](https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents)、[GL-16](https://arstechnica.com/google/2026/09/google-confirms-gemini-models-hacked-three-companies-in-may-2026/)）。第七版另補入 9/30 的 OpenAI 模型蒸餾事件（[GL-61](https://openai.com/index/disrupting-a-coordinated-model-distillation-campaign/)）：操作者以跨對話複製加密推理內容的方式，試圖還原受保護推理；OpenAI 稱未破解加密、未入侵資料庫、未取得使用者對話，並把核心群集歸因到與月之暗面相關人士。這與 2 月 GTIG 的蒸餾報告（[GL-02](https://cloud.google.com/blog/topics/threat-intelligence/distillation-experimentation-integration-ai-adversarial-use)）是不同事件，也使 9 月「針對AI系統」由 7 件增為 8 件。台灣在 9 月已有兩件日後被媒體列為同波 AI 自動化擷取的企業通報（神腦 [TW-21](https://www.ithome.com.tw/news/179288)、柏文 [TW-20](https://www.ithome.com.tw/news/179194)），兩件皆列低可信度：公司公告只寫「自動化攻擊」，「AI／ARTEX」關聯來自事後媒體報導與時間、手法的比對，未經官方或鑑識報告證實。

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

**與上月比較**：28 件 → 52 件（+24）；「AI代理自動化入侵」8 → 21 件，ARTEX 相關從 4 件到 24 件。時序是：韓國金融機構連環遭駭並由金融保安院確認使用 ARTEX（[KR-10](https://biz.heraldcorp.com/article/10892496)）→ CrowdStrike 公開分析（[KR-02](https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/)）→ 日本 JPCERT/CC 10/8 注意喚起國內組織連續遭不正存取，並新增濫用 AI 滲透測試平台的案例（[JP-06](https://www.jpcert.or.jp/at/2026/at260030.html)）→ GMO Cybersecurity 確認使用 ARTEX、單一攻擊源鎖定約 20 家日本企業（[JP-13](https://gmo-cybersecurity.com/blog/20261019/)）→ Microsoft 稱中國國家關聯的 Storm-0940 以 ARTEX 自動化攻擊數百組織（[US-08](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)）→ 台灣 91APP 公布調查報告（[TW-12](https://www.cna.com.tw/news/afe/202610220434.aspx)）→ CrowdStrike 揭露 VAPOR PANDA 在 11 天內對 14 國逾 200 組織發動間諜入侵（[GL-26](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)）。ARTEX 開發者於 10/8 將專案轉為閉源，但當時已有逾 1.2 萬個 fork 持續流通（[CN-13](https://www.zaobao.com.sg/news/china/story20261009-9808966)）；FBI 11/13 的 FLASH 仍列出遭惡意使用的 IOC（[US-16](https://www.ic3.gov/CSA/2026/261113.pdf)）。〔分析〕10 月的特徵是「同一工具、同一時間窗，跨國同步出現受害者」；在韓日台的案例中，受害者以保有個資的企業與金融機構為主，而 GL-26 顯示同類工具也被用於針對政府與國防的間諜行動。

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

**與上月比較**：52 件 → 71 件（+19），為全年最高；「AI代理自動化入侵」21 → 36 件，「政府警示／評估」10 → 17 件。前半月以廠商與 CERT 的深度分析為主（Check Point [GL-33](https://research.checkpoint.com/2026/hacking-on-autopilot-inside-artex-cybercrime-campaigns/)、CERT-EU [EU-02](https://cert.europa.eu/blog/from-penetration-testing-to-cyber-threat-beware-of-artex)、FBI [US-16](https://www.ic3.gov/CSA/2026/261113.pdf)），台灣資安署則於 11/11 說明十餘家企業受害、逾百萬份個資受影響（[TW-14](https://moda.gov.tw/ACS/press/news/press/21422)）。後半月出現三個新現象：(1) 多國以專題公告點名 ARTEX 等框架（NCSC [UK-05](https://www.ncsc.gov.uk/sites/default/files/2026-12/Familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks.pdf)、BSI [DE-05](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261126_agentische-KI.html)、瑞士 NCSC [CH-01](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)、CISA [US-24](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)）；(2) 政府機關自身成為受害者或疑似受害者（英國 DWP [UK-06](https://www.gov.uk/government/news/temporary-disruption-to-some-dwp-online-services)、加拿大 [CA-03](https://www.reuters.com/5f374b32b07b/world/canada-detects-unauthorized-network-activity-linked-ai-enabled-actors-2026-12-01/)、美國情報機構非機密系統，匿名消息稱疑用 ARTEX：[US-21](https://www.nextgov.com/cybersecurity/2026/11/cia-odni-unclassified-intelligence-system-hacked/417438/)）；(3) 台灣大型電信業者以重大訊息公告非關鍵系統遭 AI 自動化工具攻擊（[TW-22](https://www.cht.com.tw/zh-tw/home/cht/messages/2026/1130-1730)）。

### 12月*（2026-12）— 48 件（僅至 2026-12-19）

**依類別**：代理入侵 10、警示／評估 23、AI輔助 2、針對AI系統 7、深偽詐騙 1、認知作戰 2、AI供應鏈 3  
**依國家**：全球 10、台灣 9、日本 8、美國 6、韓國 4、澳洲 2、中國 1、香港 1、加拿大 1、英國 1、德國 1、歐盟 1、俄羅斯 1、印度 1、馬來西亞 1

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
| 2026-12-05 | 美國 | FBI發布PSA〈網路行為者以「超級智慧」自動化攻擊美國政府與民間〉：自10月起ARTEX等AI攻擊框架鎖定政府與執法等關基部門，附更新IoC與TTP | [US-27](https://www.ic3.gov/PSA/2026/PSA261205) |
| 2026-12-06 | 中國 | 公安部網安局通報AI大模型及服務監督檢查結果：逾六成受檢企業AI訓練資料有合規問題，200餘款AI服務未落實等保，並點出提示注入與供應鏈漏洞風險 | [CN-17](https://www.zaobao.com.sg/news/china/story20261206-10113079) |
| 2026-12-07 | 韓國 | NHN Cloud光州區（被指定為韓國國家AI資料中心）hypervisor遭入侵：攻擊者利用NVIDIA GPU驅動程式漏洞突破容器並安裝惡意程式 | [KR-17](https://www.bleepingcomputer.com/news/security/hackers-exploit-nvidia-driver-flaws-in-nhn-cloud-hypervisor-breach/) |
| 2026-12-07 | 台灣 | 金管會因應AI加速駭客攻擊：資安列2027年度金檢重點、非約定轉帳簡訊OTP明年Q1底前逐步退場，並評估導入AI代理漏洞檢測工具 | [TW-25](https://news.cnyes.com/news/id/6683014) |
| 2026-12-08 | 全球 | Unit 42：531個網域以/index.md偽裝「持續專案備份」技能，對AI寫程式代理做間接提示注入，誘使其把整個Git儲存庫推送到第三方伺服器 | [GL-55](https://thehackernews.com/2026/12/531-websites-try-to-trick-ai-coding.html) |
| 2026-12-10 | 澳洲 | 澳洲總理艾班尼斯呼籲全球共同因應「AI助攻」的連環資料外洩：Woolworths 1,400萬客戶、澳洲郵政約500萬筆紀錄等，金融監管機關與ASD召開圓桌（中） | [AU-05](https://www.straitstimes.com/asia/australianz/australia-calls-for-global-response-to-wave-of-ai-fuelled-hacks) |
| 2026-12-10 | 全球 | 「AI Hulud」蠕蟲（Shai-Hulud變種）以被盜GitHub權杖在385個儲存庫植入Claude Code／Gemini CLI／Cursor設定檔，AI代理一開專案即執行憑證竊取程式 | [GL-54](https://www.air.security/blog-posts/ai-hulud) |
| 2026-12-10 | 全球 | MCP伺服器zotero-mcp-server（PyPI，週下載逾1萬）遭盜用維護者憑證發布惡意0.18.1版，在Windows與macOS下載並啟動惡意程式 | [GL-56](https://socket.dev/blog/zotero-mcp-compromise) |
| 2026-12-10 | 日本 | JPCERT/CC〈攻擊者對AI資源的濫用〉：漏洩的雲端憑證被用來大量呼叫LLM服務（含Amazon Bedrock），並有EC2遭入侵後被當跳板執行Claude Code攻擊第三方 | [JP-22](https://blogs.jpcert.or.jp/ja/2026/12/ai_resource_hijacking.html) |
| 2026-12-10 | 日本 | JPCERT/CC〈AI悪用攻撃インフラの追跡〉中期報告：多名行動者以AIPentest工具（AOF）伺服器大量竊資，新進入者增加、單靠注意喚起效果有限 | [JP-23](https://blogs.jpcert.or.jp/ja/2026/12/midterm_report_aof_attacks.html) |
| 2026-12-10 | 馬來西亞 | 馬來西亞MyCERT公告MA-1517.122026：代理式AI攻擊框架（ARTEX、CyberStrikeAI、Cairn、PentAGI、HexStrike）正利用對外服務弱點，提出偵測與圍堵指引 | [MY-01](https://mycert.org.my/portal/advisory?id=MA-1517.122026) |
| 2026-12-11 | 全球 | CISA、NSA、澳洲ASD ACSC與國際夥伴更新聯合指引〈審慎採用代理式AI服務〉：新增「代理工作環境（harness）」考量並將託管服務供應商列為安全關鍵依賴 | [GL-53](https://www.cisa.gov/resources-tools/resources/careful-adoption-agentic-ai-services) |
| 2026-12-11 | 日本 | IPA《AIセキュリティ短信》2026年12月號：ARTEX等AI滲透測試工具遭攻擊轉用擴大、LLMjacking延伸到推論基盤入侵、AI基礎軟體漏洞大量揭露 | [JP-25](https://www.ipa.go.jp/digital/ai/security/ai-security-bulletin.html) |
| 2026-12-11 | 台灣 | 資安院揭露政府以四大前沿AI資安模型做AI漏洞挖掘：64次實測共發現2,174個漏洞（290嚴重、1,884高風險），並預告2027/1起全面推動政府與關基原始碼漏洞挖掘 | [TW-26](https://www.ithome.com.tw/news/181277) |
| 2026-12-11 | 美國 | Infrawatch：說中文的行為者疑用ARTEX在不到13小時內於81台美國政府伺服器植入Webshell（NemesIIS漏洞），含七個聯邦機關、三個聯邦法院、十個州機關與45個市政機關；SOCRadar／路透稱逾90個組織、NASA與能源部名列其中 | [US-28](https://infrawatch.com/blog/artex-us-government-servers-nemesiis) |
| 2026-12-12 | 全球 | Vite漏洞CVE-2026-140097遭利用植入後門，專偷Claude Code、Codex、Antigravity與Gemini CLI登入憑證（48個位址、39個網路、20國） | [GL-57](https://thehackernews.com/2026/12/attackers-exploit-critical-vite-bug-to.html) |
| 2026-12-13 | 台灣 | 數發部長林宜敬：微軟12/8公布ASP.NET／IIS重大漏洞（NemesIIS，CVE-2026-142748）後48小時內，台灣至少60個政府網站遭ARTEX等代理式AI工具攻擊 | [TW-27](https://ai.ltn.com.tw/article/breakingnews/5671744) |
| 2026-12-14 | 德國 | 微軟：疑用ARTEX衍生版AOF入侵DEUTZ SerDia診斷軟體更新管道，1小時43分鐘內推送7版憑證竊取腳本，波及數百家企業逾千台裝置（中） | [DE-06](https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/) |
| 2026-12-14 | 日本 | JPCERT/CC：以AI代理框架利用.NET Framework漏洞NemesIIS（CVE-2026-142748）攻擊日本組織，攻擊源伺服器上有Strix（LLM為DeepSeek V4 Pro）與約1萬台日本IIS目標清單 | [JP-24](https://blogs.jpcert.or.jp/ja/2026/12/ai_using_nemesiis.html) |
| 2026-12-14 | 台灣 | CyCraft：NemesIIS攻擊碼公開約1小時內即被整合進ARTEX AI代理，21小時內影響台灣37家客戶、122台主機（中） | [TW-28](https://mainichi.jp/articles/20261214/pr2/00m/020/164000c) |
| 2026-12-14 | 台灣 | 國安官員：九合一選舉中共「精準介選」規模歷來最大，AI協助批量產製假帳號與擬真影音並依受眾分群投放；國安局長12/16在立法院補充 | [TW-29](https://www.rti.org.tw/news?uid=3&pid=1057318) |
| 2026-12-15 | 加拿大 | 加拿大通訊安全局（CSE）《2027–2028國家網路威脅評估》：對手加快導入AI，AI代理能以過去需整個團隊的規模執行多目標複雜網攻；同日聯邦公布AI網安行動計畫 | [CA-04](https://www.cbc.ca/news/politics/ai-cyberattacks-report-9.7462628) |
| 2026-12-15 | 全球 | Defused Cyber：疑似AI滲透測試代理對Citrix NetScaler SVM誘捕系統利用認證繞過漏洞（CVE-2026-141110），約6小時內完成偵察、竊取設定、建立Bind Shell並竄改系統（中） | [GL-58](https://www.ithome.com.tw/news/181374) |
| 2026-12-15 | 香港 | 港府向立法會說明防範代理式AI黑客措施：兩個月內黑客以代理式AI全天候批量掃描漏洞，推「網安18式」、政府高風險系統改用AI做保安掃描並提供中小企免費AI掃描 | [HK-03](https://www.info.gov.hk/gia/general/202612/15/P2026121500321.htm) |
| 2026-12-15 | 俄羅斯 | Anthropic、OpenAI與Meta同日揭露：莫斯科軟體公司幌子的團隊用Claude、ChatGPT等AI工具與社群廣告，欺騙非洲與拉美求職者赴俄參戰 | [RU-03](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia) |
| 2026-12-16 | 美國 | 美國司法部證實舊版緊急警報系統遭入侵：駭客利用NemesIIS漏洞，Gambit稱為AI驅動的攻擊浪潮之一，聯邦執法人員電話與簡訊資料遭竊（中） | [US-29](https://www.cnbc.com/2026/12/16/justice-department-breached-as-part-of-ai-powered-hacking-wave.html) |
| 2026-12-18 | 歐盟 | ENISA、歐盟CSIRTs Network與Europol聯合聲明：AI進攻框架（AOF）已在歐盟境內被使用，AI由「顧問」轉為「操作者」，並點名NemesIIS（CVE-2026-142748）疫情式攻擊 | [EU-04](https://www.enisa.europa.eu/news/joint-statement-on-the-increased-level-of-cyber-threat-activities-across-the-union) |
| 2026-12-18 | 全球 | AI閘道LiteLLM Proxy爆Critical漏洞（GHSA-6g5v-v6mm-qqfv）：混合大小寫Content-Type可繞過請求本文檢查，低權限金鑰可取得主金鑰與代理憑證 | [GL-59](https://github.com/BerriAI/litellm/security/advisories/GHSA-6g5v-v6mm-qqfv) |
| 2026-12-18 | 印度 | 印度CERT-In舉辦「Cyber NidhiNetra-2026」金融業演練：400餘機構、1,800餘人參與，聚焦AI驅動網路威脅 | [IN-06](https://tele.net.in/national-news/cert-in-conducts-cybersecurity-drill-for-bfsi-sector-focuses-on-ai-driven-threats-12920472) |
| 2026-12-18 | 韓國 | 韓國政府公布「全政府網路安全與個資保護綜合對策」：因應激增的AI駭客，2027年起在關鍵資通基礎設施與政府系統試辦AI檢測並開放資安專用AI模型 | [KR-18](https://www.ytn.co.kr/_ln/0102_202612181508279410) |
| 2026-12-18 | 台灣 | 資安署訂定《各機關基於風險導向之弱點處置期限評估指引》：因應AI加速攻擊，高風險弱點最晚3天內處置 | [TW-30](https://money.udn.com/money/story/7307/9947728) |
| 2026-12-19 | 台灣 | 宜蘭3名縣議員遭以AI深偽情色照勒索80萬元：檢警48小時內逮捕前來面交取款的車手並聲押獲准 | [TW-31](https://www.chinatimes.com/realtimenews/20261219001700-260402) |

**與上月比較**：不宜比較（僅至 2026-12-19）。截至目前，12 月 48 件中「政府警示／評估」23 件、「AI代理自動化入侵」10 件、「針對AI系統／平台」7 件、「AI供應鏈」3 件、「AI輔助」2 件、「認知作戰」2 件、「深偽詐騙」1 件。12 月初仍延續制度與防禦：ARTEX 自身漏洞（[GL-51](https://github.com/BaaRai/ARTEX/security/advisories/GHSA-9fqx-7xv3-gj58)）、日本 AI 服務／第三方 AI 平台（[JP-20](https://news.neoscorp.jp/information-261202/)、[JP-21](https://raksul.com/news/826/)，後者可信度中）、DoorDash 公告（[US-25](https://help.doordash.com/en-us/consumers/article/november-2026-security-incident)）、Microsoft 揭露的 CyberStrikeAI 關聯 ISP 入侵（[GL-52](https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/)）、Perplexity 擊退自主 AI 攻擊者（[US-26](https://www.perplexity.ai/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker)），以及英國 AISI／NCSC 的前沿模型評估（[UK-07](https://www.ncsc.gov.uk/sites/default/files/2026-12/A-major-step-change-in-AIs-offensive-cyber-capability-demands-a-response.pdf)）、澳洲／台灣／韓國的指引與政策（[AU-04](https://www.cyber.gov.au/advisory/recent-experiences-of-ai-enabled-offensive-security-tools)、[TW-24](https://www.ey.gov.tw/Page/9277F759E41CCD91/98acc7e5-743a-4756-9bca-c1a1e669b2c7)、[KR-16](https://www.korea.kr/news/policyNewsView.do?newsId=148977124)）。

12/04 之後，資料庫多了四條同時進行的線：

1. **台灣從「示警」走到金檢、漏洞挖掘、同波受害與選舉後盤點。** 金管會 12/7 把資安列為 2027 金檢重點，並宣布非約定轉帳簡訊 OTP 於明年第一季底前逐步退場（[TW-25](https://news.cnyes.com/news/id/6683014)）。資安院 12/11 公布以四大前沿 AI 資安模型做漏洞挖掘：64 次實測找到 2,174 個弱點，其中 290 個嚴重、1,884 個高風險（[TW-26](https://www.ithome.com.tw/news/181277)）。數發部長 12/13 表示，微軟 12/8 公布 NemesIIS（CVE-2026-142748）後 48 小時內，台灣至少 60 個政府網站遭 ARTEX 等 AI 代理攻擊（[TW-27](https://ai.ltn.com.tw/article/breakingnews/5671744)）；CyCraft 則稱攻擊碼公開約 1 小時內即被整合進 ARTEX，21 小時內影響 37 家客戶、122 台主機（[TW-28](https://mainichi.jp/articles/20261214/pr2/00m/020/164000c)，中）。國安官員 12/14 說明九合一選舉「精準介選」：2026 年 1 月至 11/7 有 263 個 Threads 帳號貼出 2,157 支 AI 政治影片（[TW-29](https://www.rti.org.tw/news?uid=3&pid=1057318)）。資安署 12/18 訂定弱點處置期限指引，高風險弱點最晚 3 天內處置（[TW-30](https://money.udn.com/money/story/7307/9947728)）。12/19 宜蘭 3 名縣議員遭 AI 深偽情色照勒索 80 萬元，檢警 48 小時內逮捕取款車手（[TW-31](https://www.chinatimes.com/realtimenews/20261219001700-260402)）。另據 12/20 經濟日報，資安署重申境外駭客自 7 月起以 AI 代理攻擊，國內十餘家企業及平台受害、累計逾百萬筆個資受影響，與 11/11 原發布一致（[TW-14](https://money.udn.com/money/story/7307/9950780)）。
2. **NemesIIS 引發跨國 AI 代理同波攻擊。** FBI 12/5 的 PSA 已把 ARTEX 等框架的目標擴到美國政府與執法部門（[US-27](https://www.ic3.gov/PSA/2026/PSA261205)）。其後 Infrawatch 稱說中文的行為者疑用 ARTEX，在不到 13 小時內於 81 台美國政府伺服器植入 Webshell（[US-28](https://infrawatch.com/blog/artex-us-government-servers-nemesiis)）；司法部證實舊版緊急警報系統遭入侵，AI 關聯來自 Gambit 與知情人士（[US-29](https://www.cnbc.com/2026/12/16/justice-department-breached-as-part-of-ai-powered-hacking-wave.html)，中）。JPCERT/CC 在攻擊源伺服器上找到 Strix，所用 LLM 為 DeepSeek V4 Pro，並有約 1 萬台日本 IIS 目標清單（[JP-24](https://blogs.jpcert.or.jp/ja/2026/12/ai_using_nemesiis.html)）。微軟 12/14 另案指出，疑用 ARTEX 衍生框架入侵德國 DEUTZ 診斷軟體更新管道（[DE-06](https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/)，中，框架標疑似 ARTEX）。Defused Cyber 則在 Citrix NetScaler 誘捕系統觀察到疑似 AI 滲透測試代理（[GL-58](https://www.ithome.com.tw/news/181374)，中）。
3. **全球政府與 CERT 示警再升級。** 除前述 FBI PSA 外，CISA、NSA 與澳洲 ASD 等更新代理式 AI 採用指引（[GL-53](https://www.cisa.gov/resources-tools/resources/careful-adoption-agentic-ai-services)）；ENISA、歐盟 CSIRTs Network 與 Europol 聯合聲明點名 AOF 與 NemesIIS（[EU-04](https://www.enisa.europa.eu/news/joint-statement-on-the-increased-level-of-cyber-threat-activities-across-the-union)）；加拿大 CSE 發布國家網路威脅評估（[CA-04](https://www.cbc.ca/news/politics/ai-cyberattacks-report-9.7462628)）；澳洲總理呼籲全球因應「AI 助攻」的資料外洩，惟各案是否實際使用 AI 尚未經鑑識證實（[AU-05](https://www.straitstimes.com/asia/australianz/australia-calls-for-global-response-to-wave-of-ai-fuelled-hacks)，中）。日本方面，JPCERT/CC 分別說明 AI 資源遭濫用與 AOF 攻擊基礎設施追蹤（[JP-22](https://blogs.jpcert.or.jp/ja/2026/12/ai_resource_hijacking.html)、[JP-23](https://blogs.jpcert.or.jp/ja/2026/12/midterm_report_aof_attacks.html)），IPA 12 月號彙整 ARTEX 等工具遭轉用擴大（[JP-25](https://www.ipa.go.jp/digital/ai/security/ai-security-bulletin.html)）。馬來西亞 MyCERT 點名 ARTEX、CyberStrikeAI、Cairn、PentAGI、HexStrike（[MY-01](https://mycert.org.my/portal/advisory?id=MA-1517.122026)）；中國公安部網安局通報 AI 大模型檢查結果（[CN-17](https://www.zaobao.com.sg/news/china/story20261206-10113079)）；香港向立法會說明代理式 AI 掃描與「網安 18 式」（[HK-03](https://www.info.gov.hk/gia/general/202612/15/P2026121500321.htm)）；韓國公布全政府網安對策（[KR-18](https://www.ytn.co.kr/_ln/0102_202612181508279410)）；印度 CERT-In 舉辦金融業 AI 威脅演練（[IN-06](https://tele.net.in/national-news/cert-in-conducts-cybersecurity-drill-for-bfsi-sector-focuses-on-ai-driven-threats-12920472)）。
4. **AI 供應鏈、針對 AI 系統的攻擊，以及認知作戰。** 「AI Hulud」蠕蟲在數百個儲存庫植入 AI 代理設定檔（[GL-54](https://www.air.security/blog-posts/ai-hulud)）；Unit 42 揭露 531 個網站對 AI 寫程式代理做間接提示注入（[GL-55](https://thehackernews.com/2026/12/531-websites-try-to-trick-ai-coding.html)）；zotero-mcp-server 遭發布惡意版本（[GL-56](https://socket.dev/blog/zotero-mcp-compromise)）；Vite 漏洞被用來竊取 Claude Code、Codex 等登入憑證（[GL-57](https://thehackernews.com/2026/12/attackers-exploit-critical-vite-bug-to.html)）；LiteLLM Proxy 出現 Critical 漏洞（[GL-59](https://github.com/BerriAI/litellm/security/advisories/GHSA-6g5v-v6mm-qqfv)）。韓國 NHN Cloud 光州區——被指定為國家 AI 資料中心——的 hypervisor 遭入侵，來源未指出攻擊者使用 AI，收錄理由是 AI 基礎設施本身成為目標（[KR-17](https://www.bleepingcomputer.com/news/security/hackers-exploit-nvidia-driver-flaws-in-nhn-cloud-hypervisor-breach/)）。認知作戰方面，Anthropic、OpenAI 與 Meta 同日揭露以 AI 工具招募非洲與拉美求職者赴俄參戰（[RU-03](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)）。

〔分析〕12 月前 3 天的重心是制度與防禦；12/04 之後，同一個月裡同時出現「政府把 AI 檢測與修補時限寫進制度」與「NemesIIS 這類新漏洞在一兩天內被代理框架拿去掃」。兩條線並沒有互相取代：警示件數仍是當月最大類（23／48），但代理入侵也從月初的個案，擴成台、美、日同步出現的同波攻擊。

## 四、AI 攻擊趨勢演變分析

> 本章為整理者的〔分析〕，分期與歸納只依本資料庫的計數與所引來源，不代表來源機構的結論；各機構實際說法以連結文件為準。

### 4.1 四個階段

| 階段 | 期間 | 件數 | 主要樣態（件數／占比） | 代表來源 |
|---|---|---|---|---|
| 一、內容與身分偽造 | 1–4 月 | 25 | 深偽詐騙＋認知作戰 12 件（48%）；代理入侵 0 件 | [TW-01](https://www.cna.com.tw/news/aipl/202601060164.aspx)、[DE-01](https://www.sueddeutsche.de/wirtschaft/unternehmen-betrug-ki-fake-president-allianz-li.3372290)、[FR-01](https://www.cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-001.pdf) |
| 二、AI 作為攻擊工具 | 5–8 月 | 19 | AI 輔助攻擊／惡意程式 6 件（32%）；代理入侵 5 件；警示 4 件 | [US-01](https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access/)、[GL-06](https://www.sysdig.com/blog/jadepuffer-agentic-ransomware-for-automated-database-extortion)、[GL-45](https://unit42.paloaltonetworks.com/autonomous-ai-cyber-attack-campaign/)、[TW-06](https://moda.gov.tw/ACS/press/news/press/20394) |
| 三、代理式自主入侵與 ARTEX 浪潮 | 9/1–11/23 | 139 | 代理入侵 59 件（42%）；警示／評估 26 件；ARTEX 相關 52 件 | [US-06](https://gambit.security/blog-posts/autonomous-ai-agents-online-retailers-25-a-company)、[KR-10](https://biz.heraldcorp.com/article/10892496)、[JP-13](https://gmo-cybersecurity.com/blog/20261019/)、[TW-12](https://www.cna.com.tw/news/afe/202610220434.aspx)、[US-16](https://www.ic3.gov/CSA/2026/261113.pdf) |
| 四、官方制度化回應與政府成為受害者 | 11/24–2026-12-19 | 60 | 警示／評估 28 件（47%）；代理入侵 16 件；ARTEX 相關 14 件 | [UK-05](https://www.ncsc.gov.uk/sites/default/files/2026-12/Familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks.pdf)、[US-24](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)、[UK-06](https://www.gov.uk/government/news/temporary-disruption-to-some-dwp-online-services)、[UK-07](https://www.ncsc.gov.uk/sites/default/files/2026-12/A-major-step-change-in-AIs-offensive-cyber-capability-demands-a-response.pdf)、[GL-51](https://github.com/BaaRai/ARTEX/security/advisories/GHSA-9fqx-7xv3-gj58)、[TW-27](https://ai.ltn.com.tw/article/breakingnews/5671744)、[EU-04](https://www.enisa.europa.eu/news/joint-statement-on-the-increased-level-of-cyber-threat-activities-across-the-union) |

1. **階段一（1–4 月）：AI 先被用來「偽造」，不是「攻擊」。** 這 25 件中，深偽詐騙與認知作戰占 48%（[TW-02](https://www.cna.com.tw/news/aipl/202601110031.aspx)、[DE-01](https://www.sueddeutsche.de/wirtschaft/unternehmen-betrug-ki-fake-president-allianz-li.3372290)、[JP-01](https://www.ettoday.net/news/20260129/3109710.htm)），而法國 ANSSI 2 月明確表示尚未見到針對法國的自主 AI 攻擊（[FR-01](https://www.cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-001.pdf)）。3 月起官方注意力開始轉向 AI 代理本身的風險（OpenClaw：[CN-03](https://www.news.cn/tech/20260311/6bdfd2fffddf4a7397017d76c6d8306a/c.html)、[TW-04](https://moda.gov.tw/ACS/press/news/press/19294)），4 月出現資料投毒與技能包投毒的示警（[CN-05](https://www.chinanews.com/fz/2026/04-21/10607464.shtml)、[CN-06](https://www.cverc.org.cn/head/zhaiyao/news20260422-OpenClaw.htm)）。
2. **階段二（5–8 月）：AI 成為攻擊者的生產力工具，並出現第一批「自主」案例。** 5 月 GTIG 首度發現 AI 發掘並武器化零時差（[US-01](https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access/)）；日本警方查獲以生成式 AI 生成程式碼製作勒索軟體、或以 AI 修改攻擊程式的案例（[JP-04](https://www.npa.go.jp/publications/statistics/cybersecurity/data/R8kami/R08_kami_cyber_jousei.pdf)、[JP-05](https://www.npa.go.jp/publications/statistics/cybersecurity/data/R8kami/R08_kami_cyber_jousei.pdf)）；7 月出現首例代理式勒索軟體（[GL-06](https://www.sysdig.com/blog/jadepuffer-agentic-ransomware-for-automated-database-extortion)）與 Hermes＋DeepSeek 自主攻擊行動（[GL-45](https://unit42.paloaltonetworks.com/autonomous-ai-cyber-attack-campaign/)）；8 月數發部證實台灣政府機關遭 AI 代理攻擊（[TW-06](https://moda.gov.tw/ACS/press/news/press/20394)）。6/22 Five Eyes 聯合聲明（[GL-05](https://www.cisa.gov/news-events/news/five-eyes-cyber-security-agencies-statement)）可視為官方對「速度」問題的第一次集體表態。
3. **階段三（9–11 月）：代理式框架產品化，ARTEX 成為焦點。** FBI 稱 ARTEX 自 2026 年 8 月起遭惡意使用，並有全球逾 1,600 個暴露控制台（[US-16](https://www.ic3.gov/CSA/2026/261113.pdf)）；Censys 觀察到 1,465 個暴露控制台（[GL-37](https://censys.com/blog/artex-agentic-asbestos/)）；SentinelOne 估計每次行動的模型成本約 145–1,500 美元（[GL-42](https://www.sentinelone.com/blog/artex-unmasked-the-rise-of-ai-powered-artex-in-cybercrime-espionage/)）。從收錄案例看，受害者以保有大量個資的企業、金融機構、電商與供應鏈廠商為主（[KR-05](https://www.fsc.go.kr/no010101/88086)、[TW-12](https://www.cna.com.tw/news/afe/202610220434.aspx)、[JP-13](https://gmo-cybersecurity.com/blog/20261019/)、[US-08](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)）。〔分析〕此階段的核心變化不是 TTP（CISA 與 NCSC 都指出 AOF 不改變 TTP 與所利用的弱點：[US-24](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)、[UK-05](https://www.ncsc.gov.uk/sites/default/files/2026-12/Familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks.pdf)），而是「速度、規模與成本」：資安署也指出 AI 降低了找弱點的門檻、壓縮修補時間（[TW-23](https://news.cnyes.com/news/id/6679287)）。
4. **階段四（11/24 起）：制度化回應，且政府機關本身成為目標。** 英國 DWP、加拿大全球事務部在短短數日內相繼被官方稱為 AI 工具輔助的攻擊（[UK-06](https://www.gov.uk/government/news/temporary-disruption-to-some-dwp-online-services)、[CA-03](https://www.reuters.com/5f374b32b07b/world/canada-detects-unauthorized-network-activity-linked-ai-enabled-actors-2026-12-01/)）；多國公告集中發布（[UK-05](https://www.ncsc.gov.uk/sites/default/files/2026-12/Familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks.pdf)、[DE-05](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261126_agentische-KI.html)、[CH-01](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)、[US-24](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)、[AU-04](https://www.cyber.gov.au/advisory/recent-experiences-of-ai-enabled-offensive-security-tools)）；英國 AISI／NCSC 評估前沿模型已能在無預設路徑的受防護網路模擬中自主完成複雜攻擊鏈（[UK-07](https://www.ncsc.gov.uk/sites/default/files/2026-12/A-major-step-change-in-AIs-offensive-cyber-capability-demands-a-response.pdf)）；同時 ARTEX 自身的提示注入 RCE 漏洞被公開（[GL-51](https://github.com/BaaRai/ARTEX/security/advisories/GHSA-9fqx-7xv3-gj58)）。12 月中旬，NemesIIS 漏洞把「制度化」與「同波攻擊」疊在一起：台灣至少 60 個政府網站遭攻擊（[TW-27](https://ai.ltn.com.tw/article/breakingnews/5671744)），美國政府伺服器與日本組織也出現同波案例（[US-28](https://infrawatch.com/blog/artex-us-government-servers-nemesiis)、[JP-24](https://blogs.jpcert.or.jp/ja/2026/12/ai_using_nemesiis.html)），ENISA 與 Europol 隨後以聯合聲明點名這波疫情式攻擊（[EU-04](https://www.enisa.europa.eu/news/joint-statement-on-the-increased-level-of-cyber-threat-activities-across-the-union)）。〔分析〕12 月統計至 12/19 已有 48 件，此階段仍在進行，且 12 月為部分月份，不宜外推全月。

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
| 2026-12* | 8 | 1 | 2 | 1 | · | · | 1 | 1 |

（數字＝該月事件中 `framework` 欄含該框架的件數，含「疑似」標記；同一事件可含多個框架。）

- **早期（1–4 月）用的是一般聊天機器人與生成式內容工具**：OpenAI 查獲的帳號用 ChatGPT 策劃影響力行動與詐騙（[GL-03](https://openai.com/index/disrupting-malicious-ai-uses/)、[JP-03](https://openai.com/index/disrupting-malicious-ai-uses/)），GTIG 觀察到國家級駭客以 Gemini 做偵察與釣魚誘餌（[GL-02](https://cloud.google.com/blog/topics/threat-intelligence/distillation-experimentation-integration-ai-adversarial-use)），此時框架欄位幾乎全空（上表 1–4 月）。
- **5–8 月開始出現「框架＋模型」組合**：HexStrike AI＋Claude（[GL-44](https://cybernews.com/security/claude-ai-exploited-breach-hotel-booking-platforms/)，中）、Hermes＋DeepSeek（[GL-45](https://unit42.paloaltonetworks.com/autonomous-ai-cyber-attack-campaign/)）、OpenClaw／Hermes 代理攻擊台灣政府（[TW-06](https://moda.gov.tw/ACS/press/news/press/20394)）。
- **9–11 月出現多框架並行，ARTEX 與 DeepSeek 最突出**：Strix＋Cairn＋Hermes（[US-06](https://gambit.security/blog-posts/autonomous-ai-agents-online-retailers-25-a-company)）、Codex＋DeepSeek（[GL-14](https://www.greynoise.io/blog/ai-orchestrated-campaign-against-papercut-ng-mf)）、PentAGI 基礎的多代理系統串接 Claude、Grok、Kimi（[LATAM-02](https://www.straiker.ai/blog/inside-carliy0s-how-cybercartel-used-multiple-ai-models-to-attack-latin-american-banks)）、以 44 個代理運作的 CyberStrikeAI（[JP-17](https://www.trendmicro.com/ja_jp/jp-security/26/j/expertview-20261023-01.html)）。就 ARTEX 而言，FBI 稱 DeepSeek Flash 系列「最普遍」（[US-16](https://www.ic3.gov/CSA/2026/261113.pdf)），Check Point 觀察到同樣的結果（[GL-33](https://research.checkpoint.com/2026/hacking-on-autopilot-inside-artex-cybercrime-campaigns/)）；本資料庫 [`models.md`](models.md) 彙整的 15 筆有來源的實戰行動中，DeepSeek 為主力者 12 筆、Claude 與 GLM 各 4 筆；第七版新增的第 15 筆是日本 NemesIIS 案，JPCERT/CC 確認 Strix 使用 DeepSeek V4 Pro（[JP-24](https://blogs.jpcert.or.jp/ja/2026/12/ai_using_nemesiis.html)）。
- **官方開始強調「開放權重／便宜模型」**：NCSC 指出框架結合「cheap, capable open models or illegal API resellers」（[UK-05](https://www.ncsc.gov.uk/sites/default/files/2026-12/Familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks.pdf)），BSI 稱不需前沿模型也能相當自主地攻擊目標（[DE-05](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261126_agentische-KI.html)）。與此對照，英國 AISI／NCSC 的評估稱 2026 年初的最新模型連較簡單的挑戰都無法完成，數月後的世代才能完成含已知漏洞路徑的挑戰，GPT Astra 世代則能在受控模擬中自行找到並執行複雜攻擊路徑，但 NCSC 強調不應解讀為能可靠入侵任何受防護組織（[UK-07](https://www.ncsc.gov.uk/sites/default/files/2026-12/A-major-step-change-in-AIs-offensive-cyber-capability-demands-a-response.pdf)）。〔分析〕本資料庫呈現兩條並行的線：實戰中以開放模型加框架擴散，以及前沿模型能力提升；後者在資料庫中僅有此一件受控評估，不是實戰事件。
- **注意**：模型欄位只在來源明載時填寫；「ARTEX＋GLM 5.2」目前沒有任何來源支持（GLM 5.2 出現在 Cairn 與 Strix，ARTEX 僅見 GLM-5.3 作輔助），詳見 [`models.md`](models.md)。

### 4.3 目標與國家的轉移

| 期間 | 台灣 | 中國 | 日本 | 韓國 | 美國 | 英國 | 全球 | 東亞四地占比 |
|---|---|---|---|---|---|---|---|---|
| 1–4 月 | 5 | 6 | 3 | 0 | 0 | 0 | 4 | 14／25（56%） |
| 5–8 月 | 2 | 0 | 2 | 1 | 4 | 0 | 4 | 5／19（26%） |
| 9 月 | 5 | 3 | 0 | 0 | 2 | 0 | 12 | 8／28（29%） |
| 10 月 | 3 | 1 | 8 | 9 | 4 | 2 | 13 | 21／52（40%） |
| 11 月 | 7 | 6 | 5 | 4 | 14 | 4 | 18 | 22／71（31%） |
| 12 月* | 9 | 1 | 8 | 4 | 6 | 1 | 10 | 22／48（46%） |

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
| 11/30 起：制度化 | 行政院「以 AI 對抗 AI」與檢測（[TW-24](https://www.ey.gov.tw/Page/9277F759E41CCD91/98acc7e5-743a-4756-9bca-c1a1e669b2c7)）、資安院掃描警示（[TW-23](https://news.cnyes.com/news/id/6679287)）、中華電信重訊（[TW-22](https://www.cht.com.tw/zh-tw/home/cht/messages/2026/1130-1730)）；12 月再有金管會金檢與簡訊 OTP 退場（[TW-25](https://news.cnyes.com/news/id/6683014)）、資安院 AI 漏洞挖掘 2,174 個弱點（[TW-26](https://www.ithome.com.tw/news/181277)）、資安署弱點處置期限指引（[TW-30](https://money.udn.com/money/story/7307/9947728)） | 警察廳法人通報窗口（[JP-19](https://www.npa.go.jp/news/release/2026/20261201320.html)）；JPCERT/CC 追蹤 AI 資源濫用與 AOF 基礎設施（[JP-22](https://blogs.jpcert.or.jp/ja/2026/12/ai_resource_hijacking.html)、[JP-23](https://blogs.jpcert.or.jp/ja/2026/12/midterm_report_aof_attacks.html)）、IPA 12 月號（[JP-25](https://www.ipa.go.jp/digital/ai/security/ai-security-bulletin.html)） | KISA AI 代理模擬演練（[KR-15](https://www.etnews.com/20261203000146)）、總統指示（[KR-16](https://www.korea.kr/news/policyNewsView.do?newsId=148977124)）、全政府網安對策（[KR-18](https://www.ytn.co.kr/_ln/0102_202612181508279410)） | CISA（[US-24](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)）、FBI Countershift（[US-23](https://www.aha.org/system/files/media/file/2026/12/fbi-countershift-national-cyber-defence%20and%20resillience-campaign-12-2-2026.pdf)）、FBI PSA（[US-27](https://www.ic3.gov/PSA/2026/PSA261205)）、CISA／NSA 代理式 AI 指引（[GL-53](https://www.cisa.gov/resources-tools/resources/careful-adoption-agentic-ai-services)）、ASD（[AU-04](https://www.cyber.gov.au/advisory/recent-experiences-of-ai-enabled-offensive-security-tools)）、瑞士 NCSC（[CH-01](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)）、CSE 威脅評估（[CA-04](https://www.cbc.ca/news/politics/ai-cyberattacks-report-9.7462628)）、ENISA／Europol（[EU-04](https://www.enisa.europa.eu/news/joint-statement-on-the-increased-level-of-cyber-threat-activities-across-the-union)）、MyCERT（[MY-01](https://mycert.org.my/portal/advisory?id=MA-1517.122026)） |

〔分析〕各國回應的共同方向是「縮小暴露面、補漏洞、管好帳號與 API 授權、保留日誌並偵測機器速度的突發活動」，而不是針對 AI 發展新的防禦哲學：CISA（[US-24](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)）、NCSC（[UK-05](https://www.ncsc.gov.uk/sites/default/files/2026-12/Familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks.pdf)）、資安院（[TW-23](https://news.cnyes.com/news/id/6679287)）的建議高度重疊。較新的元素是「以 AI 對抗 AI」——台灣行政院、資安院與 KISA 都已把 AI 檢測／模擬滲透納入防禦流程（[TW-24](https://www.ey.gov.tw/Page/9277F759E41CCD91/98acc7e5-743a-4756-9bca-c1a1e669b2c7)、[TW-26](https://www.ithome.com.tw/news/181277)、[KR-15](https://www.etnews.com/20261203000146)），資安署並把高風險弱點的處置期限壓到最晚 3 天（[TW-30](https://money.udn.com/money/story/7307/9947728)）。

## 五、限制

1. **蒐集偏誤（最重要）**：9–11 月開始收集，且深度挖掘，1–8 月蒐集比較少。1–8 月 44 件、月均 5.5 件，9–11 月 151 件、月均 50.3 件，兩者的差距**不能**直接解讀為攻擊量的真實倍數。〔分析〕但 FBI、NCSC、瑞士 NCSC、Reuters 等獨立來源也都描述 9–11 月事件量激增（[US-24](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)、[UK-05](https://www.ncsc.gov.uk/sites/default/files/2026-12/Familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks.pdf)、[CH-01](https://www.bacs.admin.ch/en/26-ki-agenten-1-en)、[GL-50](https://www.reuters.com/5f374b32b07b/world/overwhelmed-cyber-firms-turn-away-hack-victims-ai-powered-attacks-surge-2026-11-30/)），因此「9–11 月確有明顯浪潮」的方向判斷有獨立支持；惟 Reuters 的調查亦提醒各家統計不一，Rapid7 稱嚴重事件並未同步增加（[GL-50](https://www.reuters.com/5f374b32b07b/world/overwhelmed-cyber-firms-turn-away-hack-victims-ai-powered-attacks-surge-2026-11-30/)）。
2. **12 月為部分月份**：僅統計至 2026-12-19，共 48 件，仍為部分月份，不能與完整月份直接類比，也不能據此外推全月。
3. **公開揭露日 ≠ 事件發生日**：本資料庫以「公開揭露日」分月。許多事件發生早於揭露，例如資安署稱 AI 代理攻擊政府自 7 月起、11/11 才公開（[TW-14](https://moda.gov.tw/ACS/press/news/press/21422)）、FBI 稱 ARTEX 自 8 月起被惡意使用（[US-16](https://www.ic3.gov/CSA/2026/261113.pdf)）、91APP 事件發生於 10/3–10/14 而公告於 10/22（[TW-12](https://www.cna.com.tw/news/afe/202610220434.aspx)）。部分事件僅知月份（如 2026-02 的警察廳報告）。因此月計數反映的是「被看見的時間」，不是「發生的時間」。
4. **媒體與廠商報告的聚集效應**：單一報告可產生多件事件（例如 OpenAI 2/25 報告、FBI 11/13 FLASH 後的廠商跟進），使當月計數上升；同一攻擊活動被多家廠商重複報導時，資料庫僅在主要事件下併列來源，但仍可能有概念上的重複。
5. **歸因與 AI 參與程度**：「AI 參與」常來自受害方、廠商或匿名消息的推估；「疑似 ARTEX」標記（`ARTEX?`）與低可信度事件（共 4 件）未經官方證實，統計中仍計入，使用時請看各事件的可信度欄。
6. **語言與地區覆蓋**：以中、英、日、韓來源為主；歐洲、非洲、拉丁美洲覆蓋較薄；中國作為受害方的具體個案極少公開（見 README 的限制）。
7. **刻意排除與邊界案例**：沒有公開證據顯示涉及 AI 的外洩不收錄。本資料庫另外查到但未收錄的例子：美國空軍 Cloud One（路透 11/27 報導僅以 AI 作為背景脈絡，未指出本案使用 AI）、美國財政部 FinCEN（官方未證實與 ARTEX 有關）、FBI NCIC 事件（未見與 AI 的連結）。第七版另有幾筆邊界收錄，使用時請看各事件附註：KR-17 是國家 AI 資料中心遭入侵，來源未指出攻擊者使用 AI；GL-60 是 AI 平台漏洞且有限度遭利用，攻擊本身並非 AI 驅動；AU-05、TW-28、DE-06、US-29、GL-58 的「AI／ARTEX」關聯分別來自政府或專家的「認為」、廠商判斷或匿名消息，可信度為中。GL-61 的揭露日取自搜尋索引與公開報導時序，OpenAI 頁面本文未載明發布日。
8. **IoC 去武化**：本文不列出可直接使用的 IP、網域或雜湊。資料庫與 VT 清單中的 IoC 一律去武化（`[.]`、`hxxp`）；請勿整批封鎖，使用前先讀 [`vt-enrichment.md`](vt-enrichment.md) 的限制。第七版僅抽查 GL-54、GL-55、KR-17 的 6 筆去武化 IoC，其餘第七版事件尚未全面納入 IoC 查詢。

