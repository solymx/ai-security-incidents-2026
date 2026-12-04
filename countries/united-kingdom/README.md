# 英國：2026年AI相關資安事件

[← 回到總覽](../../README.md)

🆕＝2026-11-21第二版新增（9–11月深度擴充）；🧨＝2026-11-22第三版新增（ARTEX專題，見[artex.md](../../artex.md)）；🧠＝2026-11-24第四版新增（AI模型專題，見[models.md](../../models.md)）；📈＝2026-12-04第五版新增（逐月趨勢；含補漏）；🔄＝第二／三版補充細節；`ARTEX`等標籤＝涉及之AI攻擊框架（`ARTEX?`＝同波疑似、未證實）。

本國為主要受害方／發布國之事件：**7 件**；本國為歸因來源之跨國事件：**0 件**；本國受波及之跨國事件：**0 件**。資料期間 2026-01-01 至 2026-12-03，依日期排序。

> ⚠️ 資料限制：9–11月僅NCSC評估與媒體報導；未找到英國官方公布之ARTEX受害個案。

## 事件列表

| ID | 日期 | 事件 | 類別 | 手法／AI角色 | 受害對象 | 影響 | 歸因來源 | 可信度 | 來源 |
|---|---|---|---|---|---|---|---|---|---|
| UK-01 | 2026-10-06 | ASOS資安事件：攻擊者以竊得員工憑證存取第三方平台（含AI代理式行銷平台）並對顧客推播未授權通知 | 針對AI系統/平台的攻擊 | 以竊得憑證登入第三方平台（報導指含Simon AI代理式行銷平台）發送未授權推播；姓名與聯絡資料遭存取 | ASOS顧客 | 姓名、聯絡資訊遭存取；付款卡與密碼未受影響 | 未歸因 | 🟡中 | [ncsc.gov.uk](https://www.ncsc.gov.uk/news/incident-affecting-asos-customers)<br>[infosecurity-magazine.com](https://www.infosecurity-magazine.com/news/asos-data-breach-stolen-employee/) |
| UK-04 | 2026-10-24 | 🆕 `ARTEX` 英國進入警戒：評估北京支持的Storm-0940 AI駭客行動對英國的影響 | 政府警示/評估報告 | 評估ARTEX相關Storm-0940行動是否波及英國組織 | 英國組織 | — | 中國（國家關聯：Storm-0940） | 🟡中 | [telegraph.co.uk](https://www.telegraph.co.uk/business/2026/10/24/uk-on-alert-over-beijing-backed-ai-hacking-spree/) |
| UK-02 | 2026-11-03 | NCSC評估《AI與網路入侵》：2028年前英國CNI高度可能遭AI驅動惡意程式勒索攻擊 | 政府警示/評估報告 | 三種情境評估至2028；AI加速漏洞發現與利用，CNI舊系統與AI導入擴大攻擊面 | 英國關鍵基礎設施 | — | — | 🟢高 | [ncsc.gov.uk](https://www.ncsc.gov.uk/report/artificial-intelligence-and-cyber-intrusion) |
| UK-03 | 2026-11-03 | Bitdefender：英國某學校聯盟遭3AM勒索軟體入侵，攻擊行為呈現「AI代理迴圈」特徵 | AI代理自動化入侵 | 指令每40–100秒重複且逐次微調，研判為AI生成命令與自動代理迴圈；竊取Veeam憑證、Mimikatz、建立後門網域管理員、設定跨網域信任、刪除備份後加密 | 英國學校（未具名） | 約50台可達主機中37台遭加密；財務資料遭竊 | 未歸因（3AM勒索軟體附屬成員） | 🟡中 | [bleepingcomputer.com](https://www.bleepingcomputer.com/news/security/uk-school-estate-hit-by-3am-ransomware-in-suspected-ai-assisted-attack/) |
| UK-05 | 2026-11-24 | 📈 `ARTEX` 英國NCSC部落格〈熟悉的弱點、更快的利用〉：自9月起AI輔助攻擊明顯上升，ARTEX「幾乎成為此類活動的代名詞」 | 政府警示/評估報告 | NCSC指出多產業組織通報攻擊者使用「代理式攻擊框架」，在數分鐘內從探索走到利用；被利用的弱點並不新（程式碼庫中誤提交的憑證、IaC錯誤設定、預設憑證、API弱點）；結合低成本開放模型或非法API轉售商；框架「吵雜」，以請求暴增、端點與參數多樣、錯誤率上升為偵測特徵 | 英國多產業組織（未具名） | 部分服務停擺或系統遭入侵，成為後續代理或人工活動的立足點 | 未歸因 | 🟢高 | [ncsc.gov.uk](https://www.ncsc.gov.uk/sites/default/files/2026-12/Familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks.pdf) |
| UK-06 | 2026-11-27 | 📈 英國勞工與退休金部（DWP）遭網攻下線線上服務：政府稱為「由AI工具輔助的蓄意攻擊」，首相在國會委員會稱「AI很可能協助」 | AI代理自動化入侵 | 11/26 DWP偵測到可疑活動並預防性下線部分服務；DWP、NCSC與政府網路協調中心後來認定為蓄意攻擊，且「由AI工具促成」；首相Burnham 11/30稱「活動的速度與性質」顯示AI協助，並稱本月通報NCSC的AI輔助攻擊多於過去六個月總和 | 英國DWP（Universal Credit、退休金與福利線上系統） | 數百萬人一度無法使用線上福利與退休金系統；Universal Credit平台於12/02恢復，其他服務分階段復原；稱無證據顯示個資遭竊、定期給付不受影響 | 未歸因 | 🟢高 | [gov.uk](https://www.gov.uk/government/news/temporary-disruption-to-some-dwp-online-services)<br>[bbc.co.uk](https://www.bbc.co.uk/news/articles/cm0evxd9x850o)<br>[bbc.co.uk](https://www.bbc.co.uk/news/articles/crp3e92v4z43o) |
| UK-07 | 2026-12-01 | 📈 英國NCSC＋AISI：「GPT Astra」前沿模型在無預設入侵路徑的受防護網路模擬中自主完成複雜攻擊鏈，AI攻擊能力出現「重大躍升」 | 政府警示/評估報告 | AISI與NCSC測試：2026年初最新模型連較簡單的挑戰都無法完成；數月後「Claude Mythos」世代可完成含已知漏洞路徑的挑戰但不穩定；GPT Astra世代則在沒有可利用路徑下找到並執行複雜攻擊路徑、自行研究並改造工具 | —（受控評估環境） | NCSC稱不應解讀為AI能可靠入侵任何受防護組織；測試模型不含公開模型的護欄；但「可能甚至很可能」能自主入侵部分英國企業網路 | —（評估） | 🟢高 | [ncsc.gov.uk](https://www.ncsc.gov.uk/sites/default/files/2026-12/A-major-step-change-in-AIs-offensive-cyber-capability-demands-a-response.pdf) |

## 事件補充說明

- **UK-01**：NCSC確認事件但未提及AI；AI平台角色出自媒體
- **UK-04**：媒體報導，未見英國官方公布受害個案
- **UK-03**：AI參與為「疑似」，Bitdefender無法取得攻擊者主機
- **UK-05**：PDF內載明發布日為2026年11月24日；文中另提及Cairn、PentAGI、RedAmon、Xalgorix、Darkmoon。對照UK-02（11/03）與UK-07
- **UK-06**：GOV.UK頁面首發於11/27、12/03更新；未公布攻擊者、所用框架或模型；BBC引述首相與國會委員會說法（11/30）
- **UK-07**：PDF載明發布日2026年12月1日；為受控評估，非實戰事件；models欄位為受測模型世代名稱，非攻擊者使用之模型

