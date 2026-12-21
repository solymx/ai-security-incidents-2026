# 加拿大：2026年AI相關資安事件

[← 回到總覽](../../README.md)

🆕＝2026-11-21第二版新增（9–11月深度擴充）；🧨＝2026-11-22第三版新增（ARTEX專題，見[artex.md](../../artex.md)）；🧠＝2026-11-24第四版新增（AI模型專題，見[models.md](../../models.md)）；📈＝2026-12-04第五版新增（逐月趨勢；含補漏）；📌＝2026-12-21第七版新增（12/4–12/21；含9月補漏）；🔄＝第二／三版補充細節；`ARTEX`等標籤＝涉及之AI攻擊框架（`ARTEX?`＝同波疑似、未證實）。

本國為主要受害方／發布國之事件：**4 件**；本國為歸因來源之跨國事件：**0 件**；本國受波及之跨國事件：**1 件**。資料期間 2026-01-01 至 2026-12-15，依日期排序。

## 事件列表

| ID | 日期 | 事件 | 類別 | 手法／AI角色 | 受害對象 | 影響 | 歸因來源 | 可信度 | 來源 |
|---|---|---|---|---|---|---|---|---|---|
| CA-01 | 2026-09-29 | `ARTEX/CyberStrikeAI/PentAGI` 加拿大網安中心：聯邦政府網站遭可疑活動（含疑似AI代理）掃描；追蹤ARTEX、CyberStrikeAI、PentAGI等AI攻擊工具 | AI代理自動化入侵 | 全球觀測到的AI攻擊工具基礎設施約46%為ARTEX、28% CyberStrikeAI、14% PentAGI；來自ARTEX伺服器的攻擊持續數月鎖定加拿大多產業 | 加拿大政府網站與多產業組織 | —（未確認入侵） | 未歸因 | 🟢高 | [cyber.gc.ca](https://www.cyber.gc.ca/en/news-events/cyber-threat-actors-increasingly-use-automated-ai-enabled-tools-cyber-attacks) |
| CA-02 | 2026-10-21 | 🧨 `ARTEX` 加拿大網安中心網路威脅快報：代理式AI加速網路攻擊（Storm-0940／ARTEX） | 政府警示/評估報告 | 說明Storm-0940以ARTEX自動化入侵；建議抗釣魚MFA、最小權限、審查第三方應用程式、修補、完整日誌、預先授權的隔離措施與離線備份 | 加拿大組織 | —（快報） | 中國（國家關聯Storm-0940，引述微軟） | 🟢高 | [cyber.gc.ca](https://www.cyber.gc.ca/en/guidance/cyber-threat-bulletin-agentic-artificial-intelligence-accelerating-cyber-attacks) |
| CA-03 | 2026-11-30 | 📈 加拿大政府偵測到疑似使用AI工具者入侵：全球事務部出口管制系統Nexcol約12.5萬份檔案受影響，部分公開網頁預防性下線 | AI代理自動化入侵 | 首席資訊官辦公室聲明稱近數週在政府網路偵測到「看似使用AI工具」的惡意行為者之未授權活動；外長辦公室稱11/25察覺、3天後服務恢復 | 加拿大全球事務部出口管制與許可系統（Nexcol）使用者 | 近12.5萬份檔案受影響；約4,600名個人或組織受波及並已通知；部分政府公開網頁為套用修補而預防性下線 | 未歸因 | 🟡中 | [reuters.com](https://www.reuters.com/5f374b32b07b/world/canada-detects-unauthorized-network-activity-linked-ai-enabled-actors-2026-12-01/)<br>[bbc.com](https://www.bbc.com/news/articles/cqpv9dyxm4e3o) |
| CA-04 | 2026-12-15 | 📌 加拿大通訊安全局（CSE）《2027–2028國家網路威脅評估》：對手加快導入AI，AI代理能以過去需整個團隊的規模執行多目標複雜網攻；同日聯邦公布AI網安行動計畫 | 政府警示/評估報告 | 評估稱俄羅斯、中國等國家正強化攻擊能力並預先佈建於西方系統；AI代理能執行複雜且多目標的網攻、改變攻擊速度；CSE稱前沿AI強化防禦，同時「挑戰現代密碼學的根基」；加拿大總理卡尼12/15在G20表示網攻規模「過去幾個月大概成長十倍」；政府同日公布因應AI網路威脅的聯邦行動計畫，並呼籲民眾備妥現金以防數位中斷 | 加拿大關鍵基礎設施、政府與企業（評估範圍） | 評估性文件；CBC稱全球事務部NEXCOL（約12.5萬份文件，見CA-03）仍在處理中 | —（國家評估） | 🟢高 | [cbc.ca](https://www.cbc.ca/news/politics/ai-cyberattacks-report-9.7462628) |

## 事件補充說明

- **CA-03**：政府聲明由路透（11/30）與BBC轉述，未能直接開啟加拿大政府原始聲明，故列中；總理Carney稱此類攻擊將「更普遍」。未公布所用框架
- **CA-04**：來源為CBC 12/15報導；CSE評估PDF（cyber.gc.ca）自本環境未驗證，未列為來源。與CA-03（11/30 Global Affairs遭AI工具入侵）、CCCS既有公告為不同發布

## 交叉引用：涉及加拿大的跨國／他國事件

以下事件主檔在他國或「全球」，但加拿大為受害方或攻擊目標之一。

| ID | 日期 | 主檔 | 事件 | 可信度 |
|---|---|---|---|---|
| US-14 | 2026-11-12 | [美國](../united-states/README.md) | Unit 42：CL-STA-1238以客製化Cairn自主攻擊框架對至少19個組織發動25次行動，10個成功（半導體、美國國防政策、人權團體） | 🟢高 |
