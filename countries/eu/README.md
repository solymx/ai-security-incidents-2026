# 歐盟：2026年AI相關資安事件

[← 回到總覽](../../README.md)

🆕＝2026-11-21第二版新增（9–11月深度擴充）；🧨＝2026-11-22第三版新增（ARTEX專題，見[artex.md](../../artex.md)）；🧠＝2026-11-24第四版新增（AI模型專題，見[models.md](../../models.md)）；📌＝2026-12-21第七版新增（12/4–12/21；含9月補漏）；🔄＝第二／三版補充細節；`ARTEX`等標籤＝涉及之AI攻擊框架（`ARTEX?`＝同波疑似、未證實）。

本國為主要受害方／發布國之事件：**4 件**；本國為歸因來源之跨國事件：**0 件**；本國受波及之跨國事件：**0 件**。資料期間 2026-01-01 至 2026-12-18，依日期排序。

> ⚠️ 資料限制：歐盟執委會事件經發言人證實，但技術細節（是否ARTEX）僅見Politico報導。

## 事件列表

| ID | 日期 | 事件 | 類別 | 手法／AI角色 | 受害對象 | 影響 | 歸因來源 | 可信度 | 來源 |
|---|---|---|---|---|---|---|---|---|---|
| EU-01 | 2026-09 | ENISA 2026威脅態勢：國家關聯團體以代理式系統發動攻擊；AI輔助雲端入侵8分鐘取得管理權限 | 政府警示/評估報告 | AI主要用於加速既有攻擊；早期代理式AI案例；代理端點與企業瀏覽器成新攻擊面 | 歐盟成員國 | — | 國家關聯團體（未具名） | 🟢高 | [enisa.europa.eu](https://www.enisa.europa.eu/sites/default/files/2026-09/ENISA%20Threat%20Landscape%202026_Final.pdf) |
| EU-02 | 2026-11-05 | 🆕 `ARTEX` CERT-EU發布「從滲透測試到網路威脅：當心ARTEX」 | 政府警示/評估報告 | 說明ARTEX架構、遭濫用情形與偵測建議 | 歐盟機構 | —（警示） | — | 🟢高 | [cert.europa.eu](https://cert.europa.eu/blog/from-penetration-testing-to-cyber-threat-beware-of-artex) |
| EU-03 | 2026-11-19 | 🔄 🆕 `ARTEX` 歐盟執委會證實遭「AI工具」網攻：10/22偵測、10/26確認，人事系統Sysper與醫療報銷等應用下線多日 | AI代理自動化入侵 | 發言人11/19證實攻擊「以AI工具完成」、使用公開可得工具；Politico報導為ARTEX | 歐盟執委會 | 多個應用下線；尚無員工資料外洩證據；已通報EDPS | 未歸因（Politico稱使用ARTEX） | 🟢高 | [infosecurity-magazine.com](https://www.infosecurity-magazine.com/news/commission-ai-attack-systems/)<br>[heise.de](https://www.heise.de/news/Cyberangriff-auf-EU-Kommission-Verdacht-auf-KI-Tool-Artex-tagelange-Ausfaelle-11531596.html)<br>[therecord.media](https://therecord.media/european-commission-confirms-cyberattack-using-ai)<br>[euronews.com](https://www.euronews.com/2026/11/19/eu-commission-hit-by-large-scale-cyberattack-with-data-leakage-unknown)<br>[boannews.com](https://www.boannews.com/news/articleView.html?idxno=147398) |
| EU-04 | 2026-12-18 | 📌 ENISA、歐盟CSIRTs Network與Europol聯合聲明：AI進攻框架（AOF）已在歐盟境內被使用，AI由「顧問」轉為「操作者」，並點名NemesIIS（CVE-2026-142748）疫情式攻擊 | 政府警示/評估報告 | 聲明稱AI用於大規模漏洞發現及由已發布修補反推可用利用程式；AOF可利用錯誤設定、過度權限與暴露的密鑰；數個成員國已因相關事件進行應處；CSIRTs Network稱自動化漏洞發現與利用造成的營運壓力將是持續而非暫時；呼籲加強整備並使用善用AI的防禦框架；ENISA已發布因應AI威脅技術建議草案（公眾諮詢中），CERT-EU另有〈ARTEX〉與〈AI-driven attacks are here〉文章 | 歐盟成員國與歐盟機構之組織 | 聲明稱近期有造成多個成員國與聯盟實體嚴重中斷之風險；未公布受害數字 | —（聯合聲明） | 🟢高 | [enisa.europa.eu](https://www.enisa.europa.eu/news/joint-statement-on-the-increased-level-of-cyber-threat-activities-across-the-union) |

## 事件補充說明

- **EU-03**：官方發言人證實；The Record：薪資、休假、醫療報銷與翻譯服務中斷逾10日；執委會稱未發現職員資料大規模外洩證據、不知是否有贖金要求；為本年第三起執委會資安事件
- **EU-04**：ENISA新聞頁載明日期18 Dec 2026（搜尋索引顯示12/20）；與EU-03（歐盟執委會11/19遭AI工具攻擊）為不同發布
