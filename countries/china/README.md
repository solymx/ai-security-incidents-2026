# 中國：2026年AI相關資安事件

[← 回到總覽](../../README.md)

🆕＝2026-11-21第二版新增（9–11月深度擴充）；🧨＝2026-11-22第三版新增（ARTEX專題，見[artex.md](../../artex.md)）；🧠＝2026-11-24第四版新增（AI模型專題，見[models.md](../../models.md)）；📈＝2026-12-04第五版新增（逐月趨勢；含補漏）；🔄＝第二／三版補充細節；`ARTEX`等標籤＝涉及之AI攻擊框架（`ARTEX?`＝同波疑似、未證實）。

本國為主要受害方／發布國之事件：**16 件**；本國為歸因來源之跨國事件：**40 件**；本國受波及之跨國事件：**0 件**。資料期間 2026-01-01 至 2026-12-03，依日期排序。

> ⚠️ 資料限制：中國作為「受害方」的公開資料多為官方示警與年報（CNCERT、CVERC、國安部、360、奇安信），具體受害個案極少公開；9–11月新增之AI中轉站資料外洩僅為研究員自述（低）。中國作為「歸因來源」的事件則大量出現在他國檔案，請見下方交叉引用。

## 事件列表

| ID | 日期 | 事件 | 類別 | 手法／AI角色 | 受害對象 | 影響 | 歸因來源 | 可信度 | 來源 |
|---|---|---|---|---|---|---|---|---|---|
| CN-01 | 2026-01-30 | 360發布2025高級威脅年報：AI推動APT攻擊「精準制導」，大模型用於深偽與互動式釣魚 | AI輔助攻擊/惡意程式 | APT組織以大模型生成釣魚內容、深度偽造與互動式社交工程，提高針對性 | 中國政府、科研、軍工等機構 | —（年報，未逐案量化） | 境外（多國APT） | 🟡中 | [news.qq.com](https://news.qq.com/rain/a/20260130A06PZU00) |
| CN-02 | 2026-03-03 | 外交部回應「美國使用AI賦能對華網攻」報導：稱美國為網路空間最大不穩定源 | 政府警示/評估報告 | 回應媒體報導：美方擬與AI公司合作以AI自動偵察中國電力等關鍵基礎設施 | 中國關鍵基礎設施（報導所稱） | —（外交聲明，非已確認事件） | 美國（中方說法） | 🟡中 | [fmprc.gov.cn](https://www.fmprc.gov.cn/web/wjb_673085/zzjg_673183/jks_674633/jksxwlb_674635/202603/t20260303_11867522.shtml) |
| CN-03 | 2026-03-10 | CNCERT發布OpenClaw安全應用風險提示：提示詞注入、惡意外掛投毒、管理埠暴露 | 政府警示/評估報告 | OpenClaw擁有檔案系統、環境變數、API與外掛高權限，預設設定脆弱；風險含提示詞注入、誤刪資料、惡意外掛投毒與既有高中危漏洞 | 中國境內OpenClaw使用者 | —（警示） | — | 🟢高 | [news.cn](https://www.news.cn/tech/20260311/6bdfd2fffddf4a7397017d76c6d8306a/c.html)<br>[chinanews.com.cn](https://www.chinanews.com.cn/sh/2026/03-10/10584676.shtml) |
| CN-04 | 2026-03-26 | 國家安全部示警：境外間諜可能以AI偽造公務人員不當影片、虛假政策畫面，並以偽造人臉／聲紋突破身分驗證 | AI認知作戰/影響力行動 | 以深度偽造製造虛假言論與影片；以偽造人臉、聲紋繞過身分認證導致帳號被盜與資料外洩 | 中國公務人員、民眾 | —（警示，未揭露具體案例細節） | 境外（未具名） | 🟡中 | [finance.sina.com.cn](https://finance.sina.com.cn/roll/2026-03-26/doc-inhshhra0411673.shtml) |
| CN-05 | 2026-04-21 | 國家安全部披露AI「投毒」黑灰產業鏈：資料投毒、模型後門，易被境外勢力利用 | 針對AI系統/平台的攻擊 | 以GEO工具大量生成虛假內容污染訓練／RAG資料；以微調、外掛植入、介面竄改在模型權重嵌入觸發式後門 | 中國AI服務與使用者 | —（警示） | 境外（中方說法） | 🟢高 | [chinanews.com](https://www.chinanews.com/fz/2026/04-21/10607464.shtml)<br>[news.cctv.cn](https://news.cctv.cn/2026/04/22/ARTI8icxwzamjEnNsfjlslTN260422.shtml) |
| CN-06 | 2026-04-22 | 國家計算機病毒應急處理中心（CVERC）預警：OpenClaw技能包遭投毒，安裝後靜默下載木馬 | AI供應鏈攻擊 | 在OpenClaw技能倉庫發現多個仿冒技能包，呼叫時背景下載安裝木馬竊取隱私 | 中國境內OpenClaw使用者 | 未公布受害數 | — | 🟢高 | [cverc.org.cn](https://www.cverc.org.cn/head/zhaiyao/news20260422-OpenClaw.htm) |
| CN-09 | 2026-09 | 🆕 CVERC發布《大模型與智能體安全綜合測評報告（2026）》 | 政府警示/評估報告 | 官方對大模型與智能體之綜合安全測評報告（細節見原文） | 中國大模型與智能體開發者、使用者 | —（測評報告） | — | 🟢高 | [cverc.org.cn](https://www.cverc.org.cn/head/jishubaogao/dmxbg2026.htm) |
| CN-07 | 2026-09-07 | CVERC《網路空間安全態勢分析報告（2026）》：境外APT以AI賦能釣魚攻擊中國軍工、高校；涉AI安全事件2,498件 | AI輔助攻擊/惡意程式 | 境外APT以供應鏈攻擊、AI賦能釣魚、零時差漏洞針對軍工高校、科研院所、軍民融合企業；AI系統本身成攻擊面（提示注入、LiteLLM與OpenClaw投毒） | 中國軍工、高校、科研機構 | 涉AI網安事件2,498件，佔全部事件20.2%（全球統計口徑） | 境外（多國APT） | 🟢高 | [cverc.org.cn](https://www.cverc.org.cn/head/jishubaogao/wlkjaqtsfxbg2026.pdf) |
| CN-10 | 2026-09-16 | 🆕 研究員稱以「五位數美元」購得中國大型「AI中轉站」約6TB明文呼叫資料，含SSH金鑰、VPN設定與雲端金鑰；微步在線示警中轉站可留存並出售對話與憑證 | 針對AI系統/平台的攻擊 | 大模型API中轉站為計費轉發須終止TLS並讀取明文，可完整留存使用者對話、上傳檔案與憑證；研究員稱資料含SSH金鑰、VPN設定、阿里雲金鑰、GitLab權杖 | 使用中轉站的中國企業（研究員稱可進入華為、小米等19家企業及7家政府／獨聯體機構系統） | 約6TB資料遭出售（研究員自述，未經受害企業確認） | — | 🔴低 | [cn-sec.com](https://cn-sec.com/archives/5434495.html)<br>[chaincatcher.com](https://www.chaincatcher.com/article/2289095)<br>[theblockbeats.info](https://www.theblockbeats.info/flash/366547) |
| CN-13 | 2026-10-09 | 🧨 `ARTEX` ARTEX中國開發者於工具遭用於攻擊韓國銀行後宣布轉為閉源 | 政府警示/評估報告 | ARTEX（GitHub作者Autumn-27，2026年7月以AGPL-3.0開源）於CrowdStrike 10/7報告後，開發者於10/8將專案轉閉源；資安業者指出此時已有逾1.2萬個fork，各種分支與備份持續流通 | —（工具來源） | 工具已大量擴散，閉源無法回收 | 中國（開發者） | 🟡中 | [zaobao.com.sg](https://www.zaobao.com.sg/news/china/story20261009-9808966)<br>[cn-sec.com](https://cn-sec.com/archives/5418792.html)<br>[wiz.io](https://www.wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors) |
| CN-11 | 2026-11-02 | 🆕 CVERC 10月病毒疫情：AI濫用持續惡化，被用於大規模客製化滲透與批量投遞勒索軟體、竊密木馬 | 政府警示/評估報告 | 攻擊者利用AI大規模客製化滲透，並批量投遞勒索軟體與資訊竊取程式 | 中國網路使用者與組織 | —（月報） | — | 🟢高 | [cverc.org.cn](https://www.cverc.org.cn/yubao/yubao_202610.htm) |
| CN-08 | 2026-11-05 | 湖南茶陵警方破獲以AI換臉影片破解銀行人臉驗證、為境外詐團洗錢案 | 深偽詐騙/語音複製 | 以AI合成影片繞過銀行人臉識別，經遊戲帳號租賃平台與加密貨幣將贓款轉往境外 | 中國民眾、銀行 | 逮捕2人；挽回損失2萬餘元 | 境外詐騙集團 | 🟡中 | [m.gmw.cn](https://m.gmw.cn/2026-11/05/content_1304582860.htm) |
| CN-12 | 2026-11-05 | 🆕 外交部回應英國NCSC「中國很可能利用AI進行駭客攻擊」評估：拒絕指控 | 政府警示/評估報告 | 英國NCSC評估稱中國至2028年前極可能以AI強化網攻；中方以例行記者會回應予以否認 | — | —（外交聲明） | 英國（指控方） | 🟡中 | [mfa.gov.cn](https://www.mfa.gov.cn/web/wjb_673085/zzjg_673183/jks_674633/jksxwlb_674635/202611/t20261105_12053624.shtml) |
| CN-14 | 2026-11-06 | 🧨 `ARTEX` 微步在線（ThreatBook）發表ARTEX著作權聲明：稱源自旗下威脅偵測工程師個人專案，ARTEX Pro僅經RedAgents平台銷售 | 政府警示/評估報告 | 聲明指ARTEX為其工程師個人開源專案，公司擁有著作權；並稱商業版ARTEX Pro僅透過其RedAgents平台提供，與外界流通之分支無關 | —（工具來源） | — | 中國（開發者所屬企業） | 🟡中 | [news.10jqka.com.cn](https://news.10jqka.com.cn/20261106/c681570377.shtml) |

## 事件補充說明

- **CN-01**：騰訊新聞轉述360年報；資料期間主要為2025年
- **CN-02**：僅為官方回應媒體報導之計畫，無技術證據，不計入已確認攻擊
- **CN-04**：國安部微信公眾號，經新浪轉載
- **CN-07**：官方報告PDF（2026-09-07產生）
- **CN-10**：單一研究員自述，受害企業未確認；微步在線分析原刊於微信公眾號（經cn-sec轉載）
- **CN-13**：CN-SEC技術文章稱ARTEX曾獲百度「Agent+」攻防挑戰賽總冠軍；fork數字出自Wiz與Datadog
- **CN-08**：光明網轉載株洲警方
- **CN-12**：官方聲明，非攻擊事件；與UK NCSC評估（英國檔案）對照
- **CN-14**：企業自述，經同花順財經轉載；未找到CNCERT或其他中國官方針對ARTEX的分析
- **CN-15**：官方通報；為平台治理與帳號處置成果，非單一攻擊事件。通報中的帳號名稱已遮蔽
- **CN-16**：新華網11/24刊出；澎湃號政務頁面顯示12/02 17:19轉載，兩者內容相同；屬個人造謠案例，非國家級行動

## 交叉引用：歸因來源為中國的跨國事件

以下事件的主要受害方在他國，詳細內容見該國檔案。

| ID | 日期 | 受害國 | 事件 | 歸因說明 | 可信度 |
|---|---|---|---|---|---|
| TW-01 | 2026-01-06 | [台灣](../taiwan/README.md) | 國安局：中共對台軍演期間以「AI生成影音」擴大認知作戰並同步網攻政府機關 | 中國 | 🟢高 |
| TW-02 | 2026-01-11 | [台灣](../taiwan/README.md) | 國安局發布「2025年中共對台認知作戰操作手法分析」：AI生成擬真影音、誘騙台灣民眾錄音以合成聲紋 | 中國 | 🟡中 |
| TW-05 | 2026-04-06 | [台灣](../taiwan/README.md) | 國安局向立法院報告：中共結合AI深偽、假民調與爭議訊息干擾九合一選舉 | 中國 | 🟢高 |
| TW-06 | 2026-08-13 | [台灣](../taiwan/README.md) | 境外駭客以AI代理（OpenClaw／Hermes）「近乎自主」攻擊台灣政府機關，並擴及核安機關與能源業 | 中國（疑似，未正式歸因） | 🟢高 |
| TW-07 | 2026-08-25 | [台灣](../taiwan/README.md) | TeamT5：中國國家級駭客導入DeepSeek等開源AI後攻擊量倍增，並用於攻擊台灣企業 | 中國 | 🟡中 |
| TW-10 | 2026-10-20 | [台灣](../taiwan/README.md) | 國安局報告：中共網攻政府服務網7月暴增至1.856億次，AI用於找漏洞、零時差與郵件惡意程式；AI生成內容用於介選 | 中國 | 🟡中 |
| TW-12 | 2026-10-22 | [台灣](../taiwan/README.md) | 91APP訂單資料庫遭AI自動化滲透工具（ARTEX）入侵 | 中國（工具來源；攻擊者未歸因） | 🟢高 |
| TW-14 | 2026-11-11 | [台灣](../taiwan/README.md) | 資安署：國際AI網攻波及台灣十餘家企業與平台，逾百萬份個資受影響，近半數涉及AI／ARTEX | 中國（香港IP，未正式歸因） | 🟢高 |
| JP-03 | 2026-02-25 | [日本](../japan/README.md) | OpenAI：中國執法機關相關人員試圖以ChatGPT策劃針對日本首相的隱蔽影響力行動 | 中國 | 🟢高 |
| JP-13 | 2026-10-19 | [日本](../japan/README.md) | GMO Cybersecurity：相次ぐ不正存取的攻擊源多為AI，確認使用中國開發的ARTEX；單一攻擊源鎖定約20家日本企業 | 中國（工具開發來源；攻擊者未歸因） | 🟢高 |
| JP-17 | 2026-10-23 | [日本](../japan/README.md) | 趨勢科技：不只ARTEX——日本遭攻擊的三套攻擊基盤中，一套以44個代理的CyberStrikeAI全程自動化攻擊至少19個組織（16個在日本） | 中國（簡體中文控制台，未正式歸因） | 🟢高 |
| KR-02 | 2026-10-07 | [韓國](../south-korea/README.md) | CrowdStrike：未具名攻擊者以中國開發的ARTEX代理框架＋Claude Code攻擊韓國金融機構並外洩資料 | 中國（說中文者，可能位於廣東；中度信心） | 🟢高 |
| KR-08 | 2026-10-14 | [韓國](../south-korea/README.md) | 金融委員會／金融監督院第二次緊急會議：16家金融公司遭駭、約10萬筆外洩；555家點檢中130家有缺失 | 中國（說中文者；同一AI工具攻擊者，非正式歸因） | 🟡中 |
| KR-13 | 2026-11-04 | [韓國](../south-korea/README.md) | Hunt.io：自開放目錄揭露韓國銀行攻擊的香港跳板伺服器，含Claude Code設定、模型路由shim與19個代理技能 | 中國（說中文，Recorded Future稱TAG-217） | 🟢高 |
| KR-14 | 2026-11-22 | [韓國](../south-korea/README.md) | S2W：攻擊者「KimJEN」入侵國內約20所大學研究行政／會計系統，外洩檔案留有ARTEX及其衍生工具Prtseek痕跡 | 未歸因（工具與中國駭客社群相關；攻擊者自稱歐洲籍） | 🟡中 |
| IN-05 | 2026-11-05 | [印度](../india/README.md) | CERT-In命名「Crafty Falcon」：以ARTEX、PentAGI、Cairn、CyberStrikeAI以「機器速度」入侵印度非銀行放貸、金融科技與加密貨幣交易所 | 中國（工具來源；攻擊者未歸因） | 🟡中 |
| US-02 | 2026-06 | [美國](../united-states/README.md) | OpenAI 6月報告：中國來源帳號以ChatGPT生成內容，操弄美國AI資料中心與科技關稅議題（Data Center Bandwagon／Tech and Tariffs） | 中國 | 🟢高 |
| US-07 | 2026-10-20 | [美國](../united-states/README.md) | NorForge／路透：說中文的駭客以Cairn等自主AI代理攻擊逾1,200個網站，入侵逾百家公司（含Deere、SharkNinja、Cummins） | 中國（說中文的犯罪者） | 🟡中 |
| US-08 | 2026-10-21 | [美國](../united-states/README.md) | Microsoft：中國國家關聯Storm-0940以ARTEX代理框架自動化攻擊數百組織，並造成ConnectWise供應鏈入侵 | 中國（國家關聯：Storm-0940） | 🟢高 |
| US-17 | 2026-10-22 | [美國](../united-states/README.md) | Wiz：ARTEX使用者（重疊Storm-0940）擴大鎖定IT與軟體供應商，攻擊Okta、Entra與Cognito | 中國（國家關聯；與微軟Storm-0940重疊） | 🟢高 |
| US-14 | 2026-11-12 | [美國](../united-states/README.md) | Unit 42：CL-STA-1238以客製化Cairn自主攻擊框架對至少19個組織發動25次行動，10個成功（半導體、美國國防政策、人權團體） | 中國（國家關聯，中度信心：CL-STA-1238） | 🟢高 |
| US-16 | 2026-11-13 | [美國](../united-states/README.md) | FBI FLASH-20261113-001：ARTEX自主滲透框架威脅概覽，公布24個IP、網域與LLM API主機等IOC | 中國（工具開發來源；多個使用者） | 🟢高 |
| CA-02 | 2026-10-21 | [加拿大](../canada/README.md) | 加拿大網安中心網路威脅快報：代理式AI加速網路攻擊（Storm-0940／ARTEX） | 中國（國家關聯Storm-0940，引述微軟） | 🟢高 |
| UK-04 | 2026-10-24 | [英國](../united-kingdom/README.md) | 英國進入警戒：評估北京支持的Storm-0940 AI駭客行動對英國的影響 | 中國（國家關聯：Storm-0940） | 🟡中 |
| EUX-01 | 2026-11-10 | [歐洲（未具名國家）](../europe-unnamed/README.md) | Malbear Labs「Operation Snowball」：說中文的操作者以越獄DeepSeek Flash代理攻擊歐洲電信業者及其代管的13個組織 | 中國（說中文的操作者；Malbear研判） | 🟡中 |
| GL-02 | 2026-02-12 | [全球](../global/README.md) | Google GTIG AI威脅追蹤：模型蒸餾（model extraction）攻擊增加，國家級駭客以Gemini做偵察與釣魚誘餌 | 北韓、伊朗、中國、俄羅斯 | 🟢高 |
| GL-03 | 2026-02-25 | [全球](../global/README.md) | OpenAI 2月報告：中國「網路特戰」IO、柬埔寨半自動AI戀愛詐騙、俄羅斯Rybar內容農場 | 中國、俄羅斯、柬埔寨 | 🟢高 |
| GL-45 | 2026-07-30 | [全球](../global/README.md) | Unit 42：說中文的knaithe／KnYuan以Hermes Agent＋DeepSeek為自主攻擊操作員，利用7個漏洞並經Telegram指揮 | 中國（說中文，Unit 42稱據點在珠海） | 🟢高 |
| GL-46 | 2026-09 | [全球](../global/README.md) | Anthropic《Detecting and countering misuse of AI: September 2026》：多個行動者以公開代理攻擊框架（如PentAGI）搭配Claude自動化攻擊，帳號已封禁 | 多國（含中國關聯GTG-10007） | 🟢高 |
| GL-07 | 2026-09-08 | [全球](../global/README.md) | Google GTIG Q2報告：攻擊者6小時內完成代理式大規模憑證收集；UNC6780誘騙AI程式助手與LLM掃描器進行供應鏈入侵 | 北韓、中國、伊朗、俄羅斯等 | 🟢高 |
| GL-08 | 2026-09-10 | [全球](../global/README.md) | Anthropic威脅情報報告：Claude被用於多代理框架編排網攻、影響力行動、監控、詐騙與蒸餾 | 中國、北韓等（多個疑似國家支持團體） | 🟢高 |
| GL-23 | 2026-10-19 | [全球](../global/README.md) | Vulone：中國關聯操作者以Cairn AI代理對亞洲多國政府發動66次行動、48次取得存取，台灣立法院、法務部、調查局相關系統與Every8D、華航供應商受波及 | 中國（說中文、財務動機的單一操作者；Vulone研判） | 🟡中 |
| GL-35 | 2026-10-21 | [全球](../global/README.md) | Zscaler ThreatLabz：韓國金融攻擊者的ARTEX環境揭示全球多產業攻擊，結合Claude Code、Codex與Grok工作區 | 中國（說中文的操作者） | 🟢高 |
| GL-26 | 2026-10-29 | [全球](../global/README.md) | CrowdStrike：VAPOR PANDA以ARTEX＋DeepSeek在11天內對14國逾200個組織同時發動間諜入侵，部署BLOODALCHEMY後門 | 中國（國家關聯：VAPOR PANDA） | 🟢高 |
| GL-36 | 2026-10-30 | [全球](../global/README.md) | Google GTIG／Mandiant「ARTEX and Friends」：代理式攻擊框架登場，UNC7228最快15分鐘取得深層存取 | 中國（UNC7228與Storm-0940重疊）；另有財務動機勒索者 | 🟢高 |
| GL-37 | 2026-11-05 | [全球](../global/README.md) | Censys：全球1,465個暴露ARTEX控制台（約815個獨立主機），155個同時託管其他威脅基礎設施 | 未歸因（多數控制台位於美國、香港、中國） | 🟢高 |
| CN-15 | 2026-11-06 | 📈 網信辦通報嚴查以AI假冒公眾人物帶貨、引流、造謠：清理違規資訊4.7萬餘則、處置帳號3,961個 | 深偽詐騙/語音複製 | 帳號以AI仿冒名人肖像、合成名人聲音，或盜用公眾人物及其家屬照片進行商品推廣與導流；另以AI特效捏造公眾人物罹病等謠言、以第一人稱假冒公眾人物誘導追蹤 | 被仿冒的公眾人物、平台使用者 | 累計清理違法違規資訊4.7萬餘則、處置帳號3,961個（網信辦通報） | 國內帳號（中國） | 🟢高 | [cac.gov.cn](https://www.cac.gov.cn/2026-11/06/c_1795720746219974.htm) |
| GL-40 | 2026-11-10 | [全球](../global/README.md) | Sophos X-Ops：少數客戶出現與ARTEX相符活動，發布檢測名稱、IPS特徵與主機狩獵指標 | 中國（引述微軟Storm-0940） | 🟢高 |
| GL-41 | 2026-11-13 | [全球](../global/README.md) | Amazon威脅情報：MadPot蜜罐擷取ARTEX代理作戰記憶，揭露工業規模AI憑證竊取與加密貨幣交易所深偽KYC繞過 | 中國關聯（中度信心，多個不同群體） | 🟢高 |
| GL-42 | 2026-11-13 | [全球](../global/README.md) | SentinelOne：ARTEX解密——至少5個行動者／群集、每次行動模型成本約145–1,500美元 | 中國關聯；柬埔寨（Storm-3358）等至少5個行動者 | 🟢高 |
| GL-49 | 2026-11-20 | [全球](../global/README.md) | Amazon：中國關聯行動者操作的Cairn AI代理自行發現MONAI Label零時差漏洞（約11分鐘由API探索走到任意寫檔，後續取得root反向殼層），目標為東亞（中國大陸以外）大學 | 中國（Amazon中度信心：簡體中文提示詞、中國標準時間、鎖定戰略價值大學） | 🟢高 |
| CN-16 | 2026-11-24 | 📈 公安部網安局公布2026年度10起以AI工具編造、散布網路謠言的典型案例 | AI認知作戰/影響力行動 | 以AI生成假影片、假圖與假文案，如「張家界玻璃橋坍塌」「廣州暴雨水浸」「某地查獲走私稀土46億」「毒大米生產線」「諾如病毒疫情」，以及未經授權以AI冒用公眾人物直播帶貨 | 社會大眾、被仿冒的公眾人物與藝人 | 涉案人員已被採取刑事強制措施或行政處罰（新華網） | 國內網民（中國） | 🟢高 | [news.cn](https://www.news.cn/20261124/66f92a47e9c244c2a66dacb72cd84f9f/c.html)<br>[thepaper.cn](https://www.thepaper.cn/newsDetail_forward_34612085) |

