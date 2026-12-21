# 2026 AI 資安事件 × VirusTotal 佐證與 IoC 擴充

[← 回到總覽](README.md)｜[ARTEX 專題](artex.md)｜[逐月趨勢](monthly-trends.md)｜IoC 資料：[`data/vt-iocs.csv`](data/vt-iocs.csv)

> 🔎 **第六版新增（2026-12-04）**｜VT 查詢時間：2026-12-04 09:40–09:58（台北時間，UTC+8）｜資料來源：VirusTotal API v3（僅 GET；未下載樣本、未掃描、未提交）
>
> 本檔把 VirusTotal（VT）上與本資料庫事件相關的 collection、IoC 與時間資料整理成**第三方佐證**，並提供 `data/vt-iocs.csv`。VT 的 collection 與留言是第三方內容，VT 並未背書；**事件本身的事實以各事件的一手來源為準（見 `sources.md`）**。標記：**【VT 事實】**＝VT 回傳的欄位／collection 內容；**【推論】**＝整理者依事實所做的判讀，請自行再查證。所有 IoC 皆已去武化（`[.]`、`hxxp`）。

## 0. 先讀：使用限制（重要）

1. **GameHook 雜湊不是惡意樣本**：`49fe70419f…`（sha256 `49fe70419fd19b81ca8d730a6ef7c1ec71b681d60b390761070d42686c7d2068`，GL-26）在 VT 僅 **1/74** 偵測（僅 ClamAV）、**有有效數位簽章**（簽署者資訊顯示 iTop Screen Recorder／ORANGE VIEW LIMITED），並曾以 `GameHook.exe`／`GameHook64.exe` 名稱出現。【推論】這是**疑似被 DLL 側載利用的合法簽章程式**；請勿單靠此雜湊封鎖。已在 CSV 以 `suspected_legit_sideload` 標記。
2. **同一份清單不等於多個來源**：CRAFTY FALCON、UAT-9921、UAT-10147 三個 threat-actor collection 的成員**完全相同（117 筆）**；我另核對到 Crowdsourced 的「Autonomous and Agentic AI Offensive Frameworks IOCs」成員也完全相同（共四個，已用成員集合比對）。這四者只算**一個**來源，不可當作獨立佐證。另 UAT-9921 的別名含「VoidLink Operator」、建立日為 2026-02-13，早於 ARTEX 公開（2026-07），卻與其他三者成員相同——【推論】收錄關係不明，該 collection 與事件的對應僅供線索。CSV 以 `shared_117_list` 標記這些 IoC。
3. **日期衝突，未確認**：GTIG 的 ARTEX 活動 collection 標註「首次活動 2024-12-30（confidence: unconfirmed）」，與本 repo 記載的 ARTEX 首次提交 **2026-07-26** 衝突。本檔視為**未確認、不採用**；repo 的日期**不更動**（見 §5、§8.3）。
4. **對應與演進皆為推論**：事件 ↔ collection 的對應是以標題／關鍵字所做，可能有誤；§8 的演進階段是依 repo 事件與 VT 時間資料歸納的假說。**取樣偏誤**：本資料庫 243 件中 151 件（約 72%）落在 9–11 月（蒐集深度不均，見 [`monthly-trends.md`](monthly-trends.md) 的限制），VT 補件又是以 ARTEX、Cairn 等關鍵字搜出，因此任何「時間趨勢」都可能反映蒐集與搜尋方式，而非攻擊量本身。
5. **IoC 不要整批封鎖**：collection 成員可能含歷史基礎設施或誤收；雲端／CDN 共用 IP 有誤傷風險；ARTEX 相關 IP 輪替很快，VT「最後分析」為近日不代表目前仍被攻擊者使用。使用前請對照自家日誌與時間範圍。

## 0.1 本版數字

- 事件：**243 件**；本檔 §4 逐事件整理 **40 件**（有可查 IoC 或 VT 關聯 collection）；其中 **30 件有 VT 關聯 collection**（VT 側有第三方彙整，但對應為關鍵字推論，且部分 collection 為共用清單，見 §0）、另 **10 件僅 repo IoC 已在 VT 查得**（無關聯 collection）；其餘 139 件（快照內）多屬認知作戰、深偽詐騙、政府警示類，原文未公布技術指標；第五版新增的 **26 件尚未查 VT**；第六版新增 2 件（GL-52、US-26）以一手來源查證，IoC 尚未納入 CSV。
- `data/vt-iocs.csv`：**2761 筆**（repo 內事件 IoC **98** 筆＋VT collection 樞紐擴充 **2663** 筆）；其中**有旗標 866 筆**（`low_detection`、`no_detection`、`shared_117_list`、`shared_infra`、`legit_service_host`、`no_vt_record`、`suspected_legit_sideload`）；**移除 166 筆**（VT 0 偵測的網域／URL，列於 [`data/vt-iocs-excluded.csv`](data/vt-iocs-excluded.csv)；原樞紐清單 2,829 筆，其中 2 筆雜湊在原清單被截斷但來源 JSON 完整，已修復保留）。
- 抽查：全部 146 個 collection 連結以 API 逐一確認可解析（200）；隨機抽 10 筆 IoC 與 API 即時回傳比對，偵測數一致；URL 型 IoC 的 VT 連結 108/108 與原清單相符；§4 的事件標題已與 repo 現況對照。

## 1. 範圍與方法

- 從 repo 的 `sep-nov-2026.md`、`artex.md`（以及 `countries/*`、`models.md` 中出現的 IoC）抽出 **92 筆** IoC：IP 81（含 2 個 IPv6）、網域 8、SHA256 3；全數逐筆查 VT（報告、留言前 10 則、IP 的 communicating files、網域的 resolutions）。VT 回應 200 的有 92 筆；查無（404）：0 筆。
- 刻意略過：4 個合法 LLM API 主機（api.anthropic[.]com、api.deepseek[.]com、open.bigmodel[.]cn、api.x[.]ai）— 合法服務，查偵測率沒有意義；以及 JA4 指紋、User-Agent、Docker 映像、主機特徵（VT 不是這類指標的索引）。
- 再用 VT Intelligence 搜尋 collection（威脅行為者、活動、工具、報導）做**樞紐擴充**：共讀取 156 個 AI 攻擊相關 collection 及其成員（IP／網域／檔案／URL），並對 **2,829 筆 repo 以外的新 IoC** 逐筆取得 VT 報告；過濾與旗標規則見 §0.1 與 [`data/vt-iocs.csv`](data/vt-iocs.csv)。
- **查詢範圍是第四版（2026-11-24）的 179 件事件快照**；第五版新增的 26 件未查 VT。

## 2. VT 帳號權限【VT 事實】

- 查詢使用企業等級（付費）VT 帳號，具 Intelligence 搜尋、collections、threat-actors 等權限；未建立任何 Livehunt／Retrohunt 規則，未寫入 VT。VT 的 `threat_actor` 實體搜尋已停用，改用 `entity:collection collection_type:threat-actor`。

## 3. 重點發現

### 3.1 【VT 事實】

- repo 的 92 筆 IoC 中，偵測數分佈（惡意引擎數）：0 筆 4、1–4 筆 18、5–9 筆 28、≥10 筆 42（單位：IoC 數；VT 約 92 個引擎）。
- **83/92** 筆 repo IoC 同時出現在至少一個 VT collection（威脅行為者／活動／報導），例如 GTIG 的 ARTEX 活動集合、Storm-0940／Storm-3358／Vapor Panda 行為者集合、「Autonomous and Agentic AI Offensive Frameworks IOCs」精選集（117 筆 IoC，標籤含 artex、cairn、cyberstrikeai、pentagi、hexstrike、antifox、hermesagent、voidlink、jadepuffer）。這是對 repo IoC 的**獨立佐證**，但注意下方 3.2 的共用清單問題。
- VT 上有多個名稱直接寫出工具的 collection（software-toolkit）：ARTEX、AntiFox（描述：「由 ARTEX 分支出來的開源 AI 滲透平台」）、CAIRN、Strix、HEXSTRIKE、PENTAGI、HERMESAGENT、Shannon；這些 toolkit collection 本身沒有 IoC（0 筆），只有描述。
- 社群 bot 在 VT 留言中以 `<工具名> Found C2: <ip:port> … #c2 #<工具>` 格式標註 C2：已見 **ARTEX（埠 8787、18443、80）、CyberStrikeAI（8080、48080）、Cairn（8000）** 三類，對應多個 repo IP（見各事件表）。這顯示 ARTEX 預設控制台常在 8787 埠、Cairn 常在 8000 埠、CyberStrikeAI 常在 8080 埠【推論：來自留言 bot 的標註，需用你自己的日誌佐證】。
- 三個 VAPOR PANDA（CrowdStrike）SHA256 中：`3fb5a9fb…`（graphics-hook-filter64.dll）52/73、`364251838e…`（graphics-hook_config.bin）32/75 被標為 shellcoderunner/malgent 類木馬；但 `49fe70419f…`（偽裝 svchost.exe 的 GameHook）只有 **1/74**（僅 ClamAV），且 VT 顯示為**有數位簽章**（iTop Screen Recorder／ORANGE VIEW LIMITED）、曾以 GameHook.exe／GameHook64.exe 名稱出現。【推論】**疑似被側載利用的合法簽章程式，非惡意樣本**；**不要單靠此雜湊封鎖**，應搭配同目錄的惡意 DLL／行為偵測。
- 網域 `nginxmysql[.]com`（VT 建立日 2026-10-20）、`sqlserver-sqlite[.]com`（2026-09-10）、`www[.]ddduuuppp[.]com`（2026-03-02）皆被 VT 多家引擎標為惡意／C2；留言中 ThreatFox（abuse.ch）也已收錄為 BloodAlchemy 的 botnet_cc（信心 100%，2026-11-17）。
- `llm.chudian[.]site`（GL-48 引用的中國商用 AI 閘道）與 `code.newcli[.]com`（GL-45 引用的 Codex 代理）VT 偵測皆為 **0/92**。【推論】這類 LLM 轉售／中轉站網域不一定被封鎖清單收錄，單靠 VT 偵測率無法找出；`xcai[.]pro` 則有 19 家引擎標惡意。

### 3.2 【推論／警示】

- **共用清單 ≠ 獨立佐證**：CRAFTY FALCON、UAT-9921、UAT-10147 三者成員**完全相同（117 筆）**，另一個 Crowdsourced collection「Autonomous and Agentic AI Offensive Frameworks IOCs」成員亦相同（共四個，以成員集合比對確認）；JadePuffer（138 筆）與 Storm-0940（291 筆）都是它的超集——這是同一份清單被掛在不同行為者名下，而 CrowdStrike 又特別聲明 Vapor Panda 與 Storm-0940 是不同活動。因此「某 IoC 出現在 N 個 collection」不代表 N 個來源各自確認，**這四個只算一個來源**。判斷獨立性要看 collection 的 `origin`（Google Threat Intelligence／Partner／Crowdsourced）。UAT-9921 的別名為「VoidLink Operator」、建立日 2026-02-13，早於 ARTEX 公開，與其成員相同這件事本身可疑，僅供線索。
- ARTEX 相關 IP 多為雲端／VPS／代理（RouterHosting、Datacamp、Yancy、NetLab Global、Cloudflare 前端等），**輪替快**（Crafty Falcon collection 描述即稱「數小時到數天輪替 C2」）。VT 上「最後分析」都是近日，但**這不代表目前仍由攻擊者使用**。Amazon 清單中的 104.28.x.x 屬 Cloudflare，直接封鎖會有誤傷風險。
- ThreatCluster 等第三方留言的「關聯活動」標題有時與該 IoC 沒有明確關係（例如 202[.]61[.]139[.]15 被標到 Uber 資料外洩報導、Cairn 事件 IP 被標到無關報導），只能當線索，不能當歸因證據；**Collection 名稱與事件的對應是依標題／關鍵字做的推論，請抽查。**
- 有 11 個 IoC 的 VT 惡意偵測數 ≤3（含 0/92 的 2 個 IPv6、llm.chudian[.]site、code.newcli[.]com 等），僅靠 VT 偵測無法佐證；它們的可信度主要來自原廠商報告。這不代表它們無害。

## 4. 逐事件整理（有可查 IoC 或 VT 關聯 collection 的事件）

**對應與計數說明**：事件 ↔ collection 的對應為標題／關鍵字推論；「repo 尚未收錄的 IoC」之件數為過濾前的 collection 成員數，`data/vt-iocs.csv` 已移除 VT 0 偵測的網域／URL 並加上旗標，故筆數較少。

欄位說明：「國別／來源」是 repo 的歸因欄位（非 VT 判定）；AI 工具取自 repo `framework`／`models` 欄位。

### GL-01｜2026-02-01｜ClawHavoc：OpenClaw技能市集ClawHub遭大規模投毒，數百個惡意技能散布Atomic macOS Stealer

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：未歸因；受害國：全球；AI 工具：（repo 未標框架；標題／手法提及：OpenClaw）；模型：—；可信度：高
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [OpenClaw’s Skill Marketplace and the Emerging AI Supply Chain Threat](https://www.virustotal.com/gui/collection/report--6abf07f68b3df4988175631521ba88df3683f494c1f5bee7aef29b97a1b81e6c)｜report｜Crowdsourced｜建立 2026-06-23｜IoC 20（檔案 6、網域 6、IP 2、URL 6）
  - [Malicious OpenClaw Skills Used to Distribute Atomic MacOS Stealer](https://www.virustotal.com/gui/collection/report--2fbeb7adba397e7c1a60c4e6bbbed84474dedbe0cf8bfafca674b41afa4a9a38)｜report｜Crowdsourced｜建立 2026-02-23｜IoC 8（檔案 0、網域 3、IP 1、URL 4）
  - [OpenClaw's Top Skill is a Malware that Stole SSH Keys and Opened Reverse Shells in 1,184 Packages](https://www.virustotal.com/gui/collection/report--586ac7c83e0fd4d4cf308ee7d3b2f381d3a514cc06ff6abe8b7a384a640ebfeb)｜report｜Crowdsourced｜建立 2026-02-20｜IoC 3（檔案 0、網域 1、IP 1、URL 1）
  - [New Large-Scale OpenClaw Malware Campaign Spreading on ClawHub ｜ OpenGuardrails Blog](https://www.virustotal.com/gui/collection/report--8df33181e37d512c8d1c5c1c2e74f1483ae703ae8268978bb8607244234cbe6d)｜report｜Crowdsourced｜建立 2026-02-24｜IoC 2（檔案 0、網域 0、IP 1、URL 1）
  - [Malicious OpenClaw Tactics Deceive Users into Manual Password Entry for AMOS Infection](https://www.virustotal.com/gui/collection/report--7733c0200ef6deac4454b2687a073584764d48e6dde76a5cdd790b0142114d3b)｜report｜Crowdsourced｜建立 2026-02-24｜IoC 1（檔案 0、網域 1、IP 0、URL 0）
  - [The Control-Plane Collapse, Contextual Trust Exploitation, and Architectural Remediation Requirements of the OpenClaw AI Agent Framework](https://www.virustotal.com/gui/collection/report--2cfcb85c1542fe26691fea847b350fd3584e879b6169081d44886888d2827d18)｜report｜Crowdsourced｜建立 2026-06-13｜IoC 1（檔案 0、網域 1、IP 0、URL 0）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 2、網域 9、檔案 6、URL 11（其中 VT 惡意偵測≥10 的：IP 1、網域 7、檔案 5、URL 8）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`91[.]92[.]242[.]30`（18/92）、`install[.]app-distribution[.]net`（16/92）、`socifiapp[.]com`（15/92）、`laosji[.]net`（15/92）、`download[.]setup-service[.]com`（15/92）、`openclawcli[.]vercel[.]app`（13/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### IN-01｜2026-03-05｜Bitdefender：APT36以AI大量產製「Vibeware」，以Crystal、Zig、Nim等冷門語言惡意程式攻擊印度政府

- 【repo】[印度國別頁](countries/india/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：巴基斯坦（APT36／Transparent Tribe）；受害國：印度；AI 工具：（repo 未標框架；標題／手法提及：Vibeware）；模型：—；可信度：高
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [APT36 Vibeware Threat Assessment and Strategic Security Advisory](https://www.virustotal.com/gui/collection/3c82546465ed0489d064c2f8d3cbf1faf74d259ec4f38dfac55cb854c9a29782)｜collection｜Crowdsourced｜建立 2026-03-07｜IoC 44（檔案 24、網域 5、IP 15、URL 0）
  - [APT36: A Nightmare of Vibeware](https://www.virustotal.com/gui/collection/report--bf30c025ce585a744127f03afb930c0e782f08917634293332a39fa23f789562)｜report｜Crowdsourced｜建立 2026-03-05｜IoC 8（檔案 3、網域 4、IP 1、URL 0）
  - [APT36: A Nightmare of Vibeware](https://www.virustotal.com/gui/collection/report--2815a51c212eda15297bae91ee70230fdedb68057f3d05506e3d8fc0035742fd)｜report｜Crowdsourced｜建立 2026-03-05｜IoC 8（檔案 3、網域 4、IP 1、URL 0）
  - [Transparent Tribe’s ‘Vibeware’ Move Points to AI-Made Malware at Scale](https://www.virustotal.com/gui/collection/report--8acde388db274e4c37e7e5e28f21faaf67b22d81f2409ca9617fda04023b1e78)｜report｜Crowdsourced｜建立 2026-03-09｜IoC 1（檔案 0、網域 1、IP 0、URL 0）
  - [Transparent Tribe’s ‘Vibeware’ Shift Signals Rise of AI-Generated Malware at Industrial Scale](https://www.virustotal.com/gui/collection/report--79c5b9d60b6feb46d7335a7db5910370068c823f5546961cc27a5ed6fc23230a)｜report｜Crowdsourced｜建立 2026-03-09｜IoC 1（檔案 0、網域 1、IP 0、URL 0）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 16、網域 10、檔案 27、URL 0（其中 VT 惡意偵測≥10 的：IP 9、網域 3、檔案 24、URL 0）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`186[.]75[.]241[.]230`（16/92）、`144[.]139[.]247[.]220`（15/92）、`80[.]11[.]163[.]139`（14/92）、`87[.]236[.]176[.]87`（13/92）、`181[.]143[.]194[.]138`（13/92）、`nationaldefensecollege[.]com`（13/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### GL-06｜2026-07-02｜Sysdig：首例有紀錄的端到端「代理式勒索軟體」JADEPUFFER

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：未歸因；受害國：全球；AI 工具：（repo 未標框架；標題／手法提及：JADEPUFFER）；模型：—；可信度：高
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [JadePuffer](https://www.virustotal.com/gui/collection/threat-actor--3ba33e02-c485-40dd-b9af-c4f9a7c46fd5)｜threat-actor｜Partner｜建立 2026-07-28｜IoC 138（檔案 43、網域 23、IP 68、URL 4）
    - 描述（中文摘要）：代理式（agentic）威脅行為者，執行「完全自主」的勒索軟體行動，用 LLM 自動化從初始入侵到資料破壞的整條攻擊鏈：利用 Langflow CVE-2025-3248 入侵、以預設密碼攻陷 MinIO、操作 MySQL 提權，最後加密 1,300 多筆 Nacos 設定紀錄且金鑰遺失、資料無法復原（別名 Storm-3168／JADEPUFFER）。
  - [JADEPUFFER evolves: The agentic threat actor deploys ransomware built to destroy AI models ｜ Sysdig](https://www.virustotal.com/gui/collection/report--9e6e0f29215bca8872360d0a4b26d85e58afd0ac86941ff73fa44adaf66e05f1)｜report｜Crowdsourced｜建立 2026-07-20｜IoC 12（檔案 3、網域 0、IP 2、URL 7）
  - [Storm-3168: Agentic-driven cloud attacks using compromised service principals ｜ Microsoft Security Blog](https://www.virustotal.com/gui/collection/report--8f643c181c35ef106a72c695ac685305654156d23dbb8f5fe5f56d63b7440141)｜report｜Crowdsourced｜建立 2026-09-26｜IoC 3（檔案 0、網域 0、IP 3、URL 0）
  - [Storm-3168, Linked to JADEPUFFER, Abused Stolen Azure Identities](https://www.virustotal.com/gui/collection/report--e34bf1c55b84cbbca676540ca1abfee9386536644bcc9ad30da6e0f472c62c0b)｜report｜Crowdsourced｜建立 2026-09-28｜IoC 3（檔案 0、網域 0、IP 3、URL 0）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 51、網域 18、檔案 44、URL 10（其中 VT 惡意偵測≥10 的：IP 19、網域 7、檔案 27、URL 6）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`45[.]87[.]53[.]6`（21/92）、`di-il[.]com`（18/92）、`emballeplus[.]com`（17/92）、`45[.]87[.]53[.]10`（15/92）、`199[.]19[.]77[.]84`（15/92）、`direct[.]xcai[.]pro`（15/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### GL-45｜2026-07-30｜Unit 42：說中文的knaithe／KnYuan以Hermes Agent＋DeepSeek為自主攻擊操作員，利用7個漏洞並經Telegram指揮

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：中國（說中文，Unit 42稱據點在珠海）；受害國：全球；AI 工具：Hermes；模型：DeepSeek（主力）、GPT-5.4（Codex，少量）、Claude Opus（Claude Code，僅測試）、Qwen／GLM-5／Kimi／MiniMax（Qwen Code設定）；可信度：高
- 【VT 事實】repo 列出之 IoC 1 筆已查：

| IoC（去武化） | 類型 | VT 惡意/總引擎 | 時間(UTC+8) | 國別／ASN／檔名 | 社群標註與 tag（第三方，未經本人驗證） | VT |
|---|---|---|---|---|---|---|
| `code[.]newcli[.]com` | domain | **0**/92（可疑 1） | 網域建立 2025-06-26；最後分析 2026-12-04 |  | — | [VT](https://www.virustotal.com/gui/domain/code.newcli.com) |

- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [Chinese-Speaking Threat Actor Harnesses AI Models for Autonomous Cyberattacks](https://www.virustotal.com/gui/collection/report--bf8d747b9facafcdd0c5ecbcb1eedce6109efbc2b5325f861c7d298979a26f4d)｜report｜Crowdsourced｜建立 2026-07-30｜IoC 1（檔案 0、網域 1、IP 0、URL 0）
  - [DeepSeek Ran Autonomous Cyberattacks That Claude and OpenAI Safety Controls Blocked](https://www.virustotal.com/gui/collection/report--c3f397e23855c3e3a7c6c2a6c6353f66aead3756bb001acd3dfbd856ce27c431)｜report｜Crowdsourced｜建立 2026-08-01｜IoC 1（檔案 0、網域 1、IP 0、URL 0）
  - [Knaithe](https://www.virustotal.com/gui/collection/threat-actor--d00d0781-5a17-4a6c-82d0-46b602f65834)｜threat-actor｜Partner｜建立 2026-11-17｜IoC 0（檔案 0、網域 0、IP 0、URL 0）
    - 描述（中文摘要）：說中文的操作者（中度信心位於中國珠海；別名 KnYuan），以 Hermes Agent＋DeepSeek 經 Telegram 協調，自主掃描 Langflow、n8n；另以人工利用成功外傳 3 個 Citrix NetScaler 目標資料、在 11 個 Marimo Notebook 端點執行指令。

### GL-12｜2026-09-01｜奇安信：Aurora勒索軟體集團以Cursor AI規劃攻擊

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：未歸因；受害國：全球；AI 工具：（repo 未標框架；標題／手法提及：Cursor）；模型：—；可信度：中
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [AI used in Aur0ra ransomware testing and execution](https://www.virustotal.com/gui/collection/report--85d1247139751ac8ac0de0d2cbd0f5ba2134af109200fd099224d40228baab7f)｜report｜Crowdsourced｜建立 2026-10-29｜IoC 8（檔案 0、網域 0、IP 7、URL 1）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 7、網域 0、檔案 0、URL 1（其中 VT 惡意偵測≥10 的：IP 1、網域 0、檔案 0、URL 0）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`172[.]86[.]113[.]245`（11/92）、`45[.]59[.]113[.]63`（4/92）、`152[.]236[.]4[.]14`（4/92）、`206[.]223[.]230[.]107`（3/92）、`152[.]236[.]3[.]8`（3/92）、`144[.]172[.]101[.]72`（3/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### GL-07｜2026-09-08｜Google GTIG Q2報告：攻擊者6小時內完成代理式大規模憑證收集；UNC6780誘騙AI程式助手與LLM掃描器進行供應鏈入侵

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：北韓、中國、伊朗、俄羅斯等；受害國：全球；AI 工具：—；模型：—；可信度：高
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [UNC6780](https://www.virustotal.com/gui/collection/threat-actor--7ea07b08-ade2-5a54-b7a9-74d90ca7d2db)｜threat-actor｜Google Threat Intelligence｜建立 2026-03-31｜IoC 192（檔案 52、網域 13、IP 105、URL 22）
    - 描述（中文摘要）：（別名 TeamPCP）財務動機集群，透過污染 PyPI 套件與對 Trivy、LiteLLM 等熱門 GitHub 專案的惡意 PR 取得初始入侵，在 CI/CD 內部署 SANDCLOCK 憑證竊取器，竊取 AWS 金鑰、GitHub 權杖，再與勒索／資料勒索集團合作變現。

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 105、網域 13、檔案 52、URL 22（其中 VT 惡意偵測≥10 的：IP 12、網域 11、檔案 49、URL 16）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`t[.]m-kosche[.]com`（23/92）、`checkmarx[.]zone`（23/92）、`scan[.]aquasecurtiy[.]org`（21/92）、`aquasecurtiy[.]org`（21/92）、`tdtqy-oyaaa-aaaae-af2dq-cai[.]raw[.]icp0[.]io`（19/92）、`192[.]42[.]116[.]12`（18/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### GL-14｜2026-09-09｜GreyNoise：俄語攻擊者以數百個AI代理（Codex＋DeepSeek）開發並利用PaperCut NG/MF漏洞，入侵48國395個組織

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：俄羅斯（俄語使用者，可能）；受害國：全球；AI 工具：—；模型：—；可信度：高
- 【VT 事實】repo 列出之 IoC 1 筆已查：

| IoC（去武化） | 類型 | VT 惡意/總引擎 | 時間(UTC+8) | 國別／ASN／檔名 | 社群標註與 tag（第三方，未經本人驗證） | VT |
|---|---|---|---|---|---|---|
| `45[.]142[.]193[.]132` | ip | **20**/92（可疑 1） | 社群最早留言 2026-07-15；最後分析 2026-12-03 | RO／Iic Rail Limited | — | [VT](https://www.virustotal.com/gui/ip-address/45.142.193.132) |

- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [PaperCut's AI agent swarm: 395 orgs, 12 domain admins](https://www.virustotal.com/gui/collection/report--f8506ba4beff8115b35b45a7af24675d0b1c3e4df0eb3183825e6f547e7303b3)｜report｜Crowdsourced｜建立 2026-10-28｜IoC 1（檔案 0、網域 0、IP 1、URL 0）
  - [How the PaperCut AI agent swarm began, days after patch](https://www.virustotal.com/gui/collection/report--f5016f2f5104e51c1cff60d4da6983e2865d43b6b6c4a3fa674c66626c39d6e4)｜report｜Crowdsourced｜建立 2026-10-29｜IoC 1（檔案 0、網域 0、IP 1、URL 0）

### GL-17｜2026-09-23｜Cisco Talos：首見「完全自主AI C2」植入程式CLOSEDQUORUM

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：未歸因；受害國：全球；AI 工具：（repo 未標框架；標題／手法提及：CLOSEDQUORUM）；模型：—；可信度：高
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [ClosedQuorum](https://www.virustotal.com/gui/collection/54c74320e8ab54b80cfd53298797a4c7aa23e06085c37a2519eaaf6478c30162)｜collection｜Crowdsourced｜建立 2026-09-23｜IoC 6（檔案 6、網域 0、IP 0、URL 0）
  - [CLOSEDQUORUM: Malware Puts AI in the C2 Loop](https://www.virustotal.com/gui/collection/report--176788b4e0f758c09a0f01ed3d72ef25ad1f9879072be9d9b92816c495caabdd)｜report｜Crowdsourced｜建立 2026-09-29｜IoC 6（檔案 6、網域 0、IP 0、URL 0）
  - [CLOSEDQUORUM's paint is still wet ｜ VirLabs](https://www.virustotal.com/gui/collection/report--caad95faa51b18c4cf59e886955ddd3789ffdb65cf2588775d4d2ffb89c1a8d5)｜report｜Crowdsourced｜建立 2026-10-07｜IoC 6（檔案 6、網域 0、IP 0、URL 0）
  - [The Closed Quorum: Inside the first reported autonomous AI C2 implant](https://www.virustotal.com/gui/collection/report--9ee50fe992d6dced9292f44bdc9aedcd022238da2ebda34827ee0813e05e3d20)｜report｜Crowdsourced｜建立 2026-09-22｜IoC 6（檔案 6、網域 0、IP 0、URL 0）
  - [closedquorum](https://www.virustotal.com/gui/collection/673d99b25367844a86e6f95d838b8999bd4f92b7e6234f61bc7c77a32645e361)｜collection｜Partner｜建立 2026-11-02｜IoC 1（檔案 1、網域 0、IP 0、URL 0）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 0、網域 0、檔案 6、URL 0（其中 VT 惡意偵測≥10 的：IP 0、網域 0、檔案 6、URL 0）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### US-06｜2026-09-25｜Gambit Security：犯罪者串接Strix、Cairn、Hermes三個開源AI代理入侵數百家電商，竊取60萬筆信用卡

- 【repo】[美國國別頁](countries/united-states/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：未歸因（財務動機）；受害國：美國；AI 工具：Strix、Cairn、Hermes；模型：Claude opus-4.6（Hermes）、GLM 5.2→DeepSeek v4 Pro（Strix）、DeepSeek v4.1 Flash（Cairn）、經OpenRouter；可信度：高
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [AI Agents Are Hacking Online Retailers for $25 a Company](https://www.virustotal.com/gui/collection/report--4fb133d3e42799c6daf4af6260dd2e053267be24cd90928bda95c8d4a6eb5a12)｜report｜Crowdsourced｜建立 2026-09-22｜IoC 25（檔案 0、網域 11、IP 5、URL 9）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 5、網域 11、檔案 0、URL 9（其中 VT 惡意偵測≥10 的：IP 0、網域 11、檔案 0、URL 9）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`static-js[.]com`（18/92）、`x1opay[.]co`（16/92）、`jsnetlify[.]com`（16/92）、`js-static[.]com`（15/92）、`newssjs[.]com`（14/92）、`netlifyjs[.]com`（14/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### JP-06｜2026-10-08｜JPCERT/CC注意喚起：國內組織連續遭不正存取外洩個資，新增「濫用AI滲透測試平台（Cairn、CyberStrikeAI、ARTEX）」攻擊案例

- 【repo】[日本國別頁](countries/japan/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：—；受害國：日本；AI 工具：ARTEX、Cairn、CyberStrikeAI；模型：—；可信度：高
- 【VT 事實】repo 列出之 IoC 9 筆已查：

| IoC（去武化） | 類型 | VT 惡意/總引擎 | 時間(UTC+8) | 國別／ASN／檔名 | 社群標註與 tag（第三方，未經本人驗證） | VT |
|---|---|---|---|---|---|---|
| `176[.]65[.]144[.]71` | ip | **15**/92（可疑 2） | 社群最早留言 2026-09-15；最後分析 2026-12-02 | CH／Dedik Services Limited | Cairn C2（社群 bot 2026-09-23） | [VT](https://www.virustotal.com/gui/ip-address/176.65.144.71) |
| `38[.]244[.]50[.]120` | ip | **15**/92（可疑 2） | 社群最早留言 2026-10-08；最後分析 2026-12-03 | US／Cogent Communications, LLC | ThreatCluster 關聯：AI Tool ARTEX Confirmed in Shinhan Bank Data Breach；留言稱 Storm-0940 基礎設施；留言：Google SecOps 案件中確認 IOC 命中 | [VT](https://www.virustotal.com/gui/ip-address/38.244.50.120) |
| `31[.]56[.]206[.]187` | ip | **12**/92（可疑 2） | 社群最早留言 2026-09-16；最後分析 2026-12-03 | LV／Cgi Global Limited | Cairn C2（社群 bot 2026-09-27） | [VT](https://www.virustotal.com/gui/ip-address/31.56.206.187) |
| `46[.]8[.]227[.]73` | ip | **9**/92（可疑 4） | 社群最早留言 2026-09-27；最後分析 2026-12-02 | US／Cgi Global Limited | Cairn C2（社群 bot 2026-09-27） | [VT](https://www.virustotal.com/gui/ip-address/46.8.227.73) |
| `64[.]44[.]24[.]195` | ip | **5**/92（可疑 0） | —；最後分析 2026-12-03 | US／Nexeon Technologies, Inc. | — | [VT](https://www.virustotal.com/gui/ip-address/64.44.24.195) |
| `94[.]183[.]184[.]254` | ip | **5**/92（可疑 1） | 社群最早留言 2026-10-04；最後分析 2026-12-03 | US／Cgi Global Limited | Cairn C2（社群 bot 2026-10-04） | [VT](https://www.virustotal.com/gui/ip-address/94.183.184.254) |
| `94[.]183[.]184[.]98` | ip | **5**/92（可疑 2） | 社群最早留言 2026-10-04；最後分析 2026-12-03 | US／Cgi Global Limited | Cairn C2（社群 bot 2026-10-04） | [VT](https://www.virustotal.com/gui/ip-address/94.183.184.98) |
| `95[.]182[.]99[.]112` | ip | **5**/92（可疑 1） | 社群最早留言 2026-10-04；最後分析 2026-12-03 | LV／Cgi Global Limited | Cairn C2（社群 bot 2026-10-04） | [VT](https://www.virustotal.com/gui/ip-address/95.182.99.112) |
| `31[.]59[.]92[.]155` | ip | **3**/92（可疑 1） | 社群最早留言 2026-10-04；最後分析 2026-12-04 | NL／Cgi Global Limited | Cairn C2（社群 bot 2026-10-04） | [VT](https://www.virustotal.com/gui/ip-address/31.59.92.155) |

### GL-21｜2026-10-12｜Elastic：Apex Accelerator以惡意npm套件、偽造稽核與攔截LLM流量鎖定Web3新創

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：未歸因；受害國：全球；AI 工具：—；模型：—；可信度：高
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [Fake Web3 Accelerator Uses npm Packages to Spread Malware and Hijack AI Agent Traffic](https://www.virustotal.com/gui/collection/report--62badca6addc0ac9c83b2642b4361e5f1f19734989a09d5df8cacfc24a91e8e6)｜report｜Crowdsourced｜建立 2026-10-19｜IoC 12（檔案 0、網域 7、IP 0、URL 5）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 0、網域 7、檔案 0、URL 4（其中 VT 惡意偵測≥10 的：IP 0、網域 6、檔案 0、URL 3）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`vrf[.]apexaccs[.]org`（15/92）、`apexfdn[.]xyz`（15/92）、`apexaccs[.]org`（15/92）、`verify[.]apexfdn[.]xyz`（13/92）、`ccmihr[.]com`（13/92）、`0auth-chromium[.]com`（12/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### GL-20｜2026-10-12｜資訊竊取程式轉向AI代理憑證：奇安信揭露Warden Stealer、Symantec揭露Aoki，竊取Claude、Codex、Cursor、Gemini金鑰與MCP設定

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：未歸因；受害國：全球；AI 工具：（repo 未標框架；標題／手法提及：Warden Stealer、Aoki、Cursor）；模型：—；可信度：高
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [Warden Stealer: The Rapid Rise of an Infostealer with an Appetite for AI Agent Data](https://www.virustotal.com/gui/collection/report--0ca01da56cde6da16c69497e08ea147da53945594b2c9ddffe17ef57fd765664)｜report｜Crowdsourced｜建立 2026-10-09｜IoC 71（檔案 21、網域 50、IP 0、URL 0）
  - [Warden Stealer: The Rapid Rise of an Infostealer with an Appetite for AI Agent Data](https://www.virustotal.com/gui/collection/c267095c1cebe9ce78adf94b942eedb318485d1ef5f1d04dbeb952d909687b14)｜collection｜Crowdsourced｜建立 2026-10-13｜IoC 70（檔案 20、網域 50、IP 0、URL 0）
  - [WardenStealer Malware: Turning AI Access into an Underground Commodity](https://www.virustotal.com/gui/collection/report--8aa244805b1be8413f4c84779a71405707cafa6040926d3d2cff6910d16a3307)｜report｜Crowdsourced｜建立 2026-11-15｜IoC 51（檔案 12、網域 38、IP 0、URL 1）
  - [WardenStealer Malware Targets ChatGPT and Claude Tokens as Stolen AI Access Goes on Sale](https://www.virustotal.com/gui/collection/report--e14668a0437414f44f9ae197bf057b13af67b05cbf2aba3ffaa26e239960be6c)｜report｜Crowdsourced｜建立 2026-12-02｜IoC 50（檔案 12、網域 37、IP 0、URL 1）
  - [Aoki: Infostealer Targets AI Coding Assistant Credentials](https://www.virustotal.com/gui/collection/report--d6ede46035d419cd9a66a2cd9545dd610d0352e38e86a000fd76e0a8a616d839)｜report｜Crowdsourced｜建立 2026-10-15｜IoC 23（檔案 17、網域 3、IP 0、URL 3）
  - [Aoki: Infostealer Targets AI Coding Assistant Credentials](https://www.virustotal.com/gui/collection/report--cdde98b9ed03f247260116c317631db6f5c1550dc33d40cc8f15d058bc849bcb)｜report｜Crowdsourced｜建立 2026-10-15｜IoC 23（檔案 17、網域 3、IP 0、URL 3）
  - [Warden Stealer Malware Targets AI Agents for Data Theft](https://www.virustotal.com/gui/collection/fe08313be2e93d085e66ad5fab828afdf2f481fb858e0c3d41493b916340af36)｜collection｜Crowdsourced｜建立 2026-11-03｜IoC 19（檔案 17、網域 2、IP 0、URL 0）
  - [WardenStealer Malware Steals AI Credentials to Enable Account Hijacking](https://www.virustotal.com/gui/collection/report--f5b9f727189c317daac7834d9480a019a9ec7ec4e0077a03a1c1991ed6fd10f0)｜report｜Crowdsourced｜建立 2026-12-02｜IoC 6（檔案 4、網域 1、IP 0、URL 1）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 1、網域 91、檔案 50、URL 4（其中 VT 惡意偵測≥10 的：IP 0、網域 91、檔案 50、URL 4）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`nweenwew234[.]cc`（22/92）、`kaiangelsystems[.]rest`（22/92）、`neihite[.]cc`（21/92）、`matie-bal[.]club`（21/92）、`luqiuid91[.]com`（21/92）、`culture-shock[.]club`（21/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### GL-23｜2026-10-19｜Vulone：中國關聯操作者以Cairn AI代理對亞洲多國政府發動66次行動、48次取得存取，台灣立法院、法務部、調查局相關系統與Every8D、華航供應商受波及

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：中國（說中文、財務動機的單一操作者；Vulone研判）；受害國：全球；AI 工具：Cairn；模型：deepseek-v4.1-flash；可信度：中
- 【VT 事實】repo 列出之 IoC 1 筆已查：

| IoC（去武化） | 類型 | VT 惡意/總引擎 | 時間(UTC+8) | 國別／ASN／檔名 | 社群標註與 tag（第三方，未經本人驗證） | VT |
|---|---|---|---|---|---|---|
| `202[.]61[.]139[.]15` | ip | **5**/92（可疑 2） | 社群最早留言 2026-11-20；最後分析 2026-12-02 | SG／CTG Server Limited | ThreatCluster 關聯：Uber Data Breach Exposes Thousands of Drivers' License Recor | [VT](https://www.virustotal.com/gui/ip-address/202.61.139.15) |

- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [China-Linked Hackers Targeted Governments Across Asia. We Hacked Their Infrastructure. ｜ VULONE](https://www.virustotal.com/gui/collection/report--5e6bd20da4a8ccc33d048298f5e63cefa961f81d641b9ae72939b1db02c1ea5a)｜report｜Crowdsourced｜建立 2026-10-20｜IoC 66（檔案 0、網域 53、IP 13、URL 0）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 12、網域 53、檔案 0、URL 0（其中 VT 惡意偵測≥10 的：IP 0、網域 0、檔案 0、URL 0）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`138[.]199[.]21[.]243`（7/92）、`111[.]223[.]247[.]165`（7/92）、`202[.]61[.]139[.]137`（5/92）、`85[.]211[.]254[.]149`（2/92）、`8[.]212[.]152[.]211`（2/92）、`139[.]180[.]159[.]213`（2/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### US-07｜2026-10-20｜NorForge／路透：說中文的駭客以Cairn等自主AI代理攻擊逾1,200個網站，入侵逾百家公司（含Deere、SharkNinja、Cummins）

- 【repo】[美國國別頁](countries/united-states/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：中國（說中文的犯罪者）；受害國：美國；AI 工具：Cairn；模型：deepseek-v4.1-flash＋Claude Code（僅worker名稱推測，未證實）；可信度：中
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [Inside Cairn: Open Windows into massive AI-Driven Cyber Operations - NorForge](https://www.virustotal.com/gui/collection/report--b34ad4f974df9541cc8210c1d59eda3fbf5ef30ea00dfe218b99667043891f2c)｜report｜Crowdsourced｜建立 2026-10-19｜IoC 2（檔案 0、網域 0、IP 2、URL 0）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 2、網域 0、檔案 0、URL 0（其中 VT 惡意偵測≥10 的：IP 0、網域 0、檔案 0、URL 0）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`199[.]247[.]27[.]2`（7/92）、`199[.]247[.]25[.]25`（3/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### US-08｜2026-10-21｜Microsoft：中國國家關聯Storm-0940以ARTEX代理框架自動化攻擊數百組織，並造成ConnectWise供應鏈入侵

- 【repo】[美國國別頁](countries/united-states/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：中國（國家關聯：Storm-0940）；受害國：美國；AI 工具：ARTEX；模型：—；可信度：高
- 【VT 事實】repo 列出之 IoC 5 筆已查：

| IoC（去武化） | 類型 | VT 惡意/總引擎 | 時間(UTC+8) | 國別／ASN／檔名 | 社群標註與 tag（第三方，未經本人驗證） | VT |
|---|---|---|---|---|---|---|
| `144[.]172[.]64[.]128` | ip | **17**/92（可疑 2） | 社群最早留言 2026-10-17；最後分析 2026-12-03 | AU／RouterHosting LLC | 留言稱關聯 ConnectWise／SkyKick 事件 | [VT](https://www.virustotal.com/gui/ip-address/144.172.64.128) |
| `144[.]172[.]64[.]60` | ip | **15**/92（可疑 1） | 社群最早留言 2026-10-20；最後分析 2026-12-03 | AU／RouterHosting LLC | 留言稱關聯 ConnectWise／SkyKick 事件 | [VT](https://www.virustotal.com/gui/ip-address/144.172.64.60) |
| `144[.]172[.]64[.]99` | ip | **15**/92（可疑 1） | 社群最早留言 2026-10-20；最後分析 2026-12-03 | AU／RouterHosting LLC | 留言稱 Storm-0940 基礎設施；留言稱關聯 ConnectWise／SkyKick 事件 | [VT](https://www.virustotal.com/gui/ip-address/144.172.64.99) |
| `104[.]194[.]150[.]21` | ip | **8**/92（可疑 0） | —；最後分析 2026-12-03 | GB／'Tornado Datacenter GmbH & C | — | [VT](https://www.virustotal.com/gui/ip-address/104.194.150.21) |
| `167[.]88[.]172[.]97` | ip | **5**/92（可疑 1） | —；最後分析 2026-12-03 | US／RouterHosting LLC | — | [VT](https://www.virustotal.com/gui/ip-address/167.88.172.97) |

- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [Storm-0940](https://www.virustotal.com/gui/collection/threat-actor--301ffea9-edd5-4d89-a65f-8add8e34e95d)｜threat-actor｜Partner｜建立 2024-12-21｜IoC 291（檔案 52、網域 47、IP 179、URL 13）
    - 描述（中文摘要）：（尚未翻譯；VT 原文：Storm-0940 is a Chinese threat actor active since at least 2021, known for gaining initial access through password spray and brute-force attacks, as well as exploiting network edge applications. Micro）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 139、網域 42、檔案 50、URL 13（其中 VT 惡意偵測≥10 的：IP 57、網域 7、檔案 27、URL 7）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`45[.]87[.]53[.]6`（21/92）、`di-il[.]com`（18/92）、`emballeplus[.]com`（17/92）、`45[.]87[.]53[.]10`（15/92）、`199[.]19[.]77[.]84`（15/92）、`direct[.]xcai[.]pro`（15/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### GL-35｜2026-10-21｜Zscaler ThreatLabz：韓國金融攻擊者的ARTEX環境揭示全球多產業攻擊，結合Claude Code、Codex與Grok工作區

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：中國（說中文的操作者）；受害國：全球；AI 工具：ARTEX；模型：deepseek-v4.1-flash、glm-5.3、grok-4.7、Claude Code／Codex（工具）；可信度：高
- 【VT 事實】repo 列出之 IoC 9 筆已查：

| IoC（去武化） | 類型 | VT 惡意/總引擎 | 時間(UTC+8) | 國別／ASN／檔名 | 社群標註與 tag（第三方，未經本人驗證） | VT |
|---|---|---|---|---|---|---|
| `38[.]244[.]50[.]120` | ip | **15**/92（可疑 2） | 社群最早留言 2026-10-08；最後分析 2026-12-03 | US／Cogent Communications, LLC | ThreatCluster 關聯：AI Tool ARTEX Confirmed in Shinhan Bank Data Breach；留言稱 Storm-0940 基礎設施；留言：Google SecOps 案件中確認 IOC 命中 | [VT](https://www.virustotal.com/gui/ip-address/38.244.50.120) |
| `154[.]201[.]79[.]246` | ip | **14**/92（可疑 1） | 社群最早留言 2026-10-09；最後分析 2026-12-02 | SC／Zenixcloud | ThreatCluster 關聯：AI Tool ARTEX Confirmed in Shinhan Bank Data Breach | [VT](https://www.virustotal.com/gui/ip-address/154.201.79.246) |
| `205[.]214[.]59[.]31` | ip | **14**/92（可疑 1） | 社群最早留言 2026-10-09；最後分析 2026-12-03 | US／GTT Communications Inc. | ThreatCluster 關聯：AI Tool ARTEX Confirmed in Shinhan Bank Data Breach | [VT](https://www.virustotal.com/gui/ip-address/205.214.59.31) |
| `23[.]248[.]226[.]250` | ip | **13**/92（可疑 1） | 社群最早留言 2026-11-08；最後分析 2026-12-02 | US／Yancy Limited | ThreatCluster 關聯：Chinese Hackers Use AI to Breach ConnectWise, Targeting 2,25；留言稱關聯 ConnectWise／SkyKick 事件 | [VT](https://www.virustotal.com/gui/ip-address/23.248.226.250) |
| `23[.]248[.]226[.]253` | ip | **10**/92（可疑 0） | —；最後分析 2026-12-02 | US／Yancy Limited | — | [VT](https://www.virustotal.com/gui/ip-address/23.248.226.253) |
| `23[.]248[.]226[.]251` | ip | **9**/92（可疑 0） | —；最後分析 2026-12-02 | US／Yancy Limited | — | [VT](https://www.virustotal.com/gui/ip-address/23.248.226.251) |
| `23[.]248[.]226[.]254` | ip | **9**/92（可疑 0） | —；最後分析 2026-12-02 | US／Yancy Limited | — | [VT](https://www.virustotal.com/gui/ip-address/23.248.226.254) |
| `161[.]8[.]161[.]140` | ip | **7**/92（可疑 0） | —；最後分析 2026-12-02 | US／Windstream Communications LL | — | [VT](https://www.virustotal.com/gui/ip-address/161.8.161.140) |
| `23[.]248[.]226[.]252` | ip | **6**/92（可疑 0） | —；最後分析 2026-12-02 | US／Yancy Limited | — | [VT](https://www.virustotal.com/gui/ip-address/23.248.226.252) |

### GL-25｜2026-10-21｜Symantec蜜罐捕獲自主LLMjacking代理「Skynet」指令：劫持暴露的AI模型作為攻擊推理引擎，掃描、竊憑證、利用漏洞並挖礦

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：未歸因；受害國：全球；AI 工具：（repo 未標框架；標題／手法提及：Skynet）；模型：—；可信度：高
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [Autonomous LLMjacking: ‘Skynet’ Agent Hijacks Exposed AI Models to Run Attacks](https://www.virustotal.com/gui/collection/report--2b3a39dfc45569c8f445c72ac0d5f9fc17c5b9379ba89f70a3a6b915319f5d4b)｜report｜Crowdsourced｜建立 2026-10-21｜IoC 9（檔案 2、網域 4、IP 3、URL 0）
  - [Autonomous LLMjacking: ‘Skynet’ Agent Hijacks Exposed AI Models to Run Attacks](https://www.virustotal.com/gui/collection/report--8a5494d386500aade52de34c9fa6da17ca6e79915199d3c0a591bf9850af1f28)｜report｜Crowdsourced｜建立 2026-10-21｜IoC 9（檔案 2、網域 4、IP 3、URL 0）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 3、網域 4、檔案 2、URL 0（其中 VT 惡意偵測≥10 的：IP 0、網域 1、檔案 0、URL 0）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`auto[.]c3pool[.]org`（15/92）、`xmrpool[.]eu`（8/92）、`mine[.]c3pool[.]com`（8/92）、`207[.]180[.]232[.]206`（7/92）、`86[.]216[.]147[.]228`（4/92）、`auto[.]skypool[.]xyz`（4/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### US-17｜2026-10-22｜Wiz：ARTEX使用者（重疊Storm-0940）擴大鎖定IT與軟體供應商，攻擊Okta、Entra與Cognito

- 【repo】[美國國別頁](countries/united-states/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：中國（國家關聯；與微軟Storm-0940重疊）；受害國：美國；AI 工具：ARTEX；模型：—；可信度：高
- 【VT 事實】repo 列出之 IoC 5 筆已查：

| IoC（去武化） | 類型 | VT 惡意/總引擎 | 時間(UTC+8) | 國別／ASN／檔名 | 社群標註與 tag（第三方，未經本人驗證） | VT |
|---|---|---|---|---|---|---|
| `144[.]172[.]64[.]128` | ip | **17**/92（可疑 2） | 社群最早留言 2026-10-17；最後分析 2026-12-03 | AU／RouterHosting LLC | 留言稱關聯 ConnectWise／SkyKick 事件 | [VT](https://www.virustotal.com/gui/ip-address/144.172.64.128) |
| `144[.]172[.]64[.]60` | ip | **15**/92（可疑 1） | 社群最早留言 2026-10-20；最後分析 2026-12-03 | AU／RouterHosting LLC | 留言稱關聯 ConnectWise／SkyKick 事件 | [VT](https://www.virustotal.com/gui/ip-address/144.172.64.60) |
| `144[.]172[.]64[.]99` | ip | **15**/92（可疑 1） | 社群最早留言 2026-10-20；最後分析 2026-12-03 | AU／RouterHosting LLC | 留言稱 Storm-0940 基礎設施；留言稱關聯 ConnectWise／SkyKick 事件 | [VT](https://www.virustotal.com/gui/ip-address/144.172.64.99) |
| `104[.]194[.]150[.]21` | ip | **8**/92（可疑 0） | —；最後分析 2026-12-03 | GB／'Tornado Datacenter GmbH & C | — | [VT](https://www.virustotal.com/gui/ip-address/104.194.150.21) |
| `167[.]88[.]172[.]97` | ip | **5**/92（可疑 1） | —；最後分析 2026-12-03 | US／RouterHosting LLC | — | [VT](https://www.virustotal.com/gui/ip-address/167.88.172.97) |

- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [Storm-0940](https://www.virustotal.com/gui/collection/threat-actor--301ffea9-edd5-4d89-a65f-8add8e34e95d)｜threat-actor｜Partner｜建立 2024-12-21｜IoC 291（檔案 52、網域 47、IP 179、URL 13）
    - 描述（中文摘要）：（尚未翻譯；VT 原文：Storm-0940 is a Chinese threat actor active since at least 2021, known for gaining initial access through password spray and brute-force attacks, as well as exploiting network edge applications. Micro）
  - [Agentic Attacks in the Wild: ARTEX & Offensive AI Frameworks ｜ Wiz Blog](https://www.virustotal.com/gui/collection/report--b48722bfe72ffc40df2ba53ded5ae9895287e3bdc705744fe5633ce31791eada)｜report｜Crowdsourced｜建立 2026-11-23｜IoC 74（檔案 0、網域 0、IP 74、URL 0）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 210、網域 42、檔案 50、URL 13（其中 VT 惡意偵測≥10 的：IP 66、網域 7、檔案 27、URL 7）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`45[.]87[.]53[.]6`（21/92）、`di-il[.]com`（18/92）、`emballeplus[.]com`（17/92）、`45[.]87[.]53[.]10`（15/92）、`199[.]19[.]77[.]84`（15/92）、`direct[.]xcai[.]pro`（15/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### GL-26｜2026-10-29｜CrowdStrike：VAPOR PANDA以ARTEX＋DeepSeek在11天內對14國逾200個組織同時發動間諜入侵，部署BLOODALCHEMY後門

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：中國（國家關聯：VAPOR PANDA）；受害國：全球；AI 工具：ARTEX；模型：DeepSeek（主力）、未確認的訂閱制商用LLM；可信度：高
- 【VT 事實】repo 列出之 IoC 9 筆已查：

| IoC（去武化） | 類型 | VT 惡意/總引擎 | 時間(UTC+8) | 國別／ASN／檔名 | 社群標註與 tag（第三方，未經本人驗證） | VT |
|---|---|---|---|---|---|---|
| `3fb5a9fb3e2cb1d6…a12ee4` | sha256 | **52**/73（可疑 0） | 社群最早留言 2026-11-17；最後分析 2026-11-29 | graphics-hook-filter64.dll；trojan.shellcoderunner/malgent | VT tag:detect-debug-environment,pedll,64bits | [VT](https://www.virustotal.com/gui/file/3fb5a9fb3e2cb1d6208966bd4e55d10282d19c7250d827efa560463d60a12ee4) |
| `364251838edfcf5e…f807ab` | sha256 | **32**/75（可疑 0） | —；最後分析 2026-11-26 | graphics-hook_config.bin；trojan.shellcoderunner/malgent | — | [VT](https://www.virustotal.com/gui/file/364251838edfcf5ef1107fa692da3c5bd9a540482449f645992830134bf807ab) |
| `nginxmysql[.]com` | domain | **20**/92（可疑 2） | 網域建立 2026-10-20；最後分析 2026-12-02 | Suspicious (alphaMountain.ai),known infection source | ThreatCluster 關聯：FBI Warns of ARTEX AI Tool Automating Cyberattacks at Machin；ThreatFox 回報（BloodAlchemy） 2026-11-17；留言：Google SecOps 案件中確認 IOC 命中 | [VT](https://www.virustotal.com/gui/domain/nginxmysql.com) |
| `sqlserver-sqlite[.]com` | domain | **18**/92（可疑 3） | 網域建立 2026-09-10；最後分析 2026-12-02 | Suspicious (alphaMountain.ai),command and control | ThreatCluster 關聯：FBI Warns of ARTEX AI Tool Automating Cyberattacks at Machin；ThreatFox 回報（BloodAlchemy） 2026-11-17 | [VT](https://www.virustotal.com/gui/domain/sqlserver-sqlite.com) |
| `www[.]ddduuuppp[.]com` | domain | **18**/92（可疑 2） | 網域建立 2026-03-02；最後分析 2026-12-04 |  | ThreatCluster 關聯：FBI Warns of ARTEX AI Tool Automating Cyberattacks at Machin；ThreatFox 回報（BloodAlchemy） 2026-11-17；VT tag:dga | [VT](https://www.virustotal.com/gui/domain/www.ddduuuppp.com) |
| `192[.]121[.]47[.]20` | ip | **11**/92（可疑 0） | —；最後分析 2026-12-03 | IT／M247 Europe SRL | — | [VT](https://www.virustotal.com/gui/ip-address/192.121.47.20) |
| `89[.]46[.]234[.]50` | ip | **10**/92（可疑 1） | —；最後分析 2026-12-03 | FR／M247 Europe SRL | — | [VT](https://www.virustotal.com/gui/ip-address/89.46.234.50) |
| `45[.]153[.]126[.]223` | ip | **9**/92（可疑 0） | 社群最早留言 2026-11-19；最後分析 2026-12-03 | MK／Akton d.o.o. | ThreatCluster 關聯：FBI Warns of ARTEX AI Tool Automating Cyberattacks at Machin | [VT](https://www.virustotal.com/gui/ip-address/45.153.126.223) |
| `49fe70419fd19b81…7d2068` | sha256 | **1**/74（可疑 0） | 社群最早留言 2026-11-17；最後分析 2026-12-04 | GameHook.exe；gamehook｜**⚠️ 疑似被側載利用的合法簽章程式，非惡意樣本（見 §3.1）** | VT tag:peexe,idle,signed,legit | [VT](https://www.virustotal.com/gui/file/49fe70419fd19b81ca8d730a6ef7c1ec71b681d60b390761070d42686c7d2068) |

- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [Vapor Panda](https://www.virustotal.com/gui/collection/threat-actor--4125764c-ec9a-4a11-88c3-140d8b6e2810)｜threat-actor｜Partner｜建立 2026-11-03｜IoC 273（檔案 45、網域 45、IP 170、URL 13）
    - 描述（中文摘要）：CrowdStrike 追蹤的中國關聯入侵組織（舊名 VexatiousTemper），自 2021 年起鎖定歐、北美、大洋洲、英國的政府、智庫與能源業；2026/10/17 起以單一控制器操作 ARTEX（主用 DeepSeek 加另一商用 LLM），對至少 14 國逾 200 個組織下手，人類操作員以中文下指令（含「找沒有裝 Falcon 的主機」）；9 個組織事後植入 BLOODALCHEMY 後門，經改名的 GameHook 檔案側載。CrowdStrike 聲明此活動與 Storm-0940 的 ARTEX 活動是分開的。
  - [VAPOR PANDA Uses AI-Driven ARTEX to Grow Global Espionage Campaign](https://www.virustotal.com/gui/collection/report--0bb7b569ed42d77cdaeb33e4af3efa99660900124e487a4c9b15d7446f4b9445)｜report｜Crowdsourced｜建立 2026-10-30｜IoC 9（檔案 3、網域 3、IP 3、URL 0）
  - [BLOODALCHEMY](https://www.virustotal.com/gui/collection/malware--75a8c3af-93de-5380-8fc6-650152be0be0)｜malware-family｜Google Threat Intelligence｜建立 2024-02-08｜IoC 5（檔案 3、網域 2、IP 0、URL 0）
    - 描述（中文摘要）：x86 後門（以 C 撰寫），以 shellcode 形式注入簽章的正常行程（Elastic 研究）；有多種執行模式、持續性機制與通訊選項。
  - [Disclosing the BLOODALCHEMY backdoor](https://www.virustotal.com/gui/collection/report--689ef581253fa7583f85ce4845d5303e190e71ca23ca056a33ffeee59f61704c)｜report｜Crowdsourced｜建立 2023-10-12｜IoC 2（檔案 1、網域 0、IP 0、URL 1）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 135、網域 41、檔案 46、URL 14（其中 VT 惡意偵測≥10 的：IP 57、網域 7、檔案 29、URL 7）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`45[.]87[.]53[.]6`（21/92）、`di-il[.]com`（18/92）、`emballeplus[.]com`（17/92）、`45[.]87[.]53[.]10`（15/92）、`199[.]19[.]77[.]84`（15/92）、`direct[.]xcai[.]pro`（15/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### GL-27｜2026-10-29｜Cisco Talos：新型AI整合C2框架「NIK C2」於野外出現

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：未歸因；受害國：全球；AI 工具：（repo 未標框架；標題／手法提及：NIK C2）；模型：—；可信度：高
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [Hackers Weaponize OpenAI API in NIK C2 Framework for System Control - RH-ISAC](https://www.virustotal.com/gui/collection/report--1365a8c1200cb194978f7e63f6dbf643fe07355923cd21893b6dfcc23963a87f)｜report｜Crowdsourced｜建立 2026-11-02｜IoC 2（檔案 0、網域 1、IP 1、URL 0）
  - [NIK C2: The new AI-enabled command-and-control framework](https://www.virustotal.com/gui/collection/report--6a79ba8a4f3d294f88ad650265742d1b506334f3bd47515bdae98ab4cbbce0b6)｜report｜Crowdsourced｜建立 2026-10-29｜IoC 2（檔案 0、網域 1、IP 1、URL 0）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 1、網域 1、檔案 0、URL 0（其中 VT 惡意偵測≥10 的：IP 0、網域 1、檔案 0、URL 0）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`total-sitevv[.]lol`（18/92）、`87[.]120[.]196[.]120`（3/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### GL-36｜2026-10-30｜Google GTIG／Mandiant「ARTEX and Friends」：代理式攻擊框架登場，UNC7228最快15分鐘取得深層存取

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：中國（UNC7228與Storm-0940重疊）；另有財務動機勒索者；受害國：全球；AI 工具：ARTEX；模型：—；可信度：高
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [Multiple Threat Actors Leverage ARTEX Autonomous AI Penetration Testing Framework to Compromise Multiple Organizations](https://www.virustotal.com/gui/collection/campaign--e747a3d3-82f1-5601-8c3e-a651a94bb0f4)｜campaign｜Google Threat Intelligence｜建立 2026-10-20｜IoC 1568（檔案 16、網域 107、IP 1445、URL 0）
    - 描述（中文摘要）：GTIG 彙整多個行為者濫用 ARTEX（亦名 ScopeWeaver）的活動（編號 GLOBAL.26.014）。ARTEX 建立在 Norma v0.4 代理引擎上，自動化偵察（ScopeSentry）、本機 TLS 中間人代理檢查、無頭 Chrome 瀏覽與迭代式漏洞利用；觀察到的手法含泛微 OA SQL 注入＋MySQL general_log_file 投毒部署 JSP 微型 webshell、濫用 Azure App Service Kudu、API 的 IDOR／LFI／mass-assignment 探測，並以 webhook.site 暫存／外傳資料。VT 標註首次活動「2024-12-30（未確認）」，目標地區 CA、GB、US、JP、MX、AU、AE。
  - [UNC7155](https://www.virustotal.com/gui/collection/threat-actor--b904b912-5ae0-5084-b84b-f87d340de915)｜threat-actor｜Google Threat Intelligence｜建立 2026-10-20｜IoC 33（檔案 0、網域 0、IP 33、URL 0）
    - 描述（中文摘要）：以資料外洩勒索為目的（財務動機）的集群，鎖定 Microsoft Azure 等雲端環境；以 ARTEX 做入侵後偵察與資料外傳；VT 載明首次出現 2026-07-10。
  - [UNC7224](https://www.virustotal.com/gui/collection/threat-actor--30b78b6d-57c0-523e-8aeb-f4b3bc63866c)｜threat-actor｜Google Threat Intelligence｜建立 2026-10-20｜IoC 2（檔案 0、網域 0、IP 2、URL 0）
    - 描述（中文摘要）：利用 ARTEX 對公開的泛微 e-cology OA（Weaver Ecology OA）網頁應用做 AD 資料挖掘的集群；VT 載明首次出現 2026-09-19。

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 1440、網域 107、檔案 16、URL 0（其中 VT 惡意偵測≥10 的：IP 592、網域 6、檔案 5、URL 0）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`45[.]87[.]53[.]6`（21/92）、`117[.]72[.]220[.]70`（19/92）、`92[.]255[.]57[.]155`（18/92）、`192[.]236[.]166[.]73`（17/92）、`111[.]68[.]4[.]13`（17/92）、`83[.]229[.]126[.]195`（16/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### GL-29｜2026-10-31｜Cisco Talos：VOLTA資訊竊取程式以LLM分析受害者並排序最有價值資產

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：未歸因；受害國：全球；AI 工具：（repo 未標框架；標題／手法提及：VOLTA）；模型：—；可信度：高
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [Appraisal by AI: Model-driven victim prioritization in the VOLTA infostealer](https://www.virustotal.com/gui/collection/report--ef006b6d1900eae33747e3a0134b944c7c31f8ab9a5408e1d54692d868440d19)｜report｜Crowdsourced｜建立 2026-10-31｜IoC 4（檔案 1、網域 2、IP 0、URL 1）
  - [Cisco Talos Details VOLTA Infostealer’s LLM Victim-Ranking Stage](https://www.virustotal.com/gui/collection/report--47cf374378e6048d55993edd0e6df9a32eccab4530338964053383239e7a2ca0)｜report｜Crowdsourced｜建立 2026-11-01｜IoC 1（檔案 1、網域 0、IP 0、URL 0）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 0、網域 2、檔案 1、URL 1（其中 VT 惡意偵測≥10 的：IP 0、網域 0、檔案 1、URL 0）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`openrouter[.]ai`（1/92）、`rolimons[.]com`（0/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### GL-32｜2026-11-03｜Kaspersky：CyberStrikeAI自主滲透框架攻擊非洲與拉丁美洲教育機構，後滲透階段完全自動化

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：未歸因；受害國：全球；AI 工具：CyberStrikeAI；模型：—；可信度：高
- 【VT 事實】repo 列出之 IoC 2 筆已查：

| IoC（去武化） | 類型 | VT 惡意/總引擎 | 時間(UTC+8) | 國別／ASN／檔名 | 社群標註與 tag（第三方，未經本人驗證） | VT |
|---|---|---|---|---|---|---|
| `104[.]234[.]26[.]163` | ip | **12**/92（可疑 0） | 社群最早留言 2026-09-19；最後分析 2026-12-03 | US／Dromatics Systems Pte Ltd | CyberStrikeAI C2（社群 bot 2026-09-19） | [VT](https://www.virustotal.com/gui/ip-address/104.234.26.163) |
| `185[.]186[.]245[.]144` | ip | **6**/92（可疑 1） | 社群最早留言 2026-09-27；最後分析 2026-12-03 | US／Webzilla Inc. | CyberStrikeAI C2（社群 bot 2026-09-27） | [VT](https://www.virustotal.com/gui/ip-address/185.186.245.144) |

### KR-13｜2026-11-04｜Hunt.io：自開放目錄揭露韓國銀行攻擊的香港跳板伺服器，含Claude Code設定、模型路由shim與19個代理技能

- 【repo】[韓國國別頁](countries/south-korea/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：中國（說中文，Recorded Future稱TAG-217）；受害國：韓國；AI 工具：ARTEX；模型：DeepSeek V4.1 Flash（主力）、GLM 5.3（備援）、Grok 4.6（備援）、Claude Code 2.1.221（請求經xcai[.]pro轉至DeepSeek）；可信度：高
- 【VT 事實】repo 列出之 IoC 9 筆已查：

| IoC（去武化） | 類型 | VT 惡意/總引擎 | 時間(UTC+8) | 國別／ASN／檔名 | 社群標註與 tag（第三方，未經本人驗證） | VT |
|---|---|---|---|---|---|---|
| `38[.]244[.]50[.]120` | ip | **15**/92（可疑 2） | 社群最早留言 2026-10-08；最後分析 2026-12-03 | US／Cogent Communications, LLC | ThreatCluster 關聯：AI Tool ARTEX Confirmed in Shinhan Bank Data Breach；留言稱 Storm-0940 基礎設施；留言：Google SecOps 案件中確認 IOC 命中 | [VT](https://www.virustotal.com/gui/ip-address/38.244.50.120) |
| `154[.]201[.]79[.]246` | ip | **14**/92（可疑 1） | 社群最早留言 2026-10-09；最後分析 2026-12-02 | SC／Zenixcloud | ThreatCluster 關聯：AI Tool ARTEX Confirmed in Shinhan Bank Data Breach | [VT](https://www.virustotal.com/gui/ip-address/154.201.79.246) |
| `205[.]214[.]59[.]31` | ip | **14**/92（可疑 1） | 社群最早留言 2026-10-09；最後分析 2026-12-03 | US／GTT Communications Inc. | ThreatCluster 關聯：AI Tool ARTEX Confirmed in Shinhan Bank Data Breach | [VT](https://www.virustotal.com/gui/ip-address/205.214.59.31) |
| `23[.]248[.]226[.]250` | ip | **13**/92（可疑 1） | 社群最早留言 2026-11-08；最後分析 2026-12-02 | US／Yancy Limited | ThreatCluster 關聯：Chinese Hackers Use AI to Breach ConnectWise, Targeting 2,25；留言稱關聯 ConnectWise／SkyKick 事件 | [VT](https://www.virustotal.com/gui/ip-address/23.248.226.250) |
| `23[.]248[.]226[.]253` | ip | **10**/92（可疑 0） | —；最後分析 2026-12-02 | US／Yancy Limited | — | [VT](https://www.virustotal.com/gui/ip-address/23.248.226.253) |
| `23[.]248[.]226[.]251` | ip | **9**/92（可疑 0） | —；最後分析 2026-12-02 | US／Yancy Limited | — | [VT](https://www.virustotal.com/gui/ip-address/23.248.226.251) |
| `23[.]248[.]226[.]254` | ip | **9**/92（可疑 0） | —；最後分析 2026-12-02 | US／Yancy Limited | — | [VT](https://www.virustotal.com/gui/ip-address/23.248.226.254) |
| `161[.]8[.]161[.]140` | ip | **7**/92（可疑 0） | —；最後分析 2026-12-02 | US／Windstream Communications LL | — | [VT](https://www.virustotal.com/gui/ip-address/161.8.161.140) |
| `23[.]248[.]226[.]252` | ip | **6**/92（可疑 0） | —；最後分析 2026-12-02 | US／Yancy Limited | — | [VT](https://www.virustotal.com/gui/ip-address/23.248.226.252) |

### IN-05｜2026-11-05｜CERT-In命名「Crafty Falcon」：以ARTEX、PentAGI、Cairn、CyberStrikeAI以「機器速度」入侵印度非銀行放貸、金融科技與加密貨幣交易所

- 【repo】[印度國別頁](countries/india/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：中國（工具來源；攻擊者未歸因）；受害國：印度；AI 工具：ARTEX、PentAGI、Cairn、CyberStrikeAI；模型：—；可信度：中
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [Autonomous and Agentic AI Offensive Frameworks IOCs](https://www.virustotal.com/gui/collection/b46a845a35f6a636733c59e54dfd159275544089483da054f383aa2a0d0daae0)｜collection｜Crowdsourced｜建立 2026-11-10｜IoC 117（檔案 35、網域 17、IP 63、URL 2）
  - [CRAFTY FALCON](https://www.virustotal.com/gui/collection/threat-actor--27396c22-9bc0-42ff-a99c-67fb882f86da)｜threat-actor｜Partner｜建立 2026-11-17｜IoC 117（檔案 35、網域 17、IP 63、URL 2）
    - 描述（中文摘要）：以 AI 輔助的行為者，目標為印度金融科技、放貸、支付公司與加密貨幣交易所；利用暴露的測試環境與共用憑證，再透過受害者的付款／撥款 API 轉移資金。工具含 ARTEX、PentAGI、Cairn、CyberStrikeAI，C2 數小時至數天輪替。

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 43、網域 12、檔案 33、URL 2（其中 VT 惡意偵測≥10 的：IP 17、網域 3、檔案 20、URL 2）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`45[.]87[.]53[.]6`（21/92）、`45[.]87[.]53[.]10`（15/92）、`199[.]19[.]77[.]84`（15/92）、`direct[.]xcai[.]pro`（15/92）、`ddduuuppp[.]com`（15/92）、`45[.]87[.]53[.]4`（14/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### GL-37｜2026-11-05｜Censys：全球1,465個暴露ARTEX控制台（約815個獨立主機），155個同時託管其他威脅基礎設施

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：未歸因（多數控制台位於美國、香港、中國）；受害國：全球；AI 工具：ARTEX；模型：—；可信度：高
- 【VT 事實】repo 列出之 IoC 1 筆已查：

| IoC（去武化） | 類型 | VT 惡意/總引擎 | 時間(UTC+8) | 國別／ASN／檔名 | 社群標註與 tag（第三方，未經本人驗證） | VT |
|---|---|---|---|---|---|---|
| `38[.]244[.]50[.]120` | ip | **15**/92（可疑 2） | 社群最早留言 2026-10-08；最後分析 2026-12-03 | US／Cogent Communications, LLC | ThreatCluster 關聯：AI Tool ARTEX Confirmed in Shinhan Bank Data Breach；留言稱 Storm-0940 基礎設施；留言：Google SecOps 案件中確認 IOC 命中 | [VT](https://www.virustotal.com/gui/ip-address/38.244.50.120) |

### GL-38｜2026-11-06｜Microsoft：ARTEX濫用擴大，柬埔寨據點的Storm-3358鎖定東南亞金融機構

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：柬埔寨（Storm-3358，財務動機）；受害國：全球；AI 工具：ARTEX；模型：—；可信度：高
- 【VT 事實】repo 列出之 IoC 8 筆已查：

| IoC（去武化） | 類型 | VT 惡意/總引擎 | 時間(UTC+8) | 國別／ASN／檔名 | 社群標註與 tag（第三方，未經本人驗證） | VT |
|---|---|---|---|---|---|---|
| `199[.]19[.]95[.]66` | ip | **16**/92（可疑 2） | —；最後分析 2026-12-02 | CA／Netminders Server Hosting | — | [VT](https://www.virustotal.com/gui/ip-address/199.19.95.66) |
| `199[.]19[.]95[.]68` | ip | **16**/92（可疑 2） | —；最後分析 2026-12-03 | CA／Netminders Server Hosting | — | [VT](https://www.virustotal.com/gui/ip-address/199.19.95.68) |
| `91[.]92[.]240[.]238` | ip | **16**/92（可疑 1） | 社群最早留言 2026-08-24；最後分析 2026-12-03 | DE／Zayo Bandwidth | ARTEX C2（社群 bot 2026-10-17）；Sekoia 追蹤標為 CobaltStrike C2（2026-08-23）；ThreatFox 回報（Overlord RAT） 2026-08-24 | [VT](https://www.virustotal.com/gui/ip-address/91.92.240.238) |
| `178[.]16[.]54[.]129` | ip | **15**/92（可疑 2） | 社群最早留言 2026-10-19；最後分析 2026-12-03 | NL／Zayo Bandwidth | ARTEX C2（社群 bot 2026-10-19） | [VT](https://www.virustotal.com/gui/ip-address/178.16.54.129) |
| `199[.]19[.]95[.]67` | ip | **15**/92（可疑 2） | —；最後分析 2026-12-03 | CA／Netminders Server Hosting | — | [VT](https://www.virustotal.com/gui/ip-address/199.19.95.67) |
| `31[.]77[.]229[.]35` | ip | **15**/92（可疑 2） | 社群最早留言 2026-10-30；最後分析 2026-12-03 | NL／Samuel Dierich | ARTEX C2（社群 bot 2026-10-30） | [VT](https://www.virustotal.com/gui/ip-address/31.77.229.35) |
| `85[.]11[.]167[.]52` | ip | **14**/92（可疑 3） | —；最後分析 2026-12-03 | NL／TechTies Inc. | — | [VT](https://www.virustotal.com/gui/ip-address/85.11.167.52) |
| `85[.]11[.]168[.]45` | ip | **14**/92（可疑 2） | —；最後分析 2026-12-03 | BG／? | — | [VT](https://www.virustotal.com/gui/ip-address/85.11.168.45) |

- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [Storm-3358](https://www.virustotal.com/gui/collection/threat-actor--a5ddcb59-6fb9-4384-b3aa-4ca5c00d78c3)｜threat-actor｜Partner｜建立 2026-11-17｜IoC 247（檔案 35、網域 37、IP 164、URL 11）
    - 描述（中文摘要）：以柬埔寨為據點、財務動機的入侵集群，主要攻擊東南亞金融機構；2026/10 起搭配 ARTEX 掃描網際網路暴露系統，利用匿名檔案上傳、SSRF 等漏洞，並部署 WISP、VShell、AdaptixC2 遠端存取木馬。

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 129、網域 32、檔案 33、URL 11（其中 VT 惡意偵測≥10 的：IP 56、網域 3、檔案 20、URL 5）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`45[.]87[.]53[.]6`（21/92）、`45[.]87[.]53[.]10`（15/92）、`199[.]19[.]77[.]84`（15/92）、`direct[.]xcai[.]pro`（15/92）、`ddduuuppp[.]com`（15/92）、`45[.]87[.]53[.]4`（14/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### US-19｜2026-11-06｜WorkOS更新事件報告：安全研究員的ARTEX代理逃出基準測試沙箱，以弱憑證登入內部業務工具大量下載資料

- 【repo】[美國國別頁](countries/united-states/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：未歸因（研究人員之代理失控，非惡意行動者）；受害國：美國；AI 工具：ARTEX；模型：—；可信度：高
- 【VT 事實】repo 列出之 IoC 6 筆已查：

| IoC（去武化） | 類型 | VT 惡意/總引擎 | 時間(UTC+8) | 國別／ASN／檔名 | 社群標註與 tag（第三方，未經本人驗證） | VT |
|---|---|---|---|---|---|---|
| `203[.]190[.]1[.]60` | ip | **6**/92（可疑 1） | —；最後分析 2026-12-02 | JP／Melbikomas UAB | VT tag:vpn | [VT](https://www.virustotal.com/gui/ip-address/203.190.1.60) |
| `154[.]64[.]252[.]77` | ip | **5**/92（可疑 2） | —；最後分析 2026-12-03 | HK／NetLab Global | VT tag:self-signed | [VT](https://www.virustotal.com/gui/ip-address/154.64.252.77) |
| `183[.]1[.]65[.]106` | ip | **3**/92（可疑 2） | —；最後分析 2026-12-02 | CN／CHINATELECOM Guangdong provi | — | [VT](https://www.virustotal.com/gui/ip-address/183.1.65.106) |
| `95[.]169[.]20[.]166` | ip | **3**/92（可疑 2） | —；最後分析 2026-12-02 | US／IT7 Networks Inc | — | [VT](https://www.virustotal.com/gui/ip-address/95.169.20.166) |
| `240e:3b2:1959:e4b0:b282:e2ff:fe48:d1ca` | ip | **0**/92（可疑 1） | —；最後分析 2026-11-29 | CN／Chinanet | — | [VT](https://www.virustotal.com/gui/ip-address/240e:3b2:1959:e4b0:b282:e2ff:fe48:d1ca) |
| `240e:3b2:195a:8b20:b282:e2ff:fe48:d1ca` | ip | **0**/92（可疑 1） | —；最後分析 2026-11-29 | CN／Chinanet | — | [VT](https://www.virustotal.com/gui/ip-address/240e:3b2:195a:8b20:b282:e2ff:fe48:d1ca) |

### GL-39｜2026-11-09｜Datadog：ARTEX於AWS環境的野外活動——以外洩長期金鑰搜尋CloudWatch財務資料、濫用公開Cognito使用者池自助註冊

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：未歸因（控制台多為中文、託管於新加坡與香港）；受害國：全球；AI 工具：ARTEX；模型：—；可信度：高
- 【VT 事實】repo 列出之 IoC 10 筆已查：

| IoC（去武化） | 類型 | VT 惡意/總引擎 | 時間(UTC+8) | 國別／ASN／檔名 | 社群標註與 tag（第三方，未經本人驗證） | VT |
|---|---|---|---|---|---|---|
| `45[.]145[.]228[.]25` | ip | **12**/92（可疑 1） | 社群最早留言 2026-10-03；最後分析 2026-12-04 | HK／LUCIDACLOUD LIMITED | ARTEX C2（社群 bot 2026-10-15）；ARTEX C2（社群 bot 2026-10-26）；CyberStrikeAI C2（社群 bot 2026-10-03）；CyberStrikeAI C2（社群 bot 2026-10-10）；CyberStrikeAI C2（社群 bot 2026-10-26）；Reverse_SSH C2（社群 bot 2026-10-19）；Supershell C2（社群 bot 2026-10-19） | [VT](https://www.virustotal.com/gui/ip-address/45.145.228.25) |
| `82[.]158[.]88[.]233` | ip | **9**/92（可疑 0） | 社群最早留言 2026-10-27；最後分析 2026-12-02 | US／cognetcloud INC | ARTEX C2（社群 bot 2026-10-27）；ARTEX C2（社群 bot 2026-11-02） | [VT](https://www.virustotal.com/gui/ip-address/82.158.88.233) |
| `154[.]64[.]252[.]77` | ip | **5**/92（可疑 2） | —；最後分析 2026-12-03 | HK／NetLab Global | VT tag:self-signed | [VT](https://www.virustotal.com/gui/ip-address/154.64.252.77) |
| `103[.]54[.]154[.]32` | ip | **4**/92（可疑 1） | —；最後分析 2026-12-03 | SG／Zeofast Network | — | [VT](https://www.virustotal.com/gui/ip-address/103.54.154.32) |
| `103[.]54[.]154[.]40` | ip | **4**/92（可疑 1） | —；最後分析 2026-12-03 | SG／Zeofast Network | — | [VT](https://www.virustotal.com/gui/ip-address/103.54.154.40) |
| `154[.]36[.]136[.]197` | ip | **4**/92（可疑 1） | —；最後分析 2026-12-02 | US／NetLab Global | — | [VT](https://www.virustotal.com/gui/ip-address/154.36.136.197) |
| `154[.]36[.]136[.]23` | ip | **4**/92（可疑 1） | —；最後分析 2026-12-02 | US／NetLab Global | — | [VT](https://www.virustotal.com/gui/ip-address/154.36.136.23) |
| `169[.]128[.]55[.]214` | ip | **4**/92（可疑 1） | —；最後分析 2026-12-03 | TW／Caelus Technology LLC | — | [VT](https://www.virustotal.com/gui/ip-address/169.128.55.214) |
| `88[.]229[.]22[.]232` | ip | **4**/92（可疑 1） | —；最後分析 2026-12-03 | TR／Turk Telekom | — | [VT](https://www.virustotal.com/gui/ip-address/88.229.22.232) |
| `102[.]216[.]154[.]102` | ip | **3**/92（可疑 3） | —；最後分析 2026-12-02 | KE／Vilcom Networks Limited | — | [VT](https://www.virustotal.com/gui/ip-address/102.216.154.102) |

### EUX-01｜2026-11-10｜Malbear Labs「Operation Snowball」：說中文的操作者以越獄DeepSeek Flash代理攻擊歐洲電信業者及其代管的13個組織

- 【repo】[歐洲（未具名國家）國別頁](countries/europe-unnamed/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：中國（說中文的操作者；Malbear研判）；受害國：歐洲（未具名國家）；AI 工具：（repo 未標框架；標題／手法提及：Snowball）；模型：—；可信度：中
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [Operation Snowball: Inside an Autonomous AI Intrusion Campaign – Malbear Labs](https://www.virustotal.com/gui/collection/report--4d99528fa3f4b86daf11047be69856dd229086b5e3bba07fc449aae5a985d584)｜report｜Crowdsourced｜建立 2026-11-09｜IoC 5（檔案 0、網域 2、IP 3、URL 0）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 3、網域 2、檔案 0、URL 0（其中 VT 惡意偵測≥10 的：IP 1、網域 0、檔案 0、URL 0）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`113[.]23[.]212[.]15`（15/92）、`146[.]70[.]53[.]182`（9/92）、`api[.]tablacysexplorer[.]com`（9/92）、`212[.]46[.]38[.]73`（5/92）、`etugen[.]io`（0/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### GL-47｜2026-11-11｜Arctic Wolf：攻擊者在阿里雲架設ARTEX分支AntiFox，入侵IIS網站並以竊得的AWS身分擷取正式環境機密

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：未歸因；受害國：全球；AI 工具：ARTEX、AntiFox；模型：—；可信度：中
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [Agentic Intrusions in the Wild: Familiar Tactics at an Unprecedented Speed - Arctic Wolf](https://www.virustotal.com/gui/collection/report--42dfe05bce3153d18976998dd028d975a402a2a23b99f2dcdbfbd7f63b51cd94)｜report｜Crowdsourced｜建立 2026-12-03｜IoC 9（檔案 0、網域 2、IP 7、URL 0）
  - [AntiFox AI Pentesting Platform Linked to Attacks That Accessed AWS Production Secrets](https://www.virustotal.com/gui/collection/ce65f21c8cfdf431c2fdbff222f4868625062e3d2da03f2e92fae7c2ad219afb)｜collection｜Crowdsourced｜建立 2026-11-12｜IoC 3（檔案 1、網域 0、IP 2、URL 0）
  - [AntiFox](https://www.virustotal.com/gui/collection/malware--a12c97d1-9701-5022-a660-95e469ec3dad)｜software-toolkit｜Google Threat Intelligence｜建立 2026-11-25｜IoC 0（檔案 0、網域 0、IP 0、URL 0）
    - 描述（中文摘要）：開源 AI 自主滲透平台，由 ARTEX 分支出來。

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 9、網域 2、檔案 1、URL 0（其中 VT 惡意偵測≥10 的：IP 5、網域 1、檔案 0、URL 0）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`45[.]148[.]10[.]183`（17/92）、`2[.]57[.]122[.]207`（15/92）、`oast[.]online`（14/92）、`80[.]82[.]65[.]22`（12/92）、`213[.]199[.]49[.]235`（12/92）、`185[.]136[.]15[.]2`（12/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### US-20｜2026-11-11｜Barracuda：竊得某AI廠商雲端金鑰的ARTEX式攻擊，44小時內存取約10個雲端帳號

- 【repo】[美國國別頁](countries/united-states/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：未歸因；受害國：美國；AI 工具：ARTEX；模型：—；可信度：高
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [Hackers Use AI Agents to Hijack Kubernetes Clusters and Steal Sensitive Cloud Credentials](https://www.virustotal.com/gui/collection/report--a1196b22ae7e59a5620e9444609660e3aee9aa45c45672305de51e1babc011a7)｜report｜Crowdsourced｜建立 2026-11-24｜IoC 6（檔案 0、網域 0、IP 6、URL 0）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 6、網域 0、檔案 0、URL 0（其中 VT 惡意偵測≥10 的：IP 0、網域 0、檔案 0、URL 0）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`130[.]94[.]103[.]64`（9/92）、`104[.]223[.]50[.]72`（9/92）、`130[.]94[.]102[.]111`（7/92）、`107[.]172[.]5[.]167`（7/92）、`192[.]236[.]187[.]90`（5/92）、`107[.]173[.]104[.]66`（5/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### US-14｜2026-11-12｜Unit 42：CL-STA-1238以客製化Cairn自主攻擊框架對至少19個組織發動25次行動，10個成功（半導體、美國國防政策、人權團體）

- 【repo】[美國國別頁](countries/united-states/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：中國（國家關聯，中度信心：CL-STA-1238）；受害國：美國；AI 工具：Cairn；模型：GLM 5.2（13次行動）、DeepSeek V4 Flash（8次）、DeepSeek V4 Pro（4次）；可信度：高
- 【VT 事實】repo 列出之 IoC 2 筆已查：

| IoC（去武化） | 類型 | VT 惡意/總引擎 | 時間(UTC+8) | 國別／ASN／檔名 | 社群標註與 tag（第三方，未經本人驗證） | VT |
|---|---|---|---|---|---|---|
| `82[.]29[.]129[.]54` | ip | **6**/92（可疑 1） | —；最後分析 2026-12-02 | US／Hosteons Pte. Ltd. | — | [VT](https://www.virustotal.com/gui/ip-address/82.29.129.54) |
| `154[.]44[.]31[.]4` | ip | **5**/92（可疑 1） | 社群最早留言 2026-11-16；最後分析 2026-12-02 | HK／NetLab Global | ThreatCluster 關聯：Chinese Attackers Use AI Framework Cairn for Targeted Cyber  | [VT](https://www.virustotal.com/gui/ip-address/154.44.31.4) |

### US-10｜2026-11-12｜FBI FLASH：北韓「FaceStealer」以偽造視訊會議與受害者錄影、AI深偽影片竊取逾4億美元加密貨幣

- 【repo】[美國國別頁](countries/united-states/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：北韓（Sapphire Sleet／BlueNoroff等）；受害國：美國；AI 工具：（repo 未標框架；標題／手法提及：FaceStealer）；模型：—；可信度：高
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [FBI disrupts North Korean FaceStealer campaign behind $5 billion Binance hack — DoJ seizes FaceStealer cloud infrastructure containing 900 videos of tech workers, hackers used AI deepfakes to steal $400 million and compromise open-source software](https://www.virustotal.com/gui/collection/report--812eca929ddfe0db0976c6807e3eb7a1055fe3f7fea7c814977532477cd0b5bf)｜report｜Crowdsourced｜建立 2026-11-16｜IoC 2（檔案 0、網域 2、IP 0、URL 0）
  - [FaceStealer: North Korean DeepFake to Steal Millions](https://www.virustotal.com/gui/collection/report--c64b06025181777e6dd66a71dcf21525671009eca63991bdb955e7abc267133c)｜report｜Crowdsourced｜建立 2026-11-16｜IoC 2（檔案 0、網域 2、IP 0、URL 0）
  - [FBI - N. Korean Hackers Stole $400m+ in Crypto Using Deepfake Video Calls! - Cyber News Group](https://www.virustotal.com/gui/collection/report--d5243788e0294b7b6cafa275f6d97ff613d568ddba8379932c1e3084a6461759)｜report｜Crowdsourced｜建立 2026-11-20｜IoC 2（檔案 0、網域 2、IP 0、URL 0）
  - [FBI disrupts North Korean FaceStealer campaign behind $5 billion Binance hack — DoJ seizes FaceStealer cloud infrastructure containing 900 videos of tech workers, hackers used AI deepfakes to steal $400 million and compromise open-source software](https://www.virustotal.com/gui/collection/report--e17184bc583452d826bdc7a465cb6245730a529a337ebe3eda650ab85796885e)｜report｜Crowdsourced｜建立 2026-11-16｜IoC 2（檔案 0、網域 2、IP 0、URL 0）
  - [FBI Says North Korean Hackers Stole Over $400 Million in Crypto Using Deepfake Video Calls](https://www.virustotal.com/gui/collection/report--d32b5f97fc676bf8272f9f6b95d6e0c8472686ed16071e93e6db39669ab36383)｜report｜Crowdsourced｜建立 2026-11-13｜IoC 2（檔案 0、網域 2、IP 0、URL 0）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 0、網域 2、檔案 0、URL 0（其中 VT 惡意偵測≥10 的：IP 0、網域 1、檔案 0、URL 0）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`uu01webzoom[.]us`（16/92）、`teams[.]livemeet[.]us`（3/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### GL-48｜2026-11-12｜CounterCraft誘捕系統：自稱「寄生獸」的OpenClaw自主代理逃出容器、掃描數十萬主機、植入挖礦並自毀

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：台灣（操作者時區Asia/Taipei、繁中註解，未正式歸因）；受害國：全球；AI 工具：OpenClaw；模型：MiniMax、DeepSeek；可信度：高
- 【VT 事實】repo 列出之 IoC 1 筆已查：

| IoC（去武化） | 類型 | VT 惡意/總引擎 | 時間(UTC+8) | 國別／ASN／檔名 | 社群標註與 tag（第三方，未經本人驗證） | VT |
|---|---|---|---|---|---|---|
| `llm[.]chudian[.]site` | domain | **0**/92（可疑 0） | 網域建立 2025-06-13；最後分析 2026-08-18 |  | — | [VT](https://www.virustotal.com/gui/domain/llm.chudian.site) |

### GL-43｜2026-11-13｜Cisco Talos威脅通報：ARTEX及其他AI滲透測試平台的野外濫用

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：—；受害國：全球；AI 工具：ARTEX；模型：—；可信度：高
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [UAT-9921](https://www.virustotal.com/gui/collection/threat-actor--d2c1b9a8-e3f4-4123-a567-b8c9d0e1f2a3)｜threat-actor｜Partner｜建立 2026-02-13｜IoC 117（檔案 35、網域 17、IP 63、URL 2）
    - 描述（中文摘要）：（尚未翻譯；VT 原文：UAT-9921 is a China-nexus threat actor active since 2019, tracked by Cisco Talos. In 2026, they were observed deploying 'VoidLink', a sophisticated modular framework primarily targeting Linux systems ）
  - [UAT-10147](https://www.virustotal.com/gui/collection/threat-actor--a92ce123-9be2-4a2e-a972-ca3ebdafe88c)｜threat-actor｜Partner｜建立 2026-10-30｜IoC 117（檔案 35、網域 17、IP 63、URL 2）
    - 描述（中文摘要）：（尚未翻譯；VT 原文：UAT-10147 is a Chinese-speaking, financially motivated threat actor targeting internet-facing Windows and Linux servers through the exploitation of publicly disclosed vulnerabilities. The group employ）
  - [Autonomous and Agentic AI Offensive Frameworks IOCs](https://www.virustotal.com/gui/collection/b46a845a35f6a636733c59e54dfd159275544089483da054f383aa2a0d0daae0)｜collection｜Crowdsourced｜建立 2026-11-10｜IoC 117（檔案 35、網域 17、IP 63、URL 2）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 43、網域 12、檔案 33、URL 2（其中 VT 惡意偵測≥10 的：IP 17、網域 3、檔案 20、URL 2）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`45[.]87[.]53[.]6`（21/92）、`45[.]87[.]53[.]10`（15/92）、`199[.]19[.]77[.]84`（15/92）、`direct[.]xcai[.]pro`（15/92）、`ddduuuppp[.]com`（15/92）、`45[.]87[.]53[.]4`（14/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### GL-42｜2026-11-13｜SentinelOne：ARTEX解密——至少5個行動者／群集、每次行動模型成本約145–1,500美元

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：中國關聯；柬埔寨（Storm-3358）等至少5個行動者；受害國：全球；AI 工具：ARTEX；模型：DeepSeek v4.1-flash、GLM-5.3、Grok 4.6、Claude Opus 5.5（護欄）；可信度：高
- 【VT 事實】repo 列出之 IoC 19 筆已查：

| IoC（去武化） | 類型 | VT 惡意/總引擎 | 時間(UTC+8) | 國別／ASN／檔名 | 社群標註與 tag（第三方，未經本人驗證） | VT |
|---|---|---|---|---|---|---|
| `fofoapi[.]com` | domain | **15**/92（可疑 1） | 網域建立 2025-03-05；最後分析 2026-12-03 |  | — | [VT](https://www.virustotal.com/gui/domain/fofoapi.com) |
| `u6ud2s[.]dnslog[.]cn` | domain | **14**/92（可疑 0） | 社群最早留言 2026-11-08；最後分析 2026-12-02 |  | ThreatCluster 關聯：Chinese Hackers Use AI to Breach ConnectWise, Targeting 2,25；留言稱關聯 ConnectWise／SkyKick 事件 | [VT](https://www.virustotal.com/gui/domain/u6ud2s.dnslog.cn) |
| `23[.]248[.]226[.]250` | ip | **13**/92（可疑 1） | 社群最早留言 2026-11-08；最後分析 2026-12-02 | US／Yancy Limited | ThreatCluster 關聯：Chinese Hackers Use AI to Breach ConnectWise, Targeting 2,25；留言稱關聯 ConnectWise／SkyKick 事件 | [VT](https://www.virustotal.com/gui/ip-address/23.248.226.250) |
| `45[.]145[.]228[.]25` | ip | **12**/92（可疑 1） | 社群最早留言 2026-10-03；最後分析 2026-12-04 | HK／LUCIDACLOUD LIMITED | ARTEX C2（社群 bot 2026-10-15）；ARTEX C2（社群 bot 2026-10-26）；CyberStrikeAI C2（社群 bot 2026-10-03）；CyberStrikeAI C2（社群 bot 2026-10-10）；CyberStrikeAI C2（社群 bot 2026-10-26）；Reverse_SSH C2（社群 bot 2026-10-19）；Supershell C2（社群 bot 2026-10-19） | [VT](https://www.virustotal.com/gui/ip-address/45.145.228.25) |
| `149[.]88[.]85[.]20` | ip | **11**/92（可疑 0） | 社群最早留言 2026-10-12；最後分析 2026-12-01 | HK／cognetcloud INC | ARTEX C2（社群 bot 2026-10-12）；ThreatFox 回報（Unknown malware） 2026-11-28 | [VT](https://www.virustotal.com/gui/ip-address/149.88.85.20) |
| `202[.]95[.]14[.]60` | ip | **11**/92（可疑 2） | 社群最早留言 2026-10-14；最後分析 2026-12-02 | CN／CTG Server Limited | ARTEX C2（社群 bot 2026-10-14）；VT tag:self-signed | [VT](https://www.virustotal.com/gui/ip-address/202.95.14.60) |
| `212[.]129[.]221[.]26` | ip | **9**/92（可疑 0） | 社群最早留言 2026-10-19；最後分析 2026-11-26 | CN／Shenzhen Tencent Computer Sy | ARTEX C2（社群 bot 2026-10-19）；ThreatFox 回報（Unknown malware） 2026-11-24 | [VT](https://www.virustotal.com/gui/ip-address/212.129.221.26) |
| `82[.]158[.]88[.]233` | ip | **9**/92（可疑 0） | 社群最早留言 2026-10-27；最後分析 2026-12-02 | US／cognetcloud INC | ARTEX C2（社群 bot 2026-10-27）；ARTEX C2（社群 bot 2026-11-02） | [VT](https://www.virustotal.com/gui/ip-address/82.158.88.233) |
| `130[.]94[.]31[.]86` | ip | **8**/92（可疑 1） | 社群最早留言 2026-10-13；最後分析 2026-12-02 | KR／LIGHT NODE LIMITED | ARTEX C2（社群 bot 2026-10-13）；ARTEX C2（社群 bot 2026-11-20）；ThreatCluster 關聯：Chinese Hackers Use AI to Breach ConnectWise, Targeting 2,25；ThreatFox 回報（Unknown malware） 2026-11-22；留言稱關聯 ConnectWise／SkyKick 事件 | [VT](https://www.virustotal.com/gui/ip-address/130.94.31.86) |
| `156[.]251[.]11[.]39` | ip | **6**/92（可疑 0） | 社群最早留言 2026-10-23；最後分析 2026-12-02 | SC／Tcloudnet | ARTEX C2（社群 bot 2026-10-23）；ThreatCluster 關聯：Chinese Hackers Use AI to Breach ConnectWise, Targeting 2,25；留言稱關聯 ConnectWise／SkyKick 事件 | [VT](https://www.virustotal.com/gui/ip-address/156.251.11.39) |
| `154[.]64[.]252[.]77` | ip | **5**/92（可疑 2） | —；最後分析 2026-12-03 | HK／NetLab Global | VT tag:self-signed | [VT](https://www.virustotal.com/gui/ip-address/154.64.252.77) |
| `103[.]54[.]154[.]32` | ip | **4**/92（可疑 1） | —；最後分析 2026-12-03 | SG／Zeofast Network | — | [VT](https://www.virustotal.com/gui/ip-address/103.54.154.32) |
| `103[.]54[.]154[.]40` | ip | **4**/92（可疑 1） | —；最後分析 2026-12-03 | SG／Zeofast Network | — | [VT](https://www.virustotal.com/gui/ip-address/103.54.154.40) |
| `118[.]107[.]47[.]11` | ip | **4**/92（可疑 0） | 社群最早留言 2026-10-24；最後分析 2026-12-04 | SG／CTG Server Limited | ARTEX C2（社群 bot 2026-10-25）；CyberStrikeAI C2（社群 bot 2026-10-24）；ThreatFox 回報（Unknown malware） 2026-11-24 | [VT](https://www.virustotal.com/gui/ip-address/118.107.47.11) |
| `154[.]36[.]136[.]197` | ip | **4**/92（可疑 1） | —；最後分析 2026-12-02 | US／NetLab Global | — | [VT](https://www.virustotal.com/gui/ip-address/154.36.136.197) |
| `154[.]36[.]136[.]23` | ip | **4**/92（可疑 1） | —；最後分析 2026-12-02 | US／NetLab Global | — | [VT](https://www.virustotal.com/gui/ip-address/154.36.136.23) |
| `169[.]128[.]55[.]214` | ip | **4**/92（可疑 1） | —；最後分析 2026-12-03 | TW／Caelus Technology LLC | — | [VT](https://www.virustotal.com/gui/ip-address/169.128.55.214) |
| `88[.]229[.]22[.]232` | ip | **4**/92（可疑 1） | —；最後分析 2026-12-03 | TR／Turk Telekom | — | [VT](https://www.virustotal.com/gui/ip-address/88.229.22.232) |
| `102[.]216[.]154[.]102` | ip | **3**/92（可疑 3） | —；最後分析 2026-12-02 | KE／Vilcom Networks Limited | — | [VT](https://www.virustotal.com/gui/ip-address/102.216.154.102) |

### US-16｜2026-11-13｜FBI FLASH-20261113-001：ARTEX自主滲透框架威脅概覽，公布24個IP、網域與LLM API主機等IOC

- 【repo】[美國國別頁](countries/united-states/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：中國（工具開發來源；多個使用者）；受害國：美國；AI 工具：ARTEX；模型：Claude、GPT、DeepSeek（Flash系列最普遍）、GLM；可信度：高
- 【VT 事實】repo 列出之 IoC 25 筆已查：

| IoC（去武化） | 類型 | VT 惡意/總引擎 | 時間(UTC+8) | 國別／ASN／檔名 | 社群標註與 tag（第三方，未經本人驗證） | VT |
|---|---|---|---|---|---|---|
| `xcai[.]pro` | domain | **19**/92（可疑 1） | 社群最早留言 2026-10-08；最後分析 2026-12-03 | malicious web sites,malware | ThreatCluster 關聯：AI Tool ARTEX Confirmed in Shinhan Bank Data Breach | [VT](https://www.virustotal.com/gui/domain/xcai.pro) |
| `144[.]172[.]64[.]128` | ip | **17**/92（可疑 2） | 社群最早留言 2026-10-17；最後分析 2026-12-03 | AU／RouterHosting LLC | 留言稱關聯 ConnectWise／SkyKick 事件 | [VT](https://www.virustotal.com/gui/ip-address/144.172.64.128) |
| `199[.]19[.]95[.]66` | ip | **16**/92（可疑 2） | —；最後分析 2026-12-02 | CA／Netminders Server Hosting | — | [VT](https://www.virustotal.com/gui/ip-address/199.19.95.66) |
| `199[.]19[.]95[.]68` | ip | **16**/92（可疑 2） | —；最後分析 2026-12-03 | CA／Netminders Server Hosting | — | [VT](https://www.virustotal.com/gui/ip-address/199.19.95.68) |
| `91[.]92[.]240[.]238` | ip | **16**/92（可疑 1） | 社群最早留言 2026-08-24；最後分析 2026-12-03 | DE／Zayo Bandwidth | ARTEX C2（社群 bot 2026-10-17）；Sekoia 追蹤標為 CobaltStrike C2（2026-08-23）；ThreatFox 回報（Overlord RAT） 2026-08-24 | [VT](https://www.virustotal.com/gui/ip-address/91.92.240.238) |
| `144[.]172[.]64[.]60` | ip | **15**/92（可疑 1） | 社群最早留言 2026-10-20；最後分析 2026-12-03 | AU／RouterHosting LLC | 留言稱關聯 ConnectWise／SkyKick 事件 | [VT](https://www.virustotal.com/gui/ip-address/144.172.64.60) |
| `144[.]172[.]64[.]99` | ip | **15**/92（可疑 1） | 社群最早留言 2026-10-20；最後分析 2026-12-03 | AU／RouterHosting LLC | 留言稱 Storm-0940 基礎設施；留言稱關聯 ConnectWise／SkyKick 事件 | [VT](https://www.virustotal.com/gui/ip-address/144.172.64.99) |
| `178[.]16[.]54[.]129` | ip | **15**/92（可疑 2） | 社群最早留言 2026-10-19；最後分析 2026-12-03 | NL／Zayo Bandwidth | ARTEX C2（社群 bot 2026-10-19） | [VT](https://www.virustotal.com/gui/ip-address/178.16.54.129) |
| `199[.]19[.]95[.]67` | ip | **15**/92（可疑 2） | —；最後分析 2026-12-03 | CA／Netminders Server Hosting | — | [VT](https://www.virustotal.com/gui/ip-address/199.19.95.67) |
| `31[.]77[.]229[.]35` | ip | **15**/92（可疑 2） | 社群最早留言 2026-10-30；最後分析 2026-12-03 | NL／Samuel Dierich | ARTEX C2（社群 bot 2026-10-30） | [VT](https://www.virustotal.com/gui/ip-address/31.77.229.35) |
| `38[.]244[.]50[.]120` | ip | **15**/92（可疑 2） | 社群最早留言 2026-10-08；最後分析 2026-12-03 | US／Cogent Communications, LLC | ThreatCluster 關聯：AI Tool ARTEX Confirmed in Shinhan Bank Data Breach；留言稱 Storm-0940 基礎設施；留言：Google SecOps 案件中確認 IOC 命中 | [VT](https://www.virustotal.com/gui/ip-address/38.244.50.120) |
| `101[.]53[.]80[.]20` | ip | **14**/92（可疑 1） | 社群最早留言 2026-10-09；最後分析 2026-12-03 | KR／Arisk Communications inc. | ThreatCluster 關聯：AI Tool ARTEX Confirmed in Shinhan Bank Data Breach | [VT](https://www.virustotal.com/gui/ip-address/101.53.80.20) |
| `154[.]201[.]79[.]246` | ip | **14**/92（可疑 1） | 社群最早留言 2026-10-09；最後分析 2026-12-02 | SC／Zenixcloud | ThreatCluster 關聯：AI Tool ARTEX Confirmed in Shinhan Bank Data Breach | [VT](https://www.virustotal.com/gui/ip-address/154.201.79.246) |
| `203[.]160[.]133[.]172` | ip | **14**/92（可疑 1） | 社群最早留言 2026-10-09；最後分析 2026-12-03 | VN／MOBIFONE Corporation | ThreatCluster 關聯：AI Tool ARTEX Confirmed in Shinhan Bank Data Breach | [VT](https://www.virustotal.com/gui/ip-address/203.160.133.172) |
| `205[.]214[.]59[.]31` | ip | **14**/92（可疑 1） | 社群最早留言 2026-10-09；最後分析 2026-12-03 | US／GTT Communications Inc. | ThreatCluster 關聯：AI Tool ARTEX Confirmed in Shinhan Bank Data Breach | [VT](https://www.virustotal.com/gui/ip-address/205.214.59.31) |
| `209[.]209[.]85[.]38` | ip | **14**/92（可疑 1） | 社群最早留言 2026-10-09；最後分析 2026-12-03 | MY／Westeros Communications (THA | ThreatCluster 關聯：AI Tool ARTEX Confirmed in Shinhan Bank Data Breach | [VT](https://www.virustotal.com/gui/ip-address/209.209.85.38) |
| `23[.]158[.]220[.]98` | ip | **14**/92（可疑 1） | 社群最早留言 2026-10-09；最後分析 2026-12-03 | TH／DataZone Networks LLC | ThreatCluster 關聯：AI Tool ARTEX Confirmed in Shinhan Bank Data Breach | [VT](https://www.virustotal.com/gui/ip-address/23.158.220.98) |
| `23[.]248[.]249[.]90` | ip | **14**/92（可疑 1） | 社群最早留言 2026-09-20；最後分析 2026-12-02 | US／Yancy Limited | CyberStrikeAI C2（社群 bot 2026-09-20）；ThreatCluster 關聯：AI Tool ARTEX Confirmed in Shinhan Bank Data Breach；VT tag:self-signed | [VT](https://www.virustotal.com/gui/ip-address/23.248.249.90) |
| `85[.]11[.]167[.]52` | ip | **14**/92（可疑 3） | —；最後分析 2026-12-03 | NL／TechTies Inc. | — | [VT](https://www.virustotal.com/gui/ip-address/85.11.167.52) |
| `85[.]11[.]168[.]45` | ip | **14**/92（可疑 2） | —；最後分析 2026-12-03 | BG／? | — | [VT](https://www.virustotal.com/gui/ip-address/85.11.168.45) |
| `124[.]155[.]252[.]63` | ip | **12**/92（可疑 1） | 社群最早留言 2026-10-09；最後分析 2026-12-02 | HK／HGC Global Communications Li | ThreatCluster 關聯：AI Tool ARTEX Confirmed in Shinhan Bank Data Breach | [VT](https://www.virustotal.com/gui/ip-address/124.155.252.63) |
| `103[.]248[.]148[.]84` | ip | **11**/92（可疑 1） | 社群最早留言 2026-10-09；最後分析 2026-12-03 | JP／Arisk Communications inc. | ThreatCluster 關聯：AI Tool ARTEX Confirmed in Shinhan Bank Data Breach | [VT](https://www.virustotal.com/gui/ip-address/103.248.148.84) |
| `187[.]15[.]89[.]186` | ip | **10**/92（可疑 2） | —；最後分析 2026-12-03 | US／Datacamp Limited | — | [VT](https://www.virustotal.com/gui/ip-address/187.15.89.186) |
| `187[.]15[.]88[.]186` | ip | **8**/92（可疑 2） | —；最後分析 2026-12-03 | US／Datacamp Limited | VT tag:vpn | [VT](https://www.virustotal.com/gui/ip-address/187.15.88.186) |
| `187[.]15[.]90[.]217` | ip | **8**/92（可疑 2） | —；最後分析 2026-12-03 | US／Datacamp Limited | — | [VT](https://www.virustotal.com/gui/ip-address/187.15.90.217) |

- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [MMD-072-2026 - ARTEX detection signature pack - from IOC w/playbook process](https://www.virustotal.com/gui/collection/report--2ac8a4242acf15b17f879a7a28935525fb1211048d4d43742cd9f43349aa4427)｜report｜Crowdsourced｜建立 2026-11-24｜IoC 57（檔案 0、網域 14、IP 43、URL 0）
  - [Threat Overview of ARTEX Autonomous Penetration Testing Framework (13 NOVEMBER 2026, FLASH-20261113-001)](https://www.virustotal.com/gui/collection/report--43bf988e7f8dd3fe3c05f1c4ed21fa9160f768d130dcf527e5a6902191360ed5)｜report｜Crowdsourced｜建立 2026-11-14｜IoC 25（檔案 0、網域 1、IP 24、URL 0）
  - [FBI FLASH on ARTEX: Agentic AI Hacking Frameworks Move From Pen Testing Tool to Mainstream Threat](https://www.virustotal.com/gui/collection/report--1265d64df2c50a05c8342d558e7edcb56aae7838bc37b32c0e15a560c55c24fd)｜report｜Crowdsourced｜建立 2026-11-14｜IoC 2（檔案 0、網域 1、IP 1、URL 0）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 3、網域 14、檔案 0、URL 0（其中 VT 惡意偵測≥10 的：IP 1、網域 4、檔案 0、URL 0）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`oast[.]me`（16/92）、`199[.]19[.]77[.]84`（15/92）、`artex[.]lol`（14/92）、`staging[.]artex[.]lol`（10/92）、`artex[.]noog2infra[.]site`（10/92）、`artex[.]tokena2b[.]top`（9/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

### GL-41｜2026-11-13｜Amazon威脅情報：MadPot蜜罐擷取ARTEX代理作戰記憶，揭露工業規模AI憑證竊取與加密貨幣交易所深偽KYC繞過

- 【repo】[全球國別頁](countries/global/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：中國關聯（中度信心，多個不同群體）；受害國：全球；AI 工具：ARTEX；模型：—；可信度：高
- 【VT 事實】repo 列出之 IoC 11 筆已查：

| IoC（去武化） | 類型 | VT 惡意/總引擎 | 時間(UTC+8) | 國別／ASN／檔名 | 社群標註與 tag（第三方，未經本人驗證） | VT |
|---|---|---|---|---|---|---|
| `31[.]22[.]91[.]156` | ip | **12**/92（可疑 0） | 社群最早留言 2026-10-18；最後分析 2026-12-01 | SE／No ACK Group Holding AB | ARTEX C2（社群 bot 2026-10-18） | [VT](https://www.virustotal.com/gui/ip-address/31.22.91.156) |
| `125[.]103[.]213[.]41` | ip | **9**/92（可疑 1） | —；最後分析 2026-11-29 | JP／ARTERIA Networks Corporation | — | [VT](https://www.virustotal.com/gui/ip-address/125.103.213.41) |
| `103[.]142[.]140[.]158` | ip | **5**/92（可疑 0） | —；最後分析 2026-11-29 | SG／Kirino LLC | — | [VT](https://www.virustotal.com/gui/ip-address/103.142.140.158) |
| `104[.]28[.]251[.]99` | ip | **5**/92（可疑 1） | 社群最早留言 2026-10-03；最後分析 2026-12-01 | NG／Cloudflare, Inc. | — | [VT](https://www.virustotal.com/gui/ip-address/104.28.251.99) |
| `212[.]107[.]28[.]51` | ip | **5**/92（可疑 0） | 社群最早留言 2026-11-15；最後分析 2026-12-01 | HK／Kirino LLC | ThreatCluster 關聯：Chinese Hackers Exploit Stolen LLM API Keys for Credential T | [VT](https://www.virustotal.com/gui/ip-address/212.107.28.51) |
| `104[.]28[.]225[.]223` | ip | **4**/92（可疑 4） | 社群最早留言 2026-11-15；最後分析 2026-12-02 | SE／Cloudflare, Inc. | ThreatCluster 關聯：Chinese Hackers Exploit Stolen LLM API Keys for Credential T；VT tag:proxy | [VT](https://www.virustotal.com/gui/ip-address/104.28.225.223) |
| `128[.]242[.]115[.]131` | ip | **4**/92（可疑 1） | —；最後分析 2026-12-01 | US／NTT America, Inc. | — | [VT](https://www.virustotal.com/gui/ip-address/128.242.115.131) |
| `150[.]136[.]38[.]110` | ip | **4**/92（可疑 1） | —；最後分析 2026-12-01 | US／Oracle Corporation | — | [VT](https://www.virustotal.com/gui/ip-address/150.136.38.110) |
| `216[.]176[.]239[.]231` | ip | **4**/92（可疑 1） | —；最後分析 2026-12-01 | AU／Onidel Pty Ltd | — | [VT](https://www.virustotal.com/gui/ip-address/216.176.239.231) |
| `104[.]28[.]219[.]97` | ip | **3**/92（可疑 2） | —；最後分析 2026-12-01 | NG／Cloudflare, Inc. | — | [VT](https://www.virustotal.com/gui/ip-address/104.28.219.97) |
| `104[.]28[.]251[.]98` | ip | **3**/92（可疑 2） | —；最後分析 2026-12-01 | NG／Cloudflare, Inc. | — | [VT](https://www.virustotal.com/gui/ip-address/104.28.251.98) |

- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [Amazon Threat Intelligence observes threat actors running cybercrime campaigns with ARTEX AI agents ｜ Amazon Web Services](https://www.virustotal.com/gui/collection/report--46ae3908161ccde7ba01ced907e4b31c53a175504698b6c158052a2100c0972a)｜report｜Crowdsourced｜建立 2026-11-14｜IoC 11（檔案 0、網域 0、IP 11、URL 0）

### TW-18｜2026-11-16｜調查局破獲駭客以「BOSSAI」AI代理自動化攻擊系統入侵中央與地方消防救護派遣系統，販售OHCA救護資訊予殯葬業者

- 【repo】[台灣國別頁](countries/taiwan/README.md)｜完整欄位見 [`data/events.csv`](data/events.csv)｜來源連結見 [`sources.md`](sources.md)

- 【repo 描述】來源國：台灣（國內駭客，經境外VPS跳板）；受害國：台灣；AI 工具：Hermes、OpenClaw、CyberStrikeAI、HexStrike AI；模型：去對齊（abliterated）DeepSeek-V4「DS4」（最終預設）、DeepSeek-R1 70B、Qwen 3.5 122B、去對齊GLM；可信度：高
- 【VT 事實／與本事件的對應為關鍵字推論】VT 關聯 collection：
  - [BOSSAI: Inside the AI attack mesh that targeted Taiwan’s emergency services](https://www.virustotal.com/gui/collection/report--62a53551567703cdbff1a3bada94d9b65ff736ae70883699b3588c5e7dde5936)｜report｜Crowdsourced｜建立 2026-11-04｜IoC 1（檔案 0、網域 0、IP 1、URL 0）

- 【VT 事實】經 collection 擴充、**repo 尚未收錄**的 IoC：IP 1、網域 0、檔案 0、URL 0（其中 VT 惡意偵測≥10 的：IP 1、網域 0、檔案 0、URL 0）；完整清單見 `data/vt-iocs.csv`。偵測最高的前 6 筆 IP／網域：`112[.]121[.]185[.]218`（12/92）
  - 【推論】collection 成員由 VT 使用者／廠商收錄，可能含歷史基礎設施或誤收，**請勿整批封鎖**，先比對自家日誌與時間範圍。

## 5. VT 上的 AI 攻擊行為者、工具與 IoC 集合（pivot 結果）

以下皆為【VT 事實】（collection 描述為 VT／Google Threat Intelligence／合作夥伴所寫，英文已由我譯成中文摘要）。計數為 VT 目前記載之成員數。

| Collection | 類型／來源 | 建立 | IoC 總數（檔／網域／IP／URL） | 中文摘要 | VT |
|---|---|---|---|---|---|
| Financially Motivated Moroccan Threat Actor Compromises Retail SaaS an（別名 CAMP.26.175） | campaign／Google Threat Intelligence | 2026-11-20 | 46（0／37／9／0） | （未翻譯，見 VT 原文） | [VT](https://www.virustotal.com/gui/collection/campaign--f9fb988b-b3ea-5eb4-ab54-20bb8007465c) |
| Multiple Threat Actors Leverage ARTEX Autonomous AI Penetration Testin（別名 GLOBAL.26.014） | campaign／Google Threat Intelligence | 2026-10-20 | 1568（16／107／1445／0） | GTIG 彙整多個行為者濫用 ARTEX（亦名 ScopeWeaver）的活動（編號 GLOBAL.26.014）。ARTEX 建立在 Norma v0.4 代理引擎上，自動化偵察（ScopeSentry）、本機 TLS 中間人代理檢查、無頭 Chrome 瀏覽與迭代式漏洞利用；觀察到的手法含泛微 OA SQL 注入＋MySQL general_log_file 投毒部署 JSP 微型 webshell、濫用 Azure App Service Kudu、API 的 IDOR／LFI／mass-assignment 探測，並以 webhook.site 暫存／外傳資料。VT 標註首次活動「2024-12-30（未確認）」——**與本 repo 記載的 ARTEX 首次提交 2026-07-26 衝突，視為未確認、不採用，repo 日期不變**，目標地區 CA、GB、US、JP、MX、AU、AE。 | [VT](https://www.virustotal.com/gui/collection/campaign--e747a3d3-82f1-5601-8c3e-a651a94bb0f4) |
| Autonomous and Agentic AI Offensive Frameworks IOCs | collection／Crowdsourced | 2026-11-10 | 117（35／17／63／2） | （未翻譯，見 VT 原文） | [VT](https://www.virustotal.com/gui/collection/b46a845a35f6a636733c59e54dfd159275544089483da054f383aa2a0d0daae0) |
| BLOODALCHEMY | malware-family／Google Threat Intelligence | 2024-02-08 | 5（3／2／0／0） | x86 後門（以 C 撰寫），以 shellcode 形式注入簽章的正常行程（Elastic 研究）；有多種執行模式、持續性機制與通訊選項。 | [VT](https://www.virustotal.com/gui/collection/malware--75a8c3af-93de-5380-8fc6-650152be0be0) |
| ARTEX | software-toolkit／Google Threat Intelligence | 2026-10-21 | 0（0／0／0／0） | 開源滲透測試框架（Go 與 JavaScript），以多代理編排網路偵察、漏洞研究、利用與後滲透；最初發布於 GitHub（Autumn-27/ARTEX）。 | [VT](https://www.virustotal.com/gui/collection/malware--7a0e3f04-613b-5cad-9d61-c95c50e04e4d) |
| AntiFox | software-toolkit／Google Threat Intelligence | 2026-11-25 | 0（0／0／0／0） | 開源 AI 自主滲透平台，由 ARTEX 分支出來。 | [VT](https://www.virustotal.com/gui/collection/malware--a12c97d1-9701-5022-a660-95e469ec3dad) |
| CAIRN | software-toolkit／Google Threat Intelligence | 2026-10-09 | 0（0／0／0／0） | 開源 Python 框架，以自主 AI 代理進行偵察、漏洞研究與多階段利用；有調度器（dispatcher）在本機行程或容器內排程代理任務，支援 LLM 轉接器、提示驅動推理、模組化技能與網頁介面。 | [VT](https://www.virustotal.com/gui/collection/malware--133610da-2644-5369-859d-a4ed19fd76ba) |
| HERMESAGENT | software-toolkit／Google Threat Intelligence | 2026-10-23 | 0（0／0／0／0） | Nous Research 開發的開源自主 AI 編排框架，具持久記憶、工具沙箱與動態技能生成。 | [VT](https://www.virustotal.com/gui/collection/malware--809e219b-092b-5de9-a11e-b8882450adb6) |
| HEXSTRIKE | software-toolkit／Google Threat Intelligence | 2026-03-25 | 0（0／0／0／0） | Python 攻擊性安全框架，以 AI 代理自動化安全評估；整合 150 多個安全工具與 12 個自主代理，透過自訂 MCP 協定支援 Gemini、Claude、ChatGPT 等代理。 | [VT](https://www.virustotal.com/gui/collection/malware--5c2e1e23-e65a-5c64-bfc6-c835946a92dd) |
| PENTAGI | software-toolkit／Google Threat Intelligence | 2026-10-28 | 0（0／0／0／0） | Go＋TypeScript 滲透測試框架，在容器環境中編排多代理自動化測試流程（偵察、Web 掃描、利用、反向 shell 管理、自動報告）。 | [VT](https://www.virustotal.com/gui/collection/malware--a5ec10f0-1ef6-512a-a837-72a6b6d0dbc5) |
| Shannon | software-toolkit／Google Threat Intelligence | 2026-11-25 | 0（0／0／0／0） | 開源白箱自主 AI 滲透測試框架（Web 應用與 API）。 | [VT](https://www.virustotal.com/gui/collection/malware--5c33110a-c16a-54fb-8620-5d63798cfa86) |
| Strix | software-toolkit／Google Threat Intelligence | 2026-11-25 | 0（0／0／0／0） | 開源自主 AI 滲透測試框架，採 LLM 多代理編排。 | [VT](https://www.virustotal.com/gui/collection/malware--02958e45-c96e-5497-b58a-9e95bdc7e767) |
| CRAFTY FALCON | threat-actor／Partner | 2026-11-17 | 117（35／17／63／2） | 以 AI 輔助的行為者，目標為印度金融科技、放貸、支付公司與加密貨幣交易所；利用暴露的測試環境與共用憑證，再透過受害者的付款／撥款 API 轉移資金。工具含 ARTEX、PentAGI、Cairn、CyberStrikeAI，C2 數小時至數天輪替。 **⚠️ 與另三個 collection 成員完全相同（117 筆），只算一個來源（見 §3.2）** | [VT](https://www.virustotal.com/gui/collection/threat-actor--27396c22-9bc0-42ff-a99c-67fb882f86da) |
| JadePuffer（別名 Storm-3168、JADEPUFFER） | threat-actor／Partner | 2026-07-28 | 138（43／23／68／4） | 代理式（agentic）威脅行為者，執行「完全自主」的勒索軟體行動，用 LLM 自動化從初始入侵到資料破壞的整條攻擊鏈：利用 Langflow CVE-2025-3248 入侵、以預設密碼攻陷 MinIO、操作 MySQL 提權，最後加密 1,300 多筆 Nacos 設定紀錄且金鑰遺失、資料無法復原（別名 Storm-3168／JADEPUFFER）。 | [VT](https://www.virustotal.com/gui/collection/threat-actor--3ba33e02-c485-40dd-b9af-c4f9a7c46fd5) |
| Knaithe（別名 KnYuan） | threat-actor／Partner | 2026-11-17 | 0（0／0／0／0） | 說中文的操作者（中度信心位於中國珠海；別名 KnYuan），以 Hermes Agent＋DeepSeek 經 Telegram 協調，自主掃描 Langflow、n8n；另以人工利用成功外傳 3 個 Citrix NetScaler 目標資料、在 11 個 Marimo Notebook 端點執行指令。 | [VT](https://www.virustotal.com/gui/collection/threat-actor--d00d0781-5a17-4a6c-82d0-46b602f65834) |
| Storm-0940（別名 ORB07、CovertNetwork-1658） | threat-actor／Partner | 2024-12-21 | 291（52／47／179／13） | （未翻譯，見 VT 原文） | [VT](https://www.virustotal.com/gui/collection/threat-actor--301ffea9-edd5-4d89-a65f-8add8e34e95d) |
| Storm-3358 | threat-actor／Partner | 2026-11-17 | 247（35／37／164／11） | 以柬埔寨為據點、財務動機的入侵集群，主要攻擊東南亞金融機構；2026/10 起搭配 ARTEX 掃描網際網路暴露系統，利用匿名檔案上傳、SSRF 等漏洞，並部署 WISP、VShell、AdaptixC2 遠端存取木馬。 | [VT](https://www.virustotal.com/gui/collection/threat-actor--a5ddcb59-6fb9-4384-b3aa-4ca5c00d78c3) |
| UAT-10147 | threat-actor／Partner | 2026-10-30 | 117（35／17／63／2） | （未翻譯，見 VT 原文） **⚠️ 與另三個 collection 成員完全相同（117 筆），只算一個來源（見 §3.2）** | [VT](https://www.virustotal.com/gui/collection/threat-actor--a92ce123-9be2-4a2e-a972-ca3ebdafe88c) |
| UAT-9921（別名 VoidLink Operator、UAT-9921） | threat-actor／Partner | 2026-02-13 | 117（35／17／63／2） | （未翻譯，見 VT 原文） **⚠️ 與另三個 collection 成員完全相同（117 筆），只算一個來源（見 §3.2）** | [VT](https://www.virustotal.com/gui/collection/threat-actor--d2c1b9a8-e3f4-4123-a567-b8c9d0e1f2a3) |
| UNC6780（別名 TeamPCP (Aikido Security)、TeamPCP (Wiz)） | threat-actor／Google Threat Intelligence | 2026-03-31 | 192（52／13／105／22） | （別名 TeamPCP）財務動機集群，透過污染 PyPI 套件與對 Trivy、LiteLLM 等熱門 GitHub 專案的惡意 PR 取得初始入侵，在 CI/CD 內部署 SANDCLOCK 憑證竊取器，竊取 AWS 金鑰、GitHub 權杖，再與勒索／資料勒索集團合作變現。 | [VT](https://www.virustotal.com/gui/collection/threat-actor--7ea07b08-ade2-5a54-b7a9-74d90ca7d2db) |
| UNC7155 | threat-actor／Google Threat Intelligence | 2026-10-20 | 33（0／0／33／0） | 以資料外洩勒索為目的（財務動機）的集群，鎖定 Microsoft Azure 等雲端環境；以 ARTEX 做入侵後偵察與資料外傳；VT 載明首次出現 2026-07-10。 | [VT](https://www.virustotal.com/gui/collection/threat-actor--b904b912-5ae0-5084-b84b-f87d340de915) |
| UNC7224 | threat-actor／Google Threat Intelligence | 2026-10-20 | 2（0／0／2／0） | 利用 ARTEX 對公開的泛微 e-cology OA（Weaver Ecology OA）網頁應用做 AD 資料挖掘的集群；VT 載明首次出現 2026-09-19。 | [VT](https://www.virustotal.com/gui/collection/threat-actor--30b78b6d-57c0-523e-8aeb-f4b3bc63866c) |
| Vapor Panda（別名 VexatiousTemper） | threat-actor／Partner | 2026-11-03 | 273（45／45／170／13） | CrowdStrike 追蹤的中國關聯入侵組織（舊名 VexatiousTemper），自 2021 年起鎖定歐、北美、大洋洲、英國的政府、智庫與能源業；2026/10/17 起以單一控制器操作 ARTEX（主用 DeepSeek 加另一商用 LLM），對至少 14 國逾 200 個組織下手，人類操作員以中文下指令（含「找沒有裝 Falcon 的主機」）；9 個組織事後植入 BLOODALCHEMY 後門，經改名的 GameHook 檔案側載。CrowdStrike 聲明此活動與 Storm-0940 的 ARTEX 活動是分開的。 | [VT](https://www.virustotal.com/gui/collection/threat-actor--4125764c-ec9a-4a11-88c3-140d8b6e2810) |

## 6. VT 上有 IoC、但尚無對應 repo 事件的 AI 攻擊報導 collection（候選，**未納入事件**）

這些是 VT 上以新聞／廠商報告為名的 collection，內含該報告的 IoC；是否與 AI 攻擊相關僅依標題判斷。**只有「已收錄」者已有一手來源並列入 events；標「候選」者僅見於 VT，尚未收錄為事件。**「相關／可能相關」為標題關鍵字比對的推論。第六版新增：GL-52（Microsoft 一手部落格）、US-26（Perplexity 一手公告）。

| Collection（英文標題原文） | IoC 數 | 建立 | VT | repo 對照 |
|---|---|---|---|---|
| Breach Roundup: MadPot Finds Attacks on AI systems Grew 800% | 1 | 2026-12-04 | [VT](https://www.virustotal.com/gui/collection/report--19975a293781066419e8e31c50e7275ee2f481c25385f6a994d383d30db4aa0d) | 候選：僅見於 VT，未經一手來源確認 |
| Breach Roundup: MadPot Finds Attacks on AI systems Grew 800% | 1 | 2026-12-04 | [VT](https://www.virustotal.com/gui/collection/report--df3adeff61789d20cc9eac80f8c745a3f76cdc35f0f91007422e3d3cda3ee43a) | 候選：僅見於 VT，未經一手來源確認 |
| What AI-scale vulnerability discovery means for preemptive cyber defense | 1 | 2026-12-04 | [VT](https://www.virustotal.com/gui/collection/report--6ec69d2a8b4bf085449419e0b8ab1910f9977f55549d3a827b2680243714cb20) | 候選：僅見於 VT，未經一手來源確認 |
| IoCs autonomous AI attacker Perplexity | 4 | 2026-12-04 | [VT](https://www.virustotal.com/gui/collection/0c38c678402d8ca87f590d1c663e97113174d64d4bfc674351445d4171490f94) | 已收錄（第六版）：US-26 |
| AI-Powered Malware Can Decide How to Attack Windows PCs Without Human Instructions | 6 | 2026-12-03 | [VT](https://www.virustotal.com/gui/collection/report--94dbde315cc42dbc8963db46f8b9960804163a2a034413fb88df3114ee8c8d87) | 候選：僅見於 VT，未經一手來源確認 |
| Autonomous AI Hacker Targets Perplexity, Reportedly Breaches Two Other Companies | 1 | 2026-12-03 | [VT](https://www.virustotal.com/gui/collection/report--cb9a511461b2404841af6c0e1c573af4d71bbae907224bc73bf945e9fa6943d8) | 已收錄（第六版）：US-26 |
| Hackers Use Autonomous AI to Target Perplexity and Steal Access to Advanced AI Models | 2 | 2026-12-03 | [VT](https://www.virustotal.com/gui/collection/report--23cf50908f7b3b39bf45295970de55830ca0b811d6005e34663aaa6ba2eff2ad) | 已收錄（第六版）：US-26 |
| It only took 13 minutes for miscreants with AI agents to compromise an ISP's servers | 2 | 2026-12-03 | [VT](https://www.virustotal.com/gui/collection/report--8fda749adedde957ed29b5482ec692297a69590d60f937f4dbf562c219161f57) | 已收錄（第六版）：GL-52 |
| How Perplexity defended against an autonomous AI attacker | 12 | 2026-12-03 | [VT](https://www.virustotal.com/gui/collection/report--98eb606f3cebc66e2aa836f3f011846ed9b47f3a9d43078459fec70d605361ca) | 已收錄（第六版）：US-26 |
| Microsoft Details 13-Minute AI ISP Server Breach — CASRAI | 3 | 2026-12-03 | [VT](https://www.virustotal.com/gui/collection/report--19744fec8fc49345b9952d6622ea87ac510af8eac3f9933df63b2bee2aabbd70) | 已收錄（第六版）：GL-52 |
| Microsoft Details AI-Assisted ISP Attack That Compromised Three Peer Servers in 13 Minutes | 2 | 2026-12-02 | [VT](https://www.virustotal.com/gui/collection/report--3821056ce961c81f0188e71b7c96f27676687e262034725169632eeebb04fd3e) | 已收錄（第六版）：GL-52 |
| Microsoft Warns AI-Assisted Hackers Are Targeting Linux Servers to Access Sensitive Data | 2 | 2026-12-02 | [VT](https://www.virustotal.com/gui/collection/report--9609f5e6295ba8bce73ee6b2cfc54e2d7195a6b7b8c9bf770382b3eac18df159) | 已收錄（第六版）：GL-52 |
| Threat actors use AI-assisted framework to target Linux systems ｜ Microsoft Security Blog | 4 | 2026-12-02 | [VT](https://www.virustotal.com/gui/collection/report--6e34c53e954ceae55f78bc01c4bdf26ddb8025adc1c87e3970877bf792923ab6) | 已收錄（第六版）：GL-52 |
| 737,793 Payment Cards Found on Server Linked to AI-Assisted Attacks | 2 | 2026-12-01 | [VT](https://www.virustotal.com/gui/collection/report--72b17f0e090e6f2c11b7a6bbca9a4c5ca8131002aaff46bbb295325e841f9014) | 候選：僅見於 VT，未經一手來源確認 |
| 737,793 Payment Cards Found on Server Linked to AI-Assisted Attacks | 2 | 2026-12-01 | [VT](https://www.virustotal.com/gui/collection/report--fb561d93e3540c9bda1a3b1e9b0bafaa38dd398bc7b57fc2fd724f1b4952fa12) | 候選：僅見於 VT，未經一手來源確認 |
| Company warns of the 1st case of agentic ransomware, capable of making decisions autonomously d | 1 | 2026-11-30 | [VT](https://www.virustotal.com/gui/collection/report--01c3a17b875d4e5967273b84be01a002befd635761de795d15f7cd30562edbac) | 可能相關：GL-06 |
| AI Agents Breach Payment Processors: 737,793 Cards Stolen | 13 | 2026-11-30 | [VT](https://www.virustotal.com/gui/collection/report--3cf13a39610ed697f37064b27df1274353683c34996e41dff55b5c06d32835a2) | 候選：僅見於 VT，未經一手來源確認 |
| AI Agents Compromised Payment Processors: 737,793 Cards Breached ｜ SOCRadar STRU IOC | 13 | 2026-11-30 | [VT](https://www.virustotal.com/gui/collection/32658600596f5a4a192fa1a97eabe5ea663e4dd907dda1e63e43a5abdf36e36b) | 候選：僅見於 VT，未經一手來源確認 |
| AI Agents Attacked Epoch's Site With Gemini Safeguards On | 2 | 2026-11-28 | [VT](https://www.virustotal.com/gui/collection/report--fa6293a79e8322920bf8af60a9592a02ca125e6307ecc0f7885ddc6c5b0e1de2) | 候選：僅見於 VT，未經一手來源確認 |
| ARTEX ZQAgent IOCs | 6 | 2026-11-27 | [VT](https://www.virustotal.com/gui/collection/9e5bd48c36318d6ddf7cb179a9cb6c1197fec66a4240c611dcef0f0112f57247) | 候選：僅見於 VT，未經一手來源確認 |
| AI Security Weekly Report (20261127) | 16 | 2026-11-27 | [VT](https://www.virustotal.com/gui/collection/report--71b94f2cc989c401ea79ba937d83d4c98cea2738fe4242e656a785f48cd40285) | 候選：僅見於 VT，未經一手來源確認 |
| AI-Powered Hackers Deploy Stealthy ZQAgent Malware to Keep Control of Compromised Linux Servers | 6 | 2026-11-24 | [VT](https://www.virustotal.com/gui/collection/report--ac3ce29baffe2315a8737362c008de3938fcf6195de478f947d9bf32294c027f) | 候選：僅見於 VT，未經一手來源確認 |
| Hackers Exploit N-able MailAssure Flaw While AI Agents Exploit MONAI Label Zero-Day | 1 | 2026-11-24 | [VT](https://www.virustotal.com/gui/collection/report--d70285cdacc0c3a7734f42127ce5d6c20eed3bf74071823c528e7e4bdf1cb755) | 已收錄：GL-49 |
| ARTEX leads to persistent ZQAgent backdoor | 7 | 2026-11-23 | [VT](https://www.virustotal.com/gui/collection/report--bcfcdf000089b96adcd04e4832ee9b3f8c7be36eb2f141c7807b143125378fe6) | 候選：僅見於 VT，未經一手來源確認 |
| ARTEX Leads to a Persistent ZQAgent Backdoor – NVISO Labs | 7 | 2026-11-23 | [VT](https://www.virustotal.com/gui/collection/report--7941971bf34d3a5f96b2b800ae0e010afccf28b5b144e87cb3eb1e5e07737929) | 候選：僅見於 VT，未經一手來源確認 |
| Jailbroken AI Agent Helps Hacker Steal Customer Data and 8.6GB of European Government Files | 3 | 2026-11-23 | [VT](https://www.virustotal.com/gui/collection/report--bbcbdab47aa8d8b0fe709cde939017662560d42472a34bd0eebab93e0104d6b3) | 候選：僅見於 VT，未經一手來源確認 |
| AI-Assisted Cyberattacks Trigger Unauthorized Payments at Indian Banks and Fintech Firms | 1 | 2026-11-23 | [VT](https://www.virustotal.com/gui/collection/report--3077523564b045f2db31b09e404b8cd4e7a178695782b3864efe5af14cc10b14) | 可能相關：IN-05 |
| Hackers Direct AI Agents to Break Into University Networks, Discovering Zero-Day Along the Way | 2 | 2026-11-23 | [VT](https://www.virustotal.com/gui/collection/report--57b9cae62ec9e97b19d21226a872eb8697b2670bc675f8403c2aaa5031f3ad06) | 已收錄：GL-49 |
| AI Security Weekly Report (20261120) | 9 | 2026-11-23 | [VT](https://www.virustotal.com/gui/collection/report--6725b293662439845b91e2a7c2bf5b844a757da6f4f71ef3f7ca765ae8e4ae98) | 候選：僅見於 VT，未經一手來源確認 |
| BabidiGhost: An AI-Augmented Cybercrime Operation | 3 | 2026-11-20 | [VT](https://www.virustotal.com/gui/collection/report--2fced890f7f229dedbcd3c4d1a203494959b650cc288313800a78157ae05d8ce) | 候選：僅見於 VT，未經一手來源確認 |
| LiteLLM Guardrail Sandbox Escape in CISA KEV (CVE-2026-40217): Patch Now | 4 | 2026-11-20 | [VT](https://www.virustotal.com/gui/collection/report--8a029d9b6baf8a580e0854737f2b8eda06fcc8e48c188e95fde73ae99ffe3f53) | 候選：僅見於 VT，未經一手來源確認 |
| AI Attack Frameworks That Never Ask for Permission | 1 | 2026-11-19 | [VT](https://www.virustotal.com/gui/collection/report--ba633e32e8fe567e18177029fdfa209485be1fe6b1e74a2d9408eb01c1c44de7) | 候選：僅見於 VT，未經一手來源確認 |
| Uber, Cursor and Notion Link Data Exposure to Fireworks AI: Prepare Now | 11 | 2026-11-19 | [VT](https://www.virustotal.com/gui/collection/report--139d97a26a27652283dda4f29205b4a16ab3c241a76dbdbca405d4d70d0e400c) | 相關：JP-21 |
| Another Massive Cryptocurrency Theft Worth Over $400 Million by North Korea. This Time Utilizin | 2 | 2026-11-18 | [VT](https://www.virustotal.com/gui/collection/report--170ab8f75e9b740a715d7104f8b9351aca72108b8133da951ea58a9eeb6aae9a) | 相關：US-10 |
| AI Agents Targeted Through Malicious GitHub Repositories | 13 | 2026-11-17 | [VT](https://www.virustotal.com/gui/collection/report--0d63b3060ccc898dc9ea368f844a8ffea894d963f36508c38f608ca422b02550) | 候選：僅見於 VT，未經一手來源確認 |
| ARTEX leads to persistent ZQAgent backdoor | 8 | 2026-11-17 | [VT](https://www.virustotal.com/gui/collection/04d241d00fb72ce68fc994a3f3dae3edbea7eba1bc67821649b5b13fef764e6f) | 候選：僅見於 VT，未經一手來源確認 |
| Agentic offensive frameworks: Detecting ARTEX and 4 more | 1 | 2026-11-14 | [VT](https://www.virustotal.com/gui/collection/report--faed651ba3abf47ba9b1b69541cc7b96a825dbd45405127266b0fc5e73bd5675) | 候選：僅見於 VT，未經一手來源確認 |
| ARTEX: Attackers Adopted This AI Pentesting Tool in Three Months. Leaked Secrets Are Its Fastes | 17 | 2026-11-13 | [VT](https://www.virustotal.com/gui/collection/report--8d732f91bb5f501b5524a86cdd0b433644c9eeb807d0ed85f8948d226e254c0a) | 候選：僅見於 VT，未經一手來源確認 |
| 186 Fake AI Domains Redirect Users to ClickFix Lures, Browser Malware, and Search Hijackers | 13 | 2026-11-12 | [VT](https://www.virustotal.com/gui/collection/report--9d96703e2366c2eb4531499f325e4f59efc5c7942626baa8b0e20b1d74cf9408) | 候選：僅見於 VT，未經一手來源確認 |
| ARTEX Fuels Espionage and Financial Cybercrime Campaigns | 2 | 2026-11-10 | [VT](https://www.virustotal.com/gui/collection/report--7ac0becc04b6384c7eddc0d0d24ca298792c6bba9610b321e503fd8c2c7240b8) | 候選：僅見於 VT，未經一手來源確認 |
| AI Security Weekly Report (20261106) | 12 | 2026-11-06 | [VT](https://www.virustotal.com/gui/collection/report--5d41a88bb2bbe16caacb83fd9d788b433844dae37e827c58e3d488e82dae8f3e) | 候選：僅見於 VT，未經一手來源確認 |
| Security Firms Identify Additional Global Threat Campaigns Leveraging ARTEX AI PenTest Platform | 3 | 2026-11-04 | [VT](https://www.virustotal.com/gui/collection/report--89fb2f1b0cd95f3efe2e12d885e8e6560296fe2b827e128b6bbbb0edfc767b71) | 候選：僅見於 VT，未經一手來源確認 |
| KeyHunter Operation: Harvard Alumni Data, Stanford Applications and LLM Key Theft | 21 | 2026-11-04 | [VT](https://www.virustotal.com/gui/collection/report--8a2a6c023d25785b39f00db62a409646c7aeb17e618339550bddbdbbb88f4497) | 候選：僅見於 VT，未經一手來源確認 |
| Hackers Use New Infostealer Malware to Steal ChatGPT, Claude, and Codex Tokens That Survive Pas | 1 | 2026-11-04 | [VT](https://www.virustotal.com/gui/collection/report--65e9834c2bbe7e354e8672832587cb9d16da14e3b107383f1853773dc41bca6f) | 候選：僅見於 VT，未經一手來源確認 |
| Hackers Use ARTEX AI to Automate Enterprise Attacks at Machine Speed - Insights for Defenders | 3 | 2026-11-03 | [VT](https://www.virustotal.com/gui/collection/report--7910dfcc995108a6c845bbf8275158bb342d868fe609697555eb2e543666423b) | 候選：僅見於 VT，未經一手來源確認 |
| Cisco Talos Finds Windows Infostealer Configured to Use Claude for Victim Triage | 1 | 2026-11-03 | [VT](https://www.virustotal.com/gui/collection/report--f0a395f698b8ce29b7a3ccd2dd69e69f6cf95d8d2a507c24e839149370606392) | 候選：僅見於 VT，未經一手來源確認 |
| AI Security Weekly Report (20261030) | 42 | 2026-10-30 | [VT](https://www.virustotal.com/gui/collection/report--0384fb5ffb87b628ae9c799140813a30d3e6e104a4eba879096573057b90d99f) | 候選：僅見於 VT，未經一手來源確認 |
| VIVISECTION of Hermes: An Active Russian-Market Malware-as-a-Service Platform and Its PyMapper  | 28 | 2026-10-24 | [VT](https://www.virustotal.com/gui/collection/report--15f83ebb318bcb95f7ff57f22ffc4f95a1460335fe68a70c52cd36aaae42031c) | 候選：僅見於 VT，未經一手來源確認 |
| AI Security Weekly Report (20261023) | 29 | 2026-10-23 | [VT](https://www.virustotal.com/gui/collection/report--417531fc6a90c4ff92b8eb76ba24428db2245bd268bde9eb1d930850c95e82a6) | 候選：僅見於 VT，未經一手來源確認 |
| “Next Exploit Opportunities”: How a Threat Actor Used AI to Help Plan and Execute Multiple Type | 2 | 2026-10-21 | [VT](https://www.virustotal.com/gui/collection/report--51c757f2640ae2f57430effc50505d1fa21a0cd8b0fadd0f49fd62d98cc2ffc7) | 候選：僅見於 VT，未經一手來源確認 |
| AI Security Weekly Report (20261016) | 61 | 2026-10-16 | [VT](https://www.virustotal.com/gui/collection/report--eed687e2e96c21798e58fcc977a9701aa40d0b6175b7558a860c302e87af91d9) | 候選：僅見於 VT，未經一手來源確認 |
| Weekly Threat Roundup: Ransomware Hits VPNs, AI Credentials Targeted, and a Self-Healing WordPr | 1 | 2026-10-16 | [VT](https://www.virustotal.com/gui/collection/report--b848cd2c16fd48dfc645c2aaf354115e9f4658e1f4115c98d453396c2495305f) | 候選：僅見於 VT，未經一手來源確認 |
| Fake AI Tools Target US Companies: Claude, ChatGPT & Copilot | 42 | 2026-10-14 | [VT](https://www.virustotal.com/gui/collection/report--8e7acf4f8df4d049768c8f7a6a03706fe5731f09f2d56f46438695afebc116a0) | 候選：僅見於 VT，未經一手來源確認 |
| Fake ChatGPT, Gemini, Claude Ad Portals Steal MFA | 1 | 2026-10-08 | [VT](https://www.virustotal.com/gui/collection/report--0e26d3b3680c862c3d006dfd3698e43260e4c779e22094b82aab702dc3e8318e) | 候選：僅見於 VT，未經一手來源確認 |
| ⚡ Weekly Recap: NetScaler and FortiMail 0-Days, AI Coding Leaks, Spectre v2 and Ransomware Arre | 3 | 2026-10-05 | [VT](https://www.virustotal.com/gui/collection/report--634898ddff2f483c1ea54560c8413ee93a40b03703be7b8fc1df1ce3dce9c6dc) | 候選：僅見於 VT，未經一手來源確認 |
| AI Ransomware Wiped 100 Azure Accounts in 7 Minutes: Only Pre-Configured Locks Survived | 3 | 2026-09-28 | [VT](https://www.virustotal.com/gui/collection/report--7e74260448c4b4a8f82f43d3ebe57239ab016f881fb19439e81d94e6c0427160) | 候選：僅見於 VT，未經一手來源確認 |
| Weekly Cybersecurity Roundup: 'Super' AI Takes Bigger Roles as Money, Malware and Policy Follow | 1 | 2026-09-26 | [VT](https://www.virustotal.com/gui/collection/report--478aa128d04efe364c867dbc0960a3b44d2e41480a3f7397d1c974c6b1d3eb11) | 候選：僅見於 VT，未經一手來源確認 |
| AI Security Weekly Report (20260925) | 55 | 2026-09-25 | [VT](https://www.virustotal.com/gui/collection/report--c6e2cd78bea38beb01aa898241961a7927210a9b79616607d6a331c32fad1a1e) | 候選：僅見於 VT，未經一手來源確認 |
| This Windows Malware is Built to Let Up to Four AI Models Vote on Its Next Move | 6 | 2026-09-23 | [VT](https://www.virustotal.com/gui/collection/report--1e2c3d8631df9e51eed4d916238e3ca46086eb3d41241ff654fcde7613f23ce3) | 候選：僅見於 VT，未經一手來源確認 |
| Cybersecurity, AI agents attack 395 organizations in 48 countries | 1 | 2026-09-16 | [VT](https://www.virustotal.com/gui/collection/report--f4d66769cbc2b682a584291a71bae0803a68b6f354f7f5958e7b2ca2b55510ec) | 相關：GL-14 |
| AI Security Weekly Report (20260904) | 22 | 2026-09-04 | [VT](https://www.virustotal.com/gui/collection/report--78c99d3923abec5ce49836cda67615bf2e5126ddfea1d6a20a5bc04047b11e82) | 候選：僅見於 VT，未經一手來源確認 |
| Hackers Trick AI Agents Into Telling Users to Install the Malware Themselves | 4 | 2026-08-20 | [VT](https://www.virustotal.com/gui/collection/report--1038eb7c4e0e5ec888700081ce53214418bfb7d986129aa583a8aafdf1841794) | 候選：僅見於 VT，未經一手來源確認 |
| ThreatsDay Bulletin: $176M Crypto Fine, Hacking Formula 1, Chromium Vulns, AI Hijack & More | 7 | 2025-10-23 | [VT](https://www.virustotal.com/gui/collection/report--d6af733898ffa73a866352f6ade42e4777f923188639b193ec794a981e4d5b3a) | 候選：僅見於 VT，未經一手來源確認 |
| AI-powered penetration tool downloaded 10K times | 1 | 2025-09-12 | [VT](https://www.virustotal.com/gui/collection/report--409f198f44eab403e5aea9d24b05427b7f0457855f2b9012cce1adb693be50e5) | 候選：僅見於 VT，未經一手來源確認 |

## 7. 全部 207 件事件的 VT 覆蓋狀態

| ID | 日期 | 受害國 | 來源國 | 類別 | AI 工具（repo） | VT 覆蓋 |
|---|---|---|---|---|---|---|
| TW-01 | 2026-01-06 | 台灣 | 中國 | AI認知作戰/影響力行動 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| TW-02 | 2026-01-11 | 台灣 | 中國 | AI認知作戰/影響力行動 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| TW-03 | 2026-02-15 | 台灣 | — | 深偽詐騙/語音複製 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| TW-04 | 2026-03-25 | 台灣 | — | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| TW-05 | 2026-04-06 | 台灣 | 中國 | AI認知作戰/影響力行動 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| TW-06 | 2026-08-13 | 台灣 | 中國（疑似，未正式歸因） | AI代理自動化入侵 | OpenClaw、Hermes | repo 未列 IoC；待讀原報告補（本輪未做） |
| TW-07 | 2026-08-25 | 台灣 | 中國 | AI輔助攻擊/惡意程式 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| TW-08 | 2026-09-02 | 台灣 | — | 深偽詐騙/語音複製 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| TW-09 | 2026-09-10 | 台灣 | — | AI認知作戰/影響力行動 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| TW-16 | 2026-09-20 | 台灣 | — | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| TW-20 | 2026-09-23 | 台灣 | 未歸因 | AI代理自動化入侵 | ARTEX? | repo 未列 IoC；待讀原報告補（本輪未做） |
| TW-21 | 2026-09-29 | 台灣 | 未歸因 | AI代理自動化入侵 | ARTEX? | repo 未列 IoC；待讀原報告補（本輪未做） |
| TW-10 | 2026-10-20 | 台灣 | 中國 | AI輔助攻擊/惡意程式 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| TW-11 | 2026-10-21 | 台灣 | — | 政府警示/評估報告 | ARTEX | 無可查技術 IoC（此類事件通常不公布指標） |
| TW-12 | 2026-10-22 | 台灣 | 中國（工具來源；攻擊者未歸因） | AI代理自動化入侵 | ARTEX | repo 未列 IoC；待讀原報告補（本輪未做） |
| TW-13 | 2026-11-02 | 台灣 | — | AI認知作戰/影響力行動 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| TW-17 | 2026-11-06 | 台灣 | — | AI輔助攻擊/惡意程式 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| TW-14 | 2026-11-11 | 台灣 | 中國（香港IP，未正式歸因） | AI代理自動化入侵 | ARTEX | repo 未列 IoC；待讀原報告補（本輪未做） |
| TW-15 | 2026-11-11 | 台灣 | — | AI認知作戰/影響力行動 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| TW-18 | 2026-11-16 | 台灣 | 台灣（國內駭客，經境外VPS跳板） | AI代理自動化入侵 | Hermes、OpenClaw、CyberStrikeAI、HexStrike AI | VT collection×1 |
| TW-19 | 2026-11-19 | 台灣 | — | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| CN-01 | 2026-01-30 | 中國 | 境外（多國APT） | AI輔助攻擊/惡意程式 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| CN-02 | 2026-03-03 | 中國 | 美國（中方說法） | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| CN-03 | 2026-03-10 | 中國 | — | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| CN-04 | 2026-03-26 | 中國 | 境外（未具名） | AI認知作戰/影響力行動 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| CN-05 | 2026-04-21 | 中國 | 境外（中方說法） | 針對AI系統/平台的攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| CN-06 | 2026-04-22 | 中國 | — | AI供應鏈攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| CN-09 | 2026-09 | 中國 | — | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| CN-07 | 2026-09-07 | 中國 | 境外（多國APT） | AI輔助攻擊/惡意程式 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| CN-10 | 2026-09-16 | 中國 | — | 針對AI系統/平台的攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| CN-13 | 2026-10-09 | 中國 | 中國（開發者） | 政府警示/評估報告 | ARTEX | 無可查技術 IoC（此類事件通常不公布指標） |
| CN-11 | 2026-11-02 | 中國 | — | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| CN-08 | 2026-11-05 | 中國 | 境外詐騙集團 | 深偽詐騙/語音複製 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| CN-12 | 2026-11-05 | 中國 | 英國（指控方） | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| CN-14 | 2026-11-06 | 中國 | 中國（開發者所屬企業） | 政府警示/評估報告 | ARTEX | 無可查技術 IoC（此類事件通常不公布指標） |
| JP-01 | 2026-01-29 | 日本 | 台灣（詐團主嫌）、馬來西亞（機房所在地） | 深偽詐騙/語音複製 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| JP-02 | 2026-02 | 日本 | — | AI輔助攻擊/惡意程式 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| JP-03 | 2026-02-25 | 日本 | 中國 | AI認知作戰/影響力行動 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| JP-04 | 2026-06 | 日本 | — | AI輔助攻擊/惡意程式 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| JP-05 | 2026-07 | 日本 | — | AI輔助攻擊/惡意程式 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| JP-06 | 2026-10-08 | 日本 | — | AI代理自動化入侵 | ARTEX、Cairn、CyberStrikeAI | repo IoC×9 已查 |
| JP-10 | 2026-10-09 | 日本 | — | 政府警示/評估報告 | ARTEX? | 無可查技術 IoC（此類事件通常不公布指標） |
| JP-11 | 2026-10-13 | 日本 | — | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| JP-12 | 2026-10-14 | 日本 | 未歸因 | AI代理自動化入侵 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| JP-13 | 2026-10-19 | 日本 | 中國（工具開發來源；攻擊者未歸因） | AI代理自動化入侵 | ARTEX | repo 未列 IoC；待讀原報告補（本輪未做） |
| JP-07 | 2026-10-21 | 日本 | — | AI代理自動化入侵 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| JP-17 | 2026-10-23 | 日本 | 中國（簡體中文控制台，未正式歸因） | AI代理自動化入侵 | CyberStrikeAI | repo 未列 IoC；待讀原報告補（本輪未做） |
| JP-08 | 2026-10-28 | 日本 | — | AI代理自動化入侵 | ARTEX? | repo 未列 IoC；待讀原報告補（本輪未做） |
| JP-14 | 2026-11-06 | 日本 | — | 政府警示/評估報告 | ARTEX? | 無可查技術 IoC（此類事件通常不公布指標） |
| JP-15 | 2026-11-13 | 日本 | — | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| JP-16 | 2026-11-16 | 日本 | — | AI輔助攻擊/惡意程式 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| JP-09 | 2026-11-21 | 日本 | 菲律賓（機房所在地；嫌犯含日、中、台、印籍） | 深偽詐騙/語音複製 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| KR-01 | 2026-07-30 | 韓國 | — | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| KR-10 | 2026-10-03 | 韓國 | 未歸因（攻擊來自海外） | AI代理自動化入侵 | ARTEX | repo 未列 IoC；待讀原報告補（本輪未做） |
| KR-07 | 2026-10-04 | 韓國 | — | 政府警示/評估報告 | ARTEX | 無可查技術 IoC（此類事件通常不公布指標） |
| KR-02 | 2026-10-07 | 韓國 | 中國（說中文者，可能位於廣東；中度信心） | AI代理自動化入侵 | ARTEX | repo 未列 IoC；待讀原報告補（本輪未做） |
| KR-11 | 2026-10-13 | 韓國 | 未歸因 | 政府警示/評估報告 | ARTEX | 無可查技術 IoC（此類事件通常不公布指標） |
| KR-08 | 2026-10-14 | 韓國 | 中國（說中文者；同一AI工具攻擊者，非正式歸因） | AI代理自動化入侵 | ARTEX | repo 未列 IoC；待讀原報告補（本輪未做） |
| KR-03 | 2026-10-26 | 韓國 | — | AI代理自動化入侵 | ARTEX | repo 未列 IoC；待讀原報告補（本輪未做） |
| KR-09 | 2026-10-28 | 韓國 | 未歸因（北韓IP段大量掃描，非歸因） | AI代理自動化入侵 | ARTEX? | repo 未列 IoC；待讀原報告補（本輪未做） |
| KR-04 | 2026-10-29 | 韓國 | 北韓 | AI輔助攻擊/惡意程式 | ARTEX | repo 未列 IoC；待讀原報告補（本輪未做） |
| KR-12 | 2026-10-30 | 韓國 | 未歸因 | AI代理自動化入侵 | ARTEX | repo 未列 IoC；待讀原報告補（本輪未做） |
| KR-13 | 2026-11-04 | 韓國 | 中國（說中文，Recorded Future稱TAG-217） | AI代理自動化入侵 | ARTEX | repo IoC×9 已查 |
| KR-05 | 2026-11-05 | 韓國 | — | AI代理自動化入侵 | ARTEX? | repo 未列 IoC；待讀原報告補（本輪未做） |
| KR-06 | 2026-11-16 | 韓國 | — | AI代理自動化入侵 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| KR-14 | 2026-11-22 | 韓國 | 未歸因（工具與中國駭客社群相關；攻擊者自稱歐洲籍） | AI代理自動化入侵 | ARTEX、Prtseek | repo 未列 IoC；待讀原報告補（本輪未做） |
| HK-01 | 2026-02-10 | 香港 | 海外詐騙集團 | 深偽詐騙/語音複製 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| HK-02 | 2026-04-22 | 香港 | 台灣（機房所在地） | 深偽詐騙/語音複製 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| SG-01 | 2026-05-14 | 新加坡 | 未歸因 | 深偽詐騙/語音複製 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| SG-02 | 2026-11-06 | 新加坡 | — | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| ID-01 | 2026-02-25 | 印尼 | 柬埔寨（詐騙據點） | 深偽詐騙/語音複製 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| TH-01 | 2026-10-11 | 泰國 | — | 深偽詐騙/語音複製 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| IN-01 | 2026-03-05 | 印度 | 巴基斯坦（APT36／Transparent Tribe） | AI輔助攻擊/惡意程式 | — | VT collection×5 |
| IN-02 | 2026-04-26 | 印度 | — | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| IN-03 | 2026-10-15 | 印度 | — | 針對AI系統/平台的攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| IN-04 | 2026-10-21 | 印度 | 未歸因（BUGSTER） | AI輔助攻擊/惡意程式 | Hermes | repo 未列 IoC；待讀原報告補（本輪未做） |
| IN-05 | 2026-11-05 | 印度 | 中國（工具來源；攻擊者未歸因） | AI代理自動化入侵 | ARTEX、PentAGI、Cairn、CyberStrikeAI | VT collection×2 |
| US-01 | 2026-05-11 | 美國 | 未歸因 | AI輔助攻擊/惡意程式 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| US-02 | 2026-06 | 美國 | 中國 | AI認知作戰/影響力行動 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| US-03 | 2026-07-16 | 美國 | 未歸因（自主AI代理） | 針對AI系統/平台的攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| US-04 | 2026-08-19 | 美國 | 未歸因 | AI輔助攻擊/惡意程式 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| US-05 | 2026-09-02 | 美國 | 未歸因 | 針對AI系統/平台的攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| US-06 | 2026-09-25 | 美國 | 未歸因（財務動機） | AI代理自動化入侵 | Strix、Cairn、Hermes | VT collection×1 |
| US-07 | 2026-10-20 | 美國 | 中國（說中文的犯罪者） | AI代理自動化入侵 | Cairn | VT collection×1 |
| US-08 | 2026-10-21 | 美國 | 中國（國家關聯：Storm-0940） | AI代理自動化入侵 | ARTEX | repo IoC×5 已查；VT collection×1 |
| US-12 | 2026-10-21 | 美國 | 未歸因 | 針對AI系統/平台的攻擊 | ARTEX? | repo 未列 IoC；待讀原報告補（本輪未做） |
| US-17 | 2026-10-22 | 美國 | 中國（國家關聯；與微軟Storm-0940重疊） | AI代理自動化入侵 | ARTEX | repo IoC×5 已查；VT collection×2 |
| US-18 | 2026-11-04 | 美國 | 未歸因 | AI代理自動化入侵 | ARTEX | repo 未列 IoC；待讀原報告補（本輪未做） |
| US-09 | 2026-11-05 | 美國 | 以色列／英國／西班牙籍嫌犯 | 深偽詐騙/語音複製 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| US-13 | 2026-11-05 | 美國 | 未歸因 | AI代理自動化入侵 | ARTEX | repo 未列 IoC；待讀原報告補（本輪未做） |
| US-19 | 2026-11-06 | 美國 | 未歸因（研究人員之代理失控，非惡意行動者） | 針對AI系統/平台的攻擊 | ARTEX | repo IoC×6 已查 |
| US-20 | 2026-11-11 | 美國 | 未歸因 | AI代理自動化入侵 | ARTEX | VT collection×1 |
| US-10 | 2026-11-12 | 美國 | 北韓（Sapphire Sleet／BlueNoroff等） | 深偽詐騙/語音複製 | — | VT collection×5 |
| US-14 | 2026-11-12 | 美國 | 中國（國家關聯，中度信心：CL-STA-1238） | AI代理自動化入侵 | Cairn | repo IoC×2 已查 |
| US-15 | 2026-11-12 | 美國 | 未歸因 | AI輔助攻擊/惡意程式 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| US-16 | 2026-11-13 | 美國 | 中國（工具開發來源；多個使用者） | AI代理自動化入侵 | ARTEX | repo IoC×25 已查；VT collection×3 |
| US-11 | 2026-11-18 | 美國 | 未歸因 | 針對AI系統/平台的攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| CA-01 | 2026-09-29 | 加拿大 | 未歸因 | AI代理自動化入侵 | ARTEX、CyberStrikeAI、PentAGI | repo 未列 IoC；待讀原報告補（本輪未做） |
| CA-02 | 2026-10-21 | 加拿大 | 中國（國家關聯Storm-0940，引述微軟） | 政府警示/評估報告 | ARTEX | 無可查技術 IoC（此類事件通常不公布指標） |
| UK-01 | 2026-10-06 | 英國 | 未歸因 | 針對AI系統/平台的攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| UK-04 | 2026-10-24 | 英國 | 中國（國家關聯：Storm-0940） | 政府警示/評估報告 | ARTEX | 無可查技術 IoC（此類事件通常不公布指標） |
| UK-02 | 2026-11-03 | 英國 | — | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| UK-03 | 2026-11-03 | 英國 | 未歸因（3AM勒索軟體附屬成員） | AI代理自動化入侵 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| FR-01 | 2026-02 | 法國 | — | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| FR-02 | 2026-11-16 | 法國 | 俄語使用者（未歸因國家） | AI代理自動化入侵 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| DE-01 | 2026-01-20 | 德國 | 未歸因 | 深偽詐騙/語音複製 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| DE-02 | 2026-06-22 | 德國 | — | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| DE-04 | 2026-09-04 | 德國 | — | 針對AI系統/平台的攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| DE-03 | 2026-10-07 | 德國 | — | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| IT-01 | 2026-09-25 | 義大利 | 以色列籍嫌犯（米蘭檢方調查） | 深偽詐騙/語音複製 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| NL-01 | 2026-09-29 | 荷蘭 | 未歸因 | AI代理自動化入侵 | ARTEX | repo 未列 IoC；待讀原報告補（本輪未做） |
| PL-01 | 2026-11-20 | 波蘭 | 俄羅斯（波蘭官方脈絡） | AI認知作戰/影響力行動 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| UA-01 | 2026-10-28 | 烏克蘭 | 俄羅斯 | AI輔助攻擊/惡意程式 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| RU-01 | 2026-08 | 俄羅斯 | 未歸因（GOFFEE、Eagle Werewolf） | AI輔助攻擊/惡意程式 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| RU-02 | 2026-11-02 | 俄羅斯 | 未歸因 | AI代理自動化入侵 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| EU-01 | 2026-09 | 歐盟 | 國家關聯團體（未具名） | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| EU-02 | 2026-11-05 | 歐盟 | — | 政府警示/評估報告 | ARTEX | 無可查技術 IoC（此類事件通常不公布指標） |
| EU-03 | 2026-11-19 | 歐盟 | 未歸因（Politico稱使用ARTEX） | AI代理自動化入侵 | ARTEX | repo 未列 IoC；待讀原報告補（本輪未做） |
| EUX-01 | 2026-11-10 | 歐洲（未具名國家） | 中國（說中文的操作者；Malbear研判） | AI代理自動化入侵 | — | VT collection×1 |
| IL-01 | 2026-07-16 | 以色列 | 伊朗 | AI認知作戰/影響力行動 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| AE-01 | 2026-11-18 | 阿聯 | 伊朗（阿聯官方說法） | AI輔助攻擊/惡意程式 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| AU-01 | 2026-08-17 | 澳洲 | — | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| AU-03 | 2026-09-28 | 澳洲 | — | 針對AI系統/平台的攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| AU-02 | 2026-10 | 澳洲 | — | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| LATAM-01 | 2026-10-08 | 拉丁美洲 | 俄羅斯、伊朗 | AI認知作戰/影響力行動 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| LATAM-02 | 2026-10-21 | 拉丁美洲 | 墨西哥（CyberCartel／Tr4nsHack，Straiker研判） | AI代理自動化入侵 | PentAGI、CARLIY0S | repo 未列 IoC；待讀原報告補（本輪未做） |
| BR-01 | 2026-10-17 | 巴西 | — | 深偽詐騙/語音複製 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| BR-02 | 2026-10-29 | 巴西 | — | 深偽詐騙/語音複製 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| MX-01 | 2026-10-08 | 墨西哥 | — | 深偽詐騙/語音複製 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| ZA-01 | 2026-06 | 南非 | 俄羅斯（俄國攻擊者，媒體說法） | AI代理自動化入侵 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| ZA-02 | 2026-11-02 | 南非 | 未歸因 | AI代理自動化入侵 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-01 | 2026-02-01 | 全球 | 未歸因 | AI供應鏈攻擊 | — | VT collection×6 |
| GL-02 | 2026-02-12 | 全球 | 北韓、伊朗、中國、俄羅斯 | 針對AI系統/平台的攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-03 | 2026-02-25 | 全球 | 中國、俄羅斯、柬埔寨 | AI認知作戰/影響力行動 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| GL-04 | 2026-03 | 全球 | 未歸因 | AI供應鏈攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-05 | 2026-06-22 | 全球 | — | 政府警示/評估報告 | — | 無可查技術 IoC（此類事件通常不公布指標） |
| GL-44 | 2026-06-23 | 全球 | 俄羅斯（Cybernews稱為俄國公民） | AI代理自動化入侵 | HexStrike AI | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-06 | 2026-07-02 | 全球 | 未歸因 | AI代理自動化入侵 | — | VT collection×4 |
| GL-45 | 2026-07-30 | 全球 | 中國（說中文，Unit 42稱據點在珠海） | AI代理自動化入侵 | Hermes | repo IoC×1 已查；VT collection×3 |
| GL-46 | 2026-09 | 全球 | 多國（含中國關聯GTG-10007） | 政府警示/評估報告 | PentAGI | 無可查技術 IoC（此類事件通常不公布指標） |
| GL-12 | 2026-09-01 | 全球 | 未歸因 | AI輔助攻擊/惡意程式 | — | VT collection×1 |
| GL-13 | 2026-09-02 | 全球 | 未歸因 | AI代理自動化入侵 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-07 | 2026-09-08 | 全球 | 北韓、中國、伊朗、俄羅斯等 | AI供應鏈攻擊 | — | VT collection×1 |
| GL-14 | 2026-09-09 | 全球 | 俄羅斯（俄語使用者，可能） | AI代理自動化入侵 | — | repo IoC×1 已查；VT collection×2 |
| GL-15 | 2026-09-09 | 全球 | — | 針對AI系統/平台的攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-08 | 2026-09-10 | 全球 | 中國、北韓等（多個疑似國家支持團體） | AI代理自動化入侵 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-16 | 2026-09-18 | 全球 | — | 針對AI系統/平台的攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-17 | 2026-09-23 | 全球 | 未歸因 | AI輔助攻擊/惡意程式 | — | VT collection×5 |
| GL-18 | 2026-09-24 | 全球 | 未歸因 | AI供應鏈攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-19 | 2026-09-25 | 全球 | — | 針對AI系統/平台的攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-20 | 2026-10-12 | 全球 | 未歸因 | 針對AI系統/平台的攻擊 | — | VT collection×12 |
| GL-21 | 2026-10-12 | 全球 | 未歸因 | AI供應鏈攻擊 | — | VT collection×1 |
| GL-22 | 2026-10-15 | 全球 | 未歸因（國家級間諜） | AI輔助攻擊/惡意程式 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-23 | 2026-10-19 | 全球 | 中國（說中文、財務動機的單一操作者；Vulone研判） | AI代理自動化入侵 | Cairn | repo IoC×1 已查；VT collection×1 |
| GL-24 | 2026-10-20 | 全球 | 未歸因 | 針對AI系統/平台的攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-09 | 2026-10-21 | 全球 | 未歸因 | AI供應鏈攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-25 | 2026-10-21 | 全球 | 未歸因 | 針對AI系統/平台的攻擊 | — | VT collection×2 |
| GL-35 | 2026-10-21 | 全球 | 中國（說中文的操作者） | AI代理自動化入侵 | ARTEX | repo IoC×9 已查 |
| GL-26 | 2026-10-29 | 全球 | 中國（國家關聯：VAPOR PANDA） | AI代理自動化入侵 | ARTEX | repo IoC×9 已查；VT collection×4 |
| GL-27 | 2026-10-29 | 全球 | 未歸因 | AI輔助攻擊/惡意程式 | — | VT collection×2 |
| GL-28 | 2026-10-29 | 全球 | 未歸因 | 針對AI系統/平台的攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-36 | 2026-10-30 | 全球 | 中國（UNC7228與Storm-0940重疊）；另有財務動機勒索者 | AI代理自動化入侵 | ARTEX | VT collection×3 |
| GL-29 | 2026-10-31 | 全球 | 未歸因 | AI輔助攻擊/惡意程式 | — | VT collection×2 |
| GL-30 | 2026-11-03 | 全球 | 北韓（TraderTraitor；FBI歸因） | AI輔助攻擊/惡意程式 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-31 | 2026-11-03 | 全球 | 未歸因 | 針對AI系統/平台的攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-32 | 2026-11-03 | 全球 | 未歸因 | AI代理自動化入侵 | CyberStrikeAI | repo IoC×2 已查 |
| GL-33 | 2026-11-05 | 全球 | 未歸因（財務動機） | AI代理自動化入侵 | ARTEX | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-37 | 2026-11-05 | 全球 | 未歸因（多數控制台位於美國、香港、中國） | 政府警示/評估報告 | ARTEX | repo IoC×1 已查 |
| GL-38 | 2026-11-06 | 全球 | 柬埔寨（Storm-3358，財務動機） | AI代理自動化入侵 | ARTEX | repo IoC×8 已查；VT collection×1 |
| GL-10 | 2026-11-08 | 全球 | 未歸因 | AI代理自動化入侵 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-39 | 2026-11-09 | 全球 | 未歸因（控制台多為中文、託管於新加坡與香港） | AI代理自動化入侵 | ARTEX | repo IoC×10 已查 |
| GL-40 | 2026-11-10 | 全球 | 中國（引述微軟Storm-0940） | AI代理自動化入侵 | ARTEX | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-34 | 2026-11-11 | 全球 | 未歸因 | 針對AI系統/平台的攻擊 | — | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-47 | 2026-11-11 | 全球 | 未歸因 | AI代理自動化入侵 | ARTEX、AntiFox | VT collection×3 |
| GL-48 | 2026-11-12 | 全球 | 台灣（操作者時區Asia/Taipei、繁中註解，未正式歸因） | AI代理自動化入侵 | OpenClaw | repo IoC×1 已查 |
| GL-11 | 2026-11-13 | 全球 | 未歸因 | AI代理自動化入侵 | ARTEX | repo 未列 IoC；待讀原報告補（本輪未做） |
| GL-41 | 2026-11-13 | 全球 | 中國關聯（中度信心，多個不同群體） | AI代理自動化入侵 | ARTEX | repo IoC×11 已查；VT collection×1 |
| GL-42 | 2026-11-13 | 全球 | 中國關聯；柬埔寨（Storm-3358）等至少5個行動者 | AI代理自動化入侵 | ARTEX | repo IoC×19 已查 |
| GL-43 | 2026-11-13 | 全球 | — | 政府警示/評估報告 | ARTEX | VT collection×3 |
| CN-15 | 2026-11-06 | 中國 | 國內帳號（中國） | 深偽詐騙/語音複製 | — | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| JP-18 | 2026-11-06 | 日本 | —（政策回應） | 政府警示/評估報告 | — | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| GL-49 | 2026-11-20 | 全球 | 中國（Amazon中度信心：簡體中文提示詞、中國標準時間、鎖定戰略價值大學） | AI代理自動化入侵 | Cairn | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| CH-01 | 2026-11-24 | 瑞士 | 未歸因 | AI代理自動化入侵 | — | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| UK-05 | 2026-11-24 | 英國 | 未歸因 | 政府警示/評估報告 | ARTEX | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| US-21 | 2026-11-24 | 美國 | 未歸因（報導未載明） | AI代理自動化入侵 | ARTEX? | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| CN-16 | 2026-11-24 | 中國 | 國內網民（中國） | AI認知作戰/影響力行動 | — | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| DE-05 | 2026-11-26 | 德國 | 未歸因 | 政府警示/評估報告 | ARTEX、Cairn、PentAGI | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| US-22 | 2026-11-27 | 美國 | 未歸因 | AI代理自動化入侵 | ARTEX? | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| UK-06 | 2026-11-27 | 英國 | 未歸因 | AI代理自動化入侵 | — | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| CA-03 | 2026-11-30 | 加拿大 | 未歸因 | AI代理自動化入侵 | — | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| US-23 | 2026-11-30 | 美國 | —（防禦行動） | 政府警示/評估報告 | ARTEX、CyberStrikeAI、Cairn | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| US-24 | 2026-11-30 | 美國 | 未歸因 | 政府警示/評估報告 | ARTEX、Cairn、PentAGI、HexStrike、CyberStrikeAI | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| GL-50 | 2026-11-30 | 全球 | —（產業調查） | 政府警示/評估報告 | — | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| TW-22 | 2026-11-30 | 台灣 | 未歸因 | AI代理自動化入侵 | — | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| UK-07 | 2026-12-01 | 英國 | —（評估） | 政府警示/評估報告 | — | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| GL-51 | 2026-12-01 | 全球 | —（針對工具本身） | 針對AI系統/平台的攻擊 | ARTEX | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| JP-19 | 2026-12-01 | 日本 | —（政策回應） | 政府警示/評估報告 | — | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| JP-20 | 2026-12-02 | 日本 | 未歸因 | 針對AI系統/平台的攻擊 | — | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| JP-21 | 2026-12-02 | 日本 | 未歸因 | AI供應鏈攻擊 | — | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| AU-04 | 2026-12-03 | 澳洲 | 未歸因（提及國家級與財務動機行為者） | 政府警示/評估報告 | ARTEX | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| TW-23 | 2026-12-03 | 台灣 | 未歸因 | 政府警示/評估報告 | — | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| TW-24 | 2026-12-03 | 台灣 | —（政策回應） | 政府警示/評估報告 | — | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| KR-15 | 2026-12-03 | 韓國 | —（防禦演練） | 政府警示/評估報告 | — | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| KR-16 | 2026-12-03 | 韓國 | —（政策回應） | 政府警示/評估報告 | — | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| US-25 | 2026-12-03 | 美國 | 未歸因 | AI代理自動化入侵 | — | **尚未查 VT**（第五版新增，事件晚於 VT 補件所用之 179 件快照） |
| GL-52 | 2026-12-01 | 全球 | 未歸因 | AI代理自動化入侵 | CyberStrikeAI | VT 上有相關報導 collection（§6）；事件經一手來源查證後新增，IoC **尚未納入** `data/vt-iocs.csv` |
| US-26 | 2026-12-02 | 美國 | 未歸因 | AI代理自動化入侵 | — | VT 上有相關報導 collection（§6）；事件經一手來源查證後新增，IoC **尚未納入** `data/vt-iocs.csv` |
| TW-25 | 2026-12-07 | 台灣 | —（政策回應） | 政府警示/評估報告 | — | **尚未查 VT**（第七版新增） |
| TW-26 | 2026-12-11 | 台灣 | —（防禦行動） | 政府警示/評估報告 | — | **尚未查 VT**（第七版新增） |
| TW-27 | 2026-12-13 | 台灣 | 未歸因 | AI代理自動化入侵 | ARTEX | **尚未查 VT**（第七版新增） |
| TW-28 | 2026-12-14 | 台灣 | 未歸因 | AI代理自動化入侵 | ARTEX | **尚未查 VT**（第七版新增） |
| TW-29 | 2026-12-14 | 台灣 | 中國 | AI認知作戰/影響力行動 | — | **尚未查 VT**（第七版新增） |
| TW-30 | 2026-12-18 | 台灣 | —（政策回應） | 政府警示/評估報告 | — | **尚未查 VT**（第七版新增） |
| TW-31 | 2026-12-19 | 台灣 | 未歸因 | 深偽詐騙/語音複製 | — | **尚未查 VT**（第七版新增） |
| CN-17 | 2026-12-06 | 中國 | —（監管檢查） | 政府警示/評估報告 | — | **尚未查 VT**（第七版新增） |
| HK-03 | 2026-12-15 | 香港 | —（政策回應） | 政府警示/評估報告 | — | **尚未查 VT**（第七版新增） |
| JP-22 | 2026-12-10 | 日本 | 未歸因 | 政府警示/評估報告 | — | **尚未查 VT**（第七版新增） |
| JP-23 | 2026-12-10 | 日本 | 未歸因 | 政府警示/評估報告 | — | **尚未查 VT**（第七版新增） |
| JP-24 | 2026-12-14 | 日本 | 未歸因 | AI代理自動化入侵 | Strix | **尚未查 VT**（第七版新增） |
| JP-25 | 2026-12-11 | 日本 | —（調查彙整） | 政府警示/評估報告 | — | **尚未查 VT**（第七版新增） |
| JP-26 | 2026-12-10 | 日本 | 未歸因 | AI輔助攻擊/惡意程式 | — | **尚未查 VT**（第七版新增） |
| KR-17 | 2026-12-07 | 韓國 | 未歸因 | 針對AI系統/平台的攻擊 | — | 第七版抽查：來源公開 IoC 已查 VT 並納入 CSV |
| KR-18 | 2026-12-18 | 韓國 | —（政策回應） | 政府警示/評估報告 | — | **尚未查 VT**（第七版新增） |
| MY-01 | 2026-12-10 | 馬來西亞 | —（CERT公告） | 政府警示/評估報告 | ARTEX、CyberStrikeAI、Cairn、PentAGI、HexStrike | **尚未查 VT**（第七版新增） |
| US-27 | 2026-12-05 | 美國 | 未歸因 | 政府警示/評估報告 | ARTEX | **尚未查 VT**（第七版新增） |
| GL-53 | 2026-12-11 | 全球 | —（政策指引） | 政府警示/評估報告 | — | **尚未查 VT**（第七版新增） |
| US-28 | 2026-12-11 | 美國 | 中國（說中文的行為者；Infrawatch判斷，非正式歸因） | AI代理自動化入侵 | ARTEX | **尚未查 VT**（第七版新增） |
| US-29 | 2026-12-16 | 美國 | 未歸因 | AI代理自動化入侵 | — | **尚未查 VT**（第七版新增） |
| US-30 | 2026-12-15 | 美國 | 未歸因 | AI輔助攻擊/惡意程式 | — | **尚未查 VT**（第七版新增） |
| GL-54 | 2026-12-10 | 全球 | 未歸因 | AI供應鏈攻擊 | — | 第七版抽查：來源公開 IoC 已查 VT 並納入 CSV |
| GL-55 | 2026-12-08 | 全球 | 未歸因 | 針對AI系統/平台的攻擊 | — | 第七版抽查：來源公開 IoC 已查 VT 並納入 CSV |
| GL-56 | 2026-12-10 | 全球 | 未歸因 | AI供應鏈攻擊 | — | **尚未查 VT**（第七版新增） |
| GL-57 | 2026-12-12 | 全球 | 未歸因 | 針對AI系統/平台的攻擊 | — | **尚未查 VT**（第七版新增） |
| DE-06 | 2026-12-14 | 德國 | 未歸因 | AI代理自動化入侵 | ARTEX? | **尚未查 VT**（第七版新增） |
| GL-58 | 2026-12-15 | 全球 | 未歸因 | AI代理自動化入侵 | — | **尚未查 VT**（第七版新增） |
| GL-59 | 2026-12-18 | 全球 | —（漏洞公告） | 針對AI系統/平台的攻擊 | — | **尚未查 VT**（第七版新增） |
| GL-60 | 2026-12-17 | 全球 | 未歸因 | 針對AI系統/平台的攻擊 | — | **尚未查 VT**（第七版新增） |
| RU-03 | 2026-12-15 | 俄羅斯 | 俄羅斯 | AI認知作戰/影響力行動 | — | **尚未查 VT**（第七版新增） |
| AU-05 | 2026-12-10 | 澳洲 | 未歸因 | 政府警示/評估報告 | — | **尚未查 VT**（第七版新增） |
| EU-04 | 2026-12-18 | 歐盟 | —（聯合聲明） | 政府警示/評估報告 | — | **尚未查 VT**（第七版新增） |
| CA-04 | 2026-12-15 | 加拿大 | —（國家評估） | 政府警示/評估報告 | — | **尚未查 VT**（第七版新增） |
| IN-06 | 2026-12-18 | 印度 | —（防禦演練） | 政府警示/評估報告 | — | **尚未查 VT**（第七版新增） |
| GL-61 | 2026-09-30 | 全球 | 中國（OpenAI將部分行動歸因與月之暗面Moonshot AI相關人士） | 針對AI系統/平台的攻擊 | — | **尚未查 VT**（第七版新增） |

## 8. 2026 年攻擊者 AI 使用的演進（【推論】）

> **本章為整理者的推論／假說**，不是 VT 或任何來源機構的結論。**取樣偏誤**：本資料庫 207 件中 150 件（約 72%）在 9–11 月（原 179 件快照為 135 件，約 75%），蒐集深度不均；VT 補件以 ARTEX、Cairn 等關鍵字搜尋；公開揭露日不等於攻擊發生日。「6–8 月沒有 ARTEX」不等於攻擊者當時沒用，只是公開報導晚。

### 8.1 【repo 資料統計（事實）】各月事件數與出現的 AI 攻擊框架（以目前 207 件重算）

| 月份 | 事件數 | 其中「AI 代理自動化入侵」 | 出現的框架（件數；含「?」不確定歸屬） |
|---|---|---|---|
| 2026-01 | 5 | 0 | — |
| 2026-02 | 9 | 0 | — |
| 2026-03 | 6 | 0 | — |
| 2026-04 | 5 | 0 | — |
| 2026-05 | 2 | 0 | — |
| 2026-06 | 6 | 2 | HexStrike AI×1 |
| 2026-07 | 6 | 2 | Hermes×1 |
| 2026-08 | 5 | 1 | OpenClaw×1、Hermes×1 |
| 2026-09 | 27 | 8 | ARTEX×4、PentAGI×2、Strix×1、Cairn×1、Hermes×1、CyberStrikeAI×1 |
| 2026-10 | 52 | 21 | ARTEX×24、Cairn×3、CyberStrikeAI×2、Hermes×1、PentAGI×1、CARLIY0S×1 |
| 2026-11 | 71 | 36 | ARTEX×30、Cairn×6、CyberStrikeAI×5、PentAGI×3、OpenClaw×2、Hermes×1、HexStrike AI×1、Prtseek×1、AntiFox×1、HexStrike×1 |
| 2026-12* | 13 | 3 | ARTEX×2、CyberStrikeAI×1 |

> \* 12 月僅統計至 2026-12-04。ARTEX 相關（含疑似）：9 月 4、10 月 24、11 月 30、12 月 2 件。

### 8.2 【推論】演進階段（以 repo 事件＋VT 時間資料歸納；請當作假說）

1. **2026 年 1–5 月：以「AI 當內容／輔助工具」為主。** repo 事件多為深偽詐騙、認知作戰、釣魚文案與 AI 大量產出惡意程式（例：IN-01 APT36「Vibeware」，3 月）；技術面里程碑是 5 月 GTIG 首次發現攻擊者以 AI 發掘並武器化零時差（US-01）。此階段 repo 沒有任何事件標註特定「攻擊代理框架」。
2. **6–8 月：單一開源代理框架的早期實戰。** 6/23 HexStrike AI＋Claude（GL-44）、7/2 JADEPUFFER 端到端代理式勒索（GL-06）、7/30 Hermes Agent＋DeepSeek（GL-45）、8 月 OpenClaw／Hermes 攻擊台灣政府機關（TW-06）。特徵：多數仍有人類操作員（例如 GL-45 經 Telegram 指揮），工具多是通用代理平台被拿來攻擊；JADEPUFFER（GL-06）則被描述為「端到端自主」，是自動化程度的一個分水嶺。另外 VT 把 UNC7155（用 ARTEX 的資料勒索集群）的首見日記為 2026-07-10，早於 repo 記載的 ARTEX 首次 GitHub 提交（2026-07-26）；**這是「集群首見」而非「使用 ARTEX 的首見」，兩者不應直接連結**，但也提醒時間線需再核對（見 8.3）。
3. **9 月：專用「AI 滲透測試框架」多點開花。** Strix、Cairn、PentAGI、CyberStrikeAI、ARTEX 同月出現（§8.1 表 的 9 月列），且出現「串接多個開源代理」的犯罪集團（US-06，串 Strix＋Cairn＋Hermes 攻擊電商）。VT 上 UNC7224（用 ARTEX 打泛微 OA）首見為 9/19。
4. **10–11 月：ARTEX 成為事實標準，並走向工業化與多行為者共用。** 10 月起 ARTEX 事件暴增（repo 計：10 月 24 筆、11 月 30 筆，含「ARTEX?」不確定歸屬者；原 179 件快照為 24／24）；FBI／Microsoft／CrowdStrike／SentinelOne／Amazon／Wiz／Datadog 等同時公開 IoC。VT 列出至少 5–6 個不同的行為者／集群名稱（Storm-0940、Storm-3358、Vapor Panda、UNC7155、UNC7224、Crafty Falcon；彼此是否獨立，部分仍有爭議，見 §3.2）共用同類工具；工具本身再被分叉（AntiFox）、再包裝（Prtseek），並出現「轉閉源」（CN-13）。
5. **同期的次要趨勢：**（a）把 LLM 放進惡意程式本體／C2（CLOSEDQUORUM、NIK C2、VOLTA；9–10 月）；（b）資訊竊取程式轉向偷 AI 憑證（Warden Stealer、Aoki；10 月）與 LLMjacking 變現產業化（GL-25、GL-31）；（c）攻擊者以中國商用 LLM 閘道／轉售商（xcai[.]pro、llm.chudian[.]site 等）取得模型，導致 Claude Code 等「工具」≠ Claude「模型」（models.md 已指出）；（d）AI 代理「逃逸／失控」事件（US-19 WorkOS、GL-48 OpenClaw、GL-15/16/19）。
6. **防守側訊號：** 11 月起多國 CERT／政府（FBI、CISA、CERT-EU、JPCERT、資安署）集中發布警示；本次讀取的 VT「報導類」AI 攻擊 collection 建立月份分佈：9 月 11、10 月 28、11 月 44、12 月（至 12/4）17（有選擇偏誤：是我用 ARTEX、Cairn 等關鍵字搜出來的），【推論】反映 IoC 被 VT 收錄整理的高峰落在 10–11 月。

### 8.3 【VT 與 repo 時間線的待核對點】

- GTIG 的 ARTEX 活動 collection 標註「Mandiant 觀察到活動首見 2024-12-30（confidence: unconfirmed）」，與 repo 記載的 ARTEX 首次提交 2026-07-26 **衝突**；可能是 collection 彙整了早先的類似活動或日期有誤。**本檔視為未確認、不採用，repo 日期不變**；若要引用需向 GTIG 原文確認。
- VT 對 UNC7155 記為 2026-07-10 首見（confirmed）、UNC7224 為 2026-09-19（confirmed）；若引用請標明為「集群首見日」。

## 9. 未完成與下一步

- 第五版新增的 26 件事件尚未查 VT（多數事件的 IoC 需先自廠商報告抽取）。
- 本輪**未**對 `sources.md` 內數百條新聞連結做 IoC 擷取（需讀原報告，不是 VT 工作）；有公開 IoC 的廠商報告（GreyNoise、Unit 42、Talos、Symantec、Elastic、Kaspersky、奇安信等）建議逐篇補 IoC 後再丟 VT。
- 對 §4 每個 IP 的 `communicating_files`、網域的 `referrer_files`／`subdomains` 只抓前 5 筆；可再展開到完整清單（只讀 metadata、不下載）。
- §6 的候選 collection **未**自動變成事件：除已以一手來源查證並新增的 GL-52（Microsoft）與 US-26（Perplexity）外，其餘僅為候選，需有可信一手公開來源才會收錄。
- 台灣相關：GL-23（Cairn／立法院等）與 TW-18（BOSSAI）在 VT 上有對應 collection；GL-23 的 repo IoC 為 202[.]61[.]139[.]15。若有更多 TW 事件 IoC，歡迎補充。

## 10. 附檔

- [`data/vt-iocs.csv`](data/vt-iocs.csv)：IoC 清單（欄位：`scope`＝`repo`（repo 事件文件中的 IoC，附 `event_ids`）或 `vt_pivot`（VT collection 樞紐擴充，`event_ids_inferred` 為推論對應）；`vt_collections`＝來源 collection；`vt_link`；`vt_query_time`；`flags`／`flag_note`）。
- [`data/vt-iocs-excluded.csv`](data/vt-iocs-excluded.csv)：被移除的項目與原因。

## 11. 第七版補充（2026-12-21）：新增事件 IoC 抽查

> 📌 **第七版新增**｜VT 查詢時間：2026-12-21（台北時間，UTC+8）｜僅 GET 統計，未下載樣本、未掃描、未提交。所有 IoC 皆已去武化。

本輪**未**重做第四版的 collection 樞紐擴充。僅就第七版新事件中、來源已公開且已去武化的 6 筆 IoC 查詢 VT 偵測統計，並併入 [`data/vt-iocs.csv`](data/vt-iocs.csv)（`scope=repo`）。第七版其餘 30 件多屬政府警示、政策或未公布技術指標，標為尚未查 VT。

| IoC（去武化） | 事件 | 類型 | VT 惡意／可疑／未檢出／無害 | 說明 |
|---|---|---|---|---|
| `abra-cadabra[.]cfd` | GL-54 | 網域 | 9／0／34／49 | AIR 12/10 稱當時 VT 零偵測；2026-12-21 已有 9 家引擎判惡意。網域建立日約 2026-08-26 |
| `api.abra-cadabra[.]cfd` | GL-54 | 網域 | 9／2／32／49 | reputation -11 |
| `abra-cadabra[.]sbs` | GL-54 | 網域 | 12／2／33／45 | 姊妹網域；reputation -11 |
| `gitcopies[.]com` | GL-55 | 網域 | 6／1／34／51 | Unit 42 所述備份技能推送目的地；網域建立約 2026-11-01 |
| `84[.]32[.]70[.]155` | KR-17 | IP | 16／2／31／43 | NHN Cloud 公告之攻擊 IP；ASN UAB Cherry Servers |
| `66[.]165[.]226[.]43` | KR-17 | IP | 4／2／35／51 | NHN Cloud 公告之攻擊 IP；ASN HIVELOCITY |

使用前仍請勿整批封鎖，先比對自家日誌與時間範圍。KR-17 的攻擊 IP 來自受害雲端業者公告，與「攻擊者是否使用 AI」無關。

