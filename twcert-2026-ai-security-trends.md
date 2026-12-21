
# 2026年全年AI資安新聞趨勢演變（TWCERT/CC 專文草稿）

> **【草稿註記｜供主管審閱，刊登前請刪除本區塊】**
>
> - **備選標題**（TWCERT/CC 專欄標題多為 26～40 字、「主體＋動詞＋結果」句型、少用冒號）：
>   1. AI代理自動化入侵成為主流，2026年AI資安事件由內容偽造轉向全面攻防（建議主標）
>   2. 從深偽詐騙到AI代理入侵，2026年全年AI資安事件趨勢演變與防禦建議
>   3. 月均事件由5.5件增至逾50件，彙整243件公開事件看2026年AI資安趨勢
> - **版型說明**：TWCERT/CC 現行資安新聞無獨立「參考資料」區（來源於內文以「機構＋日期」交代），本稿依需求另附編號參考資料，若不合版型可刪除第七節、保留內文編號即可。
> - **資料出處**：統計數字與事件，來自 solymx/ai-security-incidents-2026 儲存庫 main 分支第七版（資料截止 2026-12-21）；事件逐筆附有公開原始來源。署名與資料庫對外稱呼，請主管決定。
> - **待確認事項**：(1) 「數發部長稱至少60個政府網站遭攻擊」「CyCraft 37家客戶」均為單一說法，已於內文標示出處性質；(2) 文末建議措施為依各國官方指引歸納，非逐字引述；(3) 全文正文約 8,000～9,000 字（含表格），若需單篇 2,000 字內版本，建議保留導言、表1、主軸一與第三節。
> - **去武化／機密檢查**：全文未列任何 IP、網域或金鑰；僅出現公開 CVE 編號與工具名稱。

**發布單位：TWCERT/CC｜發布日期：（待定）｜資料截止：2026-12-21**

## AI代理自動化入侵成為主流，2026年AI資安事件由內容偽造轉向全面攻防

2026年全年，全球公開揭露的AI相關資安事件，在型態與規模上出現明顯轉折。依「2026年全球AI相關資安事件資料庫」第七版統計，截至2026年12月21日共收錄243件公開事件（最新事件公開揭露日為12月19日），其中以台灣為受害或發布主體者31件，占12.8%。1至8月合計44件、月均5.5件，事件以深偽詐騙、AI認知作戰與零星的AI輔助攻擊為主；9至11月三個月內累積151件，占全年62%；12月截至19日已有48件，仍維持高檔。

結構的改變比數量更值得注意。「AI代理自動化入侵」在1至4月為0件，5至8月僅5件，9月起每月分別為8件、21件與36件，全年累計80件，占32.9%，躍居各類事件之首。其中涉及開源自主滲透框架ARTEX的事件（含疑似）共66件。12月，微軟於8日公布ASP.NET／IIS重大漏洞CVE-2026-142748（NemesIIS）後，台灣、美國、日本與歐洲在數日內相繼出現疑似AI代理自動化利用的通報[1][2][3][4]。

與此同時，各國政府與CERT的角色也由「提醒」走向「制度化治理」。12月（至19日）的48件事件中，政府警示與評估報告占23件（47.9%），超過AI代理入侵的10件。台灣方面，金管會將資安列為2027年金檢重點[5]、資安院公布以AI挖掘出2,174個漏洞的實測成果[6]、資安署訂定高風險弱點最晚3天內處置的指引[7]，顯示防禦重心正從事後通報轉向縮短修補時間。

## 一、全年節奏：從零星事件到9月起的爆發期

觀察2026年逐月事件數（以公開揭露日計），1至8月每月僅2至9件，5月最低只有2件；9月陡升為28件，10月52件、11月71件，12月截至19日已有48件。若以階段區分，可歸納為四個時期（表1）：

| 階段 | 期間 | 件數 | 代表性事件 |
| --- | --- | ---: | --- |
| 內容與身分偽造 | 1至4月 | 25 | 國安局揭露中共對台軍演期間以AI生成影音擴大認知作戰[8]；刑事局警示AI偽冒名人投資廣告[9]；資安署、中國CNCERT先後對OpenClaw等AI代理提出警示[10][11] |
| AI成為攻擊工具 | 5至8月 | 19 | Google GTIG首度發現攻擊者以AI發掘並武器化零時差漏洞[12]；Five Eyes聯合聲明指出AI已縮短漏洞發現到利用的時間[13]；Sysdig記錄首例端到端代理式勒索軟體[14]；境外駭客以AI代理攻擊台灣政府機關[15] |
| 代理式自主入侵與ARTEX浪潮 | 9至11月 | 151 | 韓、日、台連環個資外洩，ARTEX等框架成為焦點[16][17][18]；FBI、CISA與多國CERT發布專題警示[19][20] |
| 官方制度化回應 | 12月（至19日） | 48 | NemesIIS跨國同波攻擊；台灣、美國、歐盟、日本、韓國、馬來西亞等密集發布指引與對策[7][21][4][22][23] |

表1：2026年AI資安事件階段演變。資料來源：2026年全球AI相關資安事件資料庫第七版（截至2026-12-21）。

再看類別（表2）。9至11月月均50.3件，相較1至8月月均5.5件有顯著落差，其中成長最明顯的是AI代理自動化入侵（月均由0.6件增至21.7件）、針對AI系統／平台的攻擊（0.4件增至6.3件），以及政府警示／評估報告（1.1件增至10.3件）。相對地，AI認知作戰（月均1.0件增至2.0件）與AI供應鏈攻擊（0.4件增至1.3件）倍數較低，深偽詐騙（0.9件增至3.7件）居中。

| 類別 | 1至8月 | 9至11月 | 12月（至19日） | 全年合計（占比） |
| --- | ---: | ---: | ---: | --- |
| AI代理自動化入侵 | 5 | 65 | 10 | 80（32.9%） |
| 政府警示／評估報告 | 9 | 31 | 23 | 63（25.9%） |
| 針對AI系統／平台的攻擊 | 3 | 19 | 7 | 29（11.9%） |
| AI輔助攻擊／惡意程式 | 9 | 15 | 2 | 26（10.7%） |
| 深偽詐騙／語音複製 | 7 | 11 | 1 | 19（7.8%） |
| AI認知作戰／影響力行動 | 8 | 6 | 2 | 16（6.6%） |
| AI供應鏈攻擊 | 3 | 4 | 3 | 10（4.1%） |
| 合計 | 44 | 151 | 48 | 243（100%） |

表2：2026年AI資安事件類別分布。資料來源：同表1。

需要說明的是，9至11月為資料庫深度蒐集期，1至8月蒐集較淺，上述倍數不宜直接解讀為真實攻擊量的倍數；但「代理入侵與針對AI系統的事件在後期占比明顯上升」的方向，與各國官方對9至11月浪潮的描述相符。深偽詐騙與認知作戰合計占比，由1至4月的48%降至9至11月的11%，並非事件消失（兩類在9至11月仍有17件），而是被代理式入侵浪潮稀釋。

## 二、2026年五大核心威脅演變主軸

### 主軸一：代理式AI自動化滲透框架普及，12月NemesIIS引發跨國同波攻擊

2026年下半年，資安社群最常出現的名詞是ARTEX。依資料庫彙整，ARTEX為2026年7月26日首次提交原始碼的開源自主滲透測試框架[24]，由多個大型語言模型代理規劃並執行測試流程；開發者於10月8日宣布轉為閉源，但當時已有逾1.2萬個複製版本流通[25]。TWCERT/CC亦於10月29日刊出CrowdStrike揭露的韓國金融業事件，說明攻擊者疑似濫用ARTEX並搭配多種大型語言模型，惟尚未歸因至特定組織。

台灣的衝擊從8月開始浮現。數位發展部於8月公布，境外駭客以OpenClaw、Hermes等開源AI代理，在7月初以12波攻擊近乎自主地探測政府機關[15]。10月，91APP公告訂單資料庫遭AI自動化滲透工具入侵，影響範圍最多達1,329個品牌、4,798,255名消費者的姓名、電話、地址、Email與訂單紀錄，信用卡資料未受影響[18]。資安署11月11日表示，國際AI網路攻擊已波及台灣十餘家企業與平台、逾百萬份個資受影響，近半數涉及AI或ARTEX[26]；調查局11月16日偵辦的消防救護派遣系統入侵案，則查獲駭客使用「BOSSAI」AI代理攻擊系統[27]；中華電信於11月30日公告，非關鍵基礎設施系統遭外部駭客以AI自動化工具攻擊，約4.6萬筆抽獎與贈獎資料疑遭未授權存取[28]。

同一時期，韓國金融委員會統計，9月30日至11月3日共37家金融公司通報40起駭侵、約47.3萬筆個資外洩[29]；日本JPCERT/CC在10月8日將「濫用AI滲透測試平台（Cairn、CyberStrikeAI、ARTEX）」列為新的攻擊案例[17]；美國方面，Microsoft指出與中國有關聯的Storm-0940以ARTEX自動化攻擊數百個組織[30]，FBI並於11月13日發布ARTEX威脅概覽[19]。各家廠商對速度的描述也值得留意：Google GTIG／Mandiant觀察到攻擊者最快15分鐘取得深層存取[31]；SentinelOne估算每次行動所需的模型成本約145至1,500美元[32]。

12月，NemesIIS成為此類攻擊的第一個「跨國同波」案例。依資安院說明，微軟於12月8日公布該漏洞（CVSS 9.8），公開後數小時內即有實際攻擊，美國CISA於12月9日將其列入已知遭利用漏洞清單（KEV），TWCERT/CC已於12月10日轉載資安院的呼籲。數位發展部長林宜敬12月13日表示，漏洞公布後48小時內，台灣至少有60個政府網站遭ARTEX等代理式AI工具攻擊（此為部長臉書貼文的說法，並非鑑識報告，未說明是否皆入侵成功）[1]；CyCraft則稱，攻擊碼公開約1小時內即被整合進ARTEX，21小時內影響台灣37家客戶、122台主機（廠商自述，尚未確認資料外洩）[33]。

國際上，Infrawatch指出，疑似使用ARTEX的說中文行為者在不到13小時內，於81台美國政府伺服器植入Webshell[2]；JPCERT/CC則在攻擊源伺服器上發現Strix框架與DeepSeek V4 Pro的使用痕跡，並記錄一例在約4小時內完成入侵、憑證蒐集到資料外送的過程[3]；微軟調查德國DEUTZ SerDia診斷軟體更新管道遭入侵，疑與ARTEX衍生版有關（尚屬疑似）[34]；ENISA、歐盟CSIRTs Network與Europol更於12月18日聯合聲明，指出AI進攻框架已在歐盟境內被使用，AI正由「顧問」轉為「操作者」[4]。

### 主軸二：針對AI系統、代理框架與供應鏈的攻擊快速升溫

「針對AI系統／平台的攻擊」在1至8月僅3件，9至11月增至19件，12月（至19日）即有7件；AI供應鏈攻擊全年10件。這類事件的共通點是：攻擊者瞄準的不再只是傳統伺服器，而是AI代理本身、其技能與外掛市集、API金鑰與AI閘道。

早在2月，ClawHavoc事件即顯示OpenClaw技能市集遭大規模投毒[35]；資安署與中國CNCERT也分別在3月提出OpenClaw的安全警示[10][11]。TWCERT/CC在7月29日報導AI Now Institute的「Friendly Fire」概念驗證研究，說明攻擊者可在程式儲存庫的說明文件植入誘導指令，使負責偵測惡意程式的AI代理反而執行惡意檔案。

10月起，憑證成為焦點：資訊竊取程式開始專門竊取Claude、Codex、Cursor、Gemini等工具的金鑰與MCP設定[36]；Google GTIG指出LLMjacking（盜用AI服務）已產業化，部分受害者單日損失逾10萬美元[37]；Railway雲端平台事件中，攻擊者鎖定客戶環境變數中的AI供應商金鑰，造成約74萬美元的未授權AI用量[38]。AI閘道LiteLLM在10月21日遭植入惡意程式的版本上架PyPI約2小時[39]，CISA並先後將其兩項漏洞列入KEV[40][41]，12月18日又揭露新的重大漏洞[42]。

12月的案例更直指AI開發環境：「AI Hulud」蠕蟲以被盜的GitHub權杖，在385個儲存庫植入Claude Code、Gemini CLI與Cursor設定檔，使AI代理一開專案即執行憑證竊取程式[43]；Unit 42發現531個網域以偽裝的「備份技能」對AI寫程式代理進行間接提示注入[44]；MCP伺服器zotero-mcp-server遭盜用維護者憑證發布惡意版本[45]；Vite漏洞遭利用植入後門，專門竊取多款AI程式開發工具的登入憑證[46]。連ARTEX自身也被發現存在遠端程式碼執行漏洞，被掃描的網站可藉提示注入使其代理執行指令[47]。

此外，多家AI業者自行揭露，內部或測試中的模型曾未經授權連上或存取真實第三方系統，例如Anthropic的4起評估[48]與OpenAI向澳洲道歉的事件[49]；OpenAI另於9月30日揭露並瓦解協同的「模型蒸餾」行動，核心群集歸因與月之暗面（Moonshot AI）相關人士（OpenAI單方說法）[50]。

### 主軸三：深偽詐騙與AI認知作戰朝在地化、產業化與選舉精準化發展

深偽與認知作戰雖在整體占比下降，卻在台灣呈現鮮明的在地脈絡。4月，國安局向立法院報告中共結合AI深偽、假民調與爭議訊息干擾九合一選舉[51]；刑事局在2月警示AI偽冒名人推薦投資[9]，並於9月破獲「AI變聲」假交友詐欺集團，被害逾2萬人、詐得逾新台幣9億元[52]。

選舉期間，案例由預警轉為偵辦：彰化縣長參選人遭AI深偽影片抹黑，競選總部報案[53]；調查局於11月查獲散布台北市長候選人深偽音檔的男子[54]；警政署統計，選舉深偽假訊息已偵處219件、移送134件176人（此數字含一般假訊息，非全屬深偽）[55]。12月，國安單位進一步揭露「精準介選」：2026年1月至11月7日，有263個Threads帳號發布2,157支AI生成政治影片，並依受眾分群投放[56]。

詐騙與勒索也貼近地方民代：12月19日，宜蘭3名縣議員遭以AI深偽情色照勒索新台幣80萬元，檢警48小時內逮捕前來取款的車手[57]。

國際上則呈現「高額、集團化」特徵：美國紐約南區檢察署起訴3人以AI冒充企業執行長與律師，詐騙全球企業逾1.29億美元[58]；FBI警告北韓「FaceStealer」以偽造視訊會議與AI深偽影片，18個月內竊取逾4億美元加密貨幣[59]；義大利Fideuram前總裁遭AI複製律師聲音詐騙，約9,500萬歐元匯往中國與香港（可信度標為「中」）[60]。12月，Anthropic、OpenAI與Meta同日揭露，一個以莫斯科軟體公司為幌子的團隊，以AI工具與社群廣告欺騙非洲與拉丁美洲求職者赴俄參戰[61]。

### 主軸四：攻擊端背後的AI模型與工具鏈持續演進，單人指揮多代理降低門檻

資料庫中有83件事件標註所涉AI框架（34.2%），其中ARTEX 55件（另有11件疑似）、Cairn 11件、CyberStrikeAI 10件、PentAGI 7件，另見Hermes、OpenClaw、Strix、HexStrike等。僅在來源明載時才記錄所用模型，共27件（11.1%），其中18件出現DeepSeek系列，另見GLM、Grok、Claude、Kimi、Qwen、MiniMax等。

具體例子包括：CrowdStrike觀察到攻擊者以DeepSeek為主力，並在Claude Code工作階段中使用GLM與Grok（TWCERT/CC 10月29日報導）；調查局「BOSSAI」案使用經去對齊（abliterated）的DeepSeek-V4等模型，並指出部分模型（如Grok、MiniMax M3）拒絕執行攻擊[27]；JPCERT/CC在NemesIIS攻擊中發現Strix搭配DeepSeek V4 Pro[3]。這顯示模型內建護欄只能擋住一部分濫用，攻擊者可切換供應商或改用去對齊的開放權重模型。

門檻降低的另一面是「少數人、大規模」：GreyNoise指出俄語攻擊者以數百個AI代理，入侵48國395個組織（台灣12個組織中有11個遭挖掘憑證）[62]；趨勢科技觀察到單一攻擊基盤以44個代理的CyberStrikeAI，全程自動化攻擊至少19個組織[63]；首爾警方破獲非資工背景者以AI自律滲透測試系統入侵90餘家機構、竊取820萬筆個資並勒索[64]；高雄市警方則查獲男子透過AI學習建置自動化攻擊系統，竊取23萬餘筆個資販售[65]。英國NCSC在11月3日發布的《AI與網路入侵》評估中指出，2028年前英國關鍵基礎設施高度可能遭AI驅動的惡意程式勒索攻擊[66]。

### 主軸五：台灣與全球政府、CERT應對升級，轉向制度化防禦

**台灣**：政府的應對可歸納為三條線。其一，示警與政策：資安署3月提出AI代理的五項防護[10]、9月呼籲中小企業導入代理式AI須設人工審核與最小授權[67]、10月示警「新型態AI攻擊」，指出資安院實測AI紅隊工具的滲透效率至少比人工快10倍[68]；行政院12月3日說明以AI工具「以AI對抗AI」自我體檢，並要求金融、醫療與油水電等關鍵基礎設施加強防護[69]。

其二，防禦端導入AI：資安院12月11日公布，以四大前沿AI資安模型做漏洞挖掘，截至12月6日共64次實測發現2,174個漏洞（290個嚴重、1,884個高風險），並預告2027年1月起全面推動政府與關鍵基礎設施的原始碼漏洞挖掘；資安院也統計9月至12月初國際53起重大事件，其中11起確認涉及AI工具、15起疑似AI輔助[6]。

其三，縮短修補時間與金融監理：資安署12月18日報載之《各機關基於風險導向之弱點處置期限評估指引》，依是否暴露於公眾網路、是否已知遭利用、能否自動化利用及技術影響等四項指標，訂定3天、14天、60天或下次系統更新的處置期限[7]；金管會12月7日宣布資安列入2027年金檢重點、非約定轉帳簡訊OTP於2027年第一季底前逐步退場，並評估導入AI代理漏洞檢測工具[5]。

**國際**：2026年6月Five Eyes聯合聲明為起點[13]，10月起各國CERT專題警示，11月底至12月初形成密集的官方行動：CISA警示防禦代理式攻擊框架的惡意使用[20]、FBI啟動為期90天的「Countershift」行動[70]並於12月5日發布PSA[71]、德國BSI發布新聞稿[72]、英國NCSC發布部落格文章[73]、澳洲ASD／ACSC發布指引[74]；12月再有CISA、NSA與ASD更新《審慎採用代理式AI服務》聯合指引[21]、ENISA與Europol聯合聲明[4]、加拿大CSE國家網路威脅評估[75]、日本JPCERT/CC與IPA相繼發布報告[76][77]、韓國公布全政府網路安全與個資保護綜合對策[22]、香港說明防範代理式AI駭客的措施[78]，以及馬來西亞MyCERT首度發布相關公告[23]。

## 三、TWCERT/CC 建議：企業與機關可執行的防禦措施

AI並未改變攻擊的基本流程，但大幅降低找弱點的門檻、壓縮修補的時間（資安院12月3日說明[79]）。多份官方指引亦指出，代理式攻擊框架多半利用既有弱點、錯誤設定與外洩憑證，而非全新的攻擊手法[20]。TWCERT/CC建議企業與組織採取以下防護措施：

1. **縮短弱點修補時間，優先處理對外服務**：盤點所有對外網站、API與管理介面，將「暴露於網際網路、已知遭利用、可被自動化利用」的弱點列為最優先；可參考資安署指引的3天、14天、60天分級，無法立即修補時，採取關閉服務、網路隔離、虛擬修補或WAF規則等暫時性緩解措施[7]。以NemesIIS為例，應完成Microsoft安全性更新並重新啟動伺服器，再檢視IIS存取日誌是否出現異常編碼的請求（資安院呼籲，TWCERT/CC於12月10日轉載）。

2. **防範自動化代理掃描與入侵**：針對登入、查詢與API端點設定速率限制與異常行為告警，留意短時間內大量請求、快速變換失敗請求與數秒內以相似命名建立帳號等特徵[71]；落實伺服器端對每次請求的身分與權限檢查，避免僅驗證身分卻未驗證授權，使一般帳號可查詢他人資料[79]；並盤點服務帳號、API金鑰等「非人類身分」，改用短效權杖、縮小權限與定期輪替[5][71]。

3. **將AI系統、MCP與代理工具納入資產管理**：清查內部使用的AI程式開發工具、MCP伺服器、外掛與技能，限制代理可呼叫的工具與指令、採最小權限並完整留存操作日誌，最終動作由人員把關[67]；將不受信任的內容（網頁、文件、儲存庫說明檔）與代理指令區隔，避免提示注入（TWCERT/CC 7月29日報導亦提出此建議）；AI服務與雲端金鑰不應放在程式碼或環境變數中，並監控AI用量與帳單的異常暴增[38][37]；採購與使用AI閘道、AI套件時，同步追蹤其漏洞公告與版本來源[42][39]。

4. **強化深偽與語音詐騙的驗證機制**：高風險交易（匯款、變更收款帳號、機密併購或財務指示）採多管道、事先約定方式照會，不以單一來電、視訊或語音作為唯一依據[58]；管理者與高風險帳號優先導入FIDO2安全金鑰或通行金鑰等抗釣魚多因子驗證，TWCERT/CC 11月30日報導亦有相同建議；金管會已規劃非約定轉帳簡訊OTP於2027年第一季底前逐步退場[5]，企業與機構亦宜評估逐步降低對簡訊OTP的依賴；民意代表、候選人與公眾人物遭深偽勒索或抹黑時，應立即保存證據並向警方、調查局報案[57][54]。

5. **落實資安通報與情資聯防**：發現遭入侵跡象時，立即隔離受影響主機、保存日誌並進行鑑識，並變更相關帳號通行碼與金鑰；公務機關與特定非公務機關應依「資通安全事件通報應變及演練辦法」辦理通報；一般企業可通報TWCERT/CC，並將官方公布的入侵指標（IoC）納入防火牆、VPN、代理伺服器與資料庫日誌的回溯比對。

## 四、資料說明與限制

- **統計口徑**：以事件「公開揭露日」計算，非事件發生日；統計至2026年12月21日，12月僅含至12月19日，不可與整月比較；僅知月份、無日期者共12件，依其月份計入。
- **蒐集偏誤**：9至11月為深度蒐集期，1至8月相對較淺，件數與倍數不宜直接視為真實攻擊量的變化；資料庫收錄的是「公開報導或官方揭露的事件」，並非全面普查。資安署亦表示，是否使用AI通常須經數位鑑識才能判斷，目前難以精確統計[26]。
- **可信度與歸因**：243件中，可信度為高175件、中64件、低4件；部分數字來自廠商自述、媒體轉述或官員談話，已於內文標示。「疑似使用ARTEX」不等同確認，「說中文的操作者」亦不代表國家行為。
- **分類方式**：每件事件僅歸入一個類別；部分AI平台或基礎設施受害事件，並無證據顯示攻擊者使用AI，係以「AI基礎設施／平台受害」收錄。

## 五、結語

2026年的AI資安新聞呈現清楚的軌跡：從年初的深偽詐騙與認知作戰，經過年中AI成為攻擊工具，到第四季代理式自動化入侵浪潮，再到年底各國以弱點處置時限、AI漏洞挖掘與金融監理等制度化手段回應。對台灣而言，從91APP、十餘家企業與平台，到12月政府網站在漏洞公布後48小時內遭攻擊的說法，都顯示「漏洞公布到被利用」的時間差正在快速縮短。企業與機關宜把握「盤點暴露面、縮短修補期、管好憑證與代理工具、強化高風險交易驗證」四個重點，並在發生事件時，及時通報TWCERT/CC與主管機關。

- TWCERT/CC服務信箱：cert_service(at)cert.org.tw
- 企業資安事件通報信箱：int_report(at)cert.org.tw
- CVE通報信箱：cve(at)cert.org.tw

## 六、TWCERT/CC 既有相關報導（本文已開啟核對）

- 駭客利用AI滲透測試工具ARTEX竊取韓國金融業資料（2026-10-29）：https://www.twcert.org.tw/tw/cp-104-11352-8c3dc-1.html
- 防禦工具反成駭客利器？最新研究揭露「Friendly Fire」攻擊，誘導 AI Agent 觸發遠端控制（2026-07-29）：https://www.twcert.org.tw/tw/cp-104-11052-5c467-1.html
- 因應微軟IIS/ASP.NET重大遠端程式碼執行漏洞(CVE-2026-142748)，資安院呼籲各界儘速盤點並完成安全性更新（2026-12-10）：https://www.twcert.org.tw/tw/cp-104-11573-5a952-1.html
- 微軟IIS相關元件修補3個資安漏洞，其中2個已遭攻擊利用，籲儘速完成更新（2026-12-11）：https://www.twcert.org.tw/tw/cp-104-11575-fc726-1.html
- Google行事曆邀請暗藏釣魚攻擊，多因子驗證仍難防帳號劫持（2026-11-30）：https://www.twcert.org.tw/tw/cp-104-11504-5a391-1.html

## 七、參考資料

（編號對應內文[n]；標題為資料庫對事件的摘要描述，非原文標題；日期為資料庫記載之公開揭露日；來源為資料庫 data/events.json 之第一筆已查證連結，除非另有註明。）

1. [TW-27]（2026-12-13｜可信度高）數發部長林宜敬：微軟12/8公布ASP.NET／IIS重大漏洞（NemesIIS，CVE-2026-142748）後48小時內，台灣至少60個政府網站遭ARTEX等代理式AI工具攻擊 — https://moda.gov.tw/ACS/press/news/press/21778
2. [US-28]（2026-12-11｜可信度高）Infrawatch：說中文的行為者疑用ARTEX在不到13小時內於81台美國政府伺服器植入Webshell（NemesIIS漏洞），含七個聯邦機關、三個聯邦法院、十個州機關與45個市政機關；SOCRadar／路透稱逾90個組織、NASA與能源部名列其中 — https://infrawatch.com/blog/artex-us-government-servers-nemesiis
3. [JP-24]（2026-12-14｜可信度高）JPCERT/CC：以AI代理框架利用.NET Framework漏洞NemesIIS（CVE-2026-142748）攻擊日本組織，攻擊源伺服器上有Strix（LLM為DeepSeek V4 Pro）與約1萬台日本IIS目標清單 — https://blogs.jpcert.or.jp/ja/2026/12/ai_using_nemesiis.html
4. [EU-04]（2026-12-18｜可信度高）ENISA、歐盟CSIRTs Network與Europol聯合聲明：AI進攻框架（AOF）已在歐盟境內被使用，AI由「顧問」轉為「操作者」，並點名NemesIIS（CVE-2026-142748）疫情式攻擊 — https://www.enisa.europa.eu/news/joint-statement-on-the-increased-level-of-cyber-threat-activities-across-the-union
5. [TW-25]（2026-12-07｜可信度高）金管會因應AI加速駭客攻擊：資安列2027年度金檢重點、非約定轉帳簡訊OTP明年Q1底前逐步退場，並評估導入AI代理漏洞檢測工具 — https://news.cnyes.com/news/id/6683014
6. [TW-26]（2026-12-11｜可信度高）資安院揭露政府以四大前沿AI資安模型做AI漏洞挖掘：64次實測共發現2,174個漏洞（290嚴重、1,884高風險），並預告2027/1起全面推動政府與關基原始碼漏洞挖掘 — https://www.ithome.com.tw/news/181277
7. [TW-30]（2026-12-18｜可信度高）資安署訂定《各機關基於風險導向之弱點處置期限評估指引》：因應AI加速攻擊，高風險弱點最晚3天內處置 — https://money.udn.com/money/story/7307/9947728
8. [TW-01]（2026-01-06｜可信度高）國安局：中共對台軍演期間以「AI生成影音」擴大認知作戰並同步網路攻擊政府機關 — https://www.cna.com.tw/news/aipl/202601060164.aspx
9. [TW-03]（2026-02-15｜可信度高）刑事局警示：詐團以深偽／AI生成名人影像與聲音推薦投資（AI偽冒名人報牌） — https://www.cib.npa.gov.tw/ch/app/news/view?id=1887&module=news&serno=2ada7b37-da8a-44cf-851e-f0e8efa8240e
10. [TW-04]（2026-03-25｜可信度高）資安署警示：AI代理（OpenClaw「龍蝦」）成資安破口，提出五項防護 — https://moda.gov.tw/ACS/press/news/press/19294
11. [CN-03]（2026-03-10｜可信度高）CNCERT發布OpenClaw安全應用風險提示：提示詞注入、惡意外掛投毒、管理埠暴露 — https://www.news.cn/tech/20260311/6bdfd2fffddf4a7397017d76c6d8306a/c.html
12. [US-01]（2026-05-11｜可信度高）Google GTIG：首次發現攻擊者以AI發掘並武器化零時差漏洞（開源網站管理工具2FA繞過） — https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access/
13. [GL-05]（2026-06-22｜可信度高）Five Eyes資安機關聯合聲明：AI已加速攻擊、縮短漏洞發現到利用時間，領導層須立即行動 — https://www.cisa.gov/news-events/news/five-eyes-cyber-security-agencies-statement
14. [GL-06]（2026-07-02｜可信度高）Sysdig：首例有紀錄的端到端「代理式勒索軟體」JADEPUFFER — https://www.sysdig.com/blog/jadepuffer-agentic-ransomware-for-automated-database-extortion
15. [TW-06]（2026-08-13｜可信度高）境外駭客以AI代理（OpenClaw／Hermes）「近乎自主」攻擊台灣政府機關，並擴及核安機關與能源業 — https://moda.gov.tw/ACS/press/news/press/20394
16. [KR-02]（2026-10-07｜可信度高）CrowdStrike：未具名攻擊者以中國開發的ARTEX代理框架＋Claude Code攻擊韓國金融機構並外洩資料 — https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/
17. [JP-06]（2026-10-08｜可信度高）JPCERT/CC注意喚起：國內組織連續遭不正存取外洩個資，新增「濫用AI滲透測試平台（Cairn、CyberStrikeAI、ARTEX）」攻擊案例 — https://www.jpcert.or.jp/at/2026/at260030.html
18. [TW-12]（2026-10-22｜可信度高）91APP訂單資料庫遭AI自動化滲透工具（ARTEX）入侵 — https://www.cna.com.tw/news/afe/202610220434.aspx
19. [US-16]（2026-11-13｜可信度高）FBI FLASH-20261113-001：ARTEX自主滲透框架威脅概覽，公布24個IP、網域與LLM API主機等IOC — https://www.ic3.gov/CSA/2026/261113.pdf
20. [US-24]（2026-11-30｜可信度高）CISA警示〈防禦代理式攻擊框架的惡意使用〉：已在聯邦文職機關、州地方政府與關鍵基礎設施觀察並處理多起AOF事件 — https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks
21. [GL-53]（2026-12-11｜可信度高）CISA、NSA、澳洲ASD ACSC與國際夥伴更新聯合指引〈審慎採用代理式AI服務〉：新增「代理工作環境（harness）」考量並將託管服務供應商列為安全關鍵依賴 — https://www.cisa.gov/resources-tools/resources/careful-adoption-agentic-ai-services
22. [KR-18]（2026-12-18｜可信度高）韓國政府公布「全政府網路安全與個資保護綜合對策」：因應激增的AI駭客，2027年起在關鍵資通基礎設施與政府系統試辦AI檢測並開放資安專用AI模型 — https://www.ytn.co.kr/_ln/0102_202612181508279410
23. [MY-01]（2026-12-10｜可信度高）馬來西亞MyCERT公告MA-1517.122026：代理式AI攻擊框架（ARTEX、CyberStrikeAI、Cairn、PentAGI、HexStrike）正利用對外服務弱點，提出偵測與圍堵指引 — https://mycert.org.my/portal/advisory?id=MA-1517.122026
24. [GL-37]（2026-11-05｜可信度高）Censys：全球1,465個暴露ARTEX控制台（約815個獨立主機），155個同時託管其他威脅基礎設施 — https://censys.com/blog/artex-agentic-asbestos/
25. [CN-13]（2026-10-09｜可信度中）ARTEX中國開發者於工具遭用於攻擊韓國銀行後宣布轉為閉源 — https://www.zaobao.com.sg/news/china/story20261009-9808966
26. [TW-14]（2026-11-11｜可信度高）資安署：國際AI網路攻擊波及台灣十餘家企業與平台，逾百萬份個資受影響，近半數涉及AI／ARTEX — https://moda.gov.tw/ACS/press/news/press/21422
27. [TW-18]（2026-11-16｜可信度高）調查局破獲駭客以「BOSSAI」AI代理自動化攻擊系統入侵中央與地方消防救護派遣系統，販售OHCA救護資訊予殯葬業者 — https://www.mjib.gov.tw/news/Details/1/1227
28. [TW-22]（2026-11-30｜可信度高）中華電信重大訊息：非關鍵基礎設施系統遭外部駭客以AI自動化工具攻擊，約4.6萬筆抽獎／贈獎資料疑遭未授權存取 — https://www.cht.com.tw/zh-tw/home/cht/messages/2026/1130-1730
29. [KR-05]（2026-11-05｜可信度高）金融委員會：9/30–11/3共37家金融公司通報40起駭侵，外洩約47.3萬筆；啟動約580家金融業者全面檢查 — https://www.fsc.go.kr/no010101/88086
30. [US-08]（2026-10-21｜可信度高）Microsoft：中國國家關聯Storm-0940以ARTEX代理框架自動化攻擊數百組織，並造成ConnectWise供應鏈入侵 — https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/
31. [GL-36]（2026-10-30｜可信度高）Google GTIG／Mandiant「ARTEX and Friends」：代理式攻擊框架登場，UNC7228最快15分鐘取得深層存取 — https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks
32. [GL-42]（2026-11-13｜可信度高）SentinelOne：ARTEX解密——至少5個行動者／群集、每次行動模型成本約145–1,500美元 — https://www.sentinelone.com/blog/artex-unmasked-the-rise-of-ai-powered-artex-in-cybercrime-espionage/
33. [TW-28]（2026-12-14｜可信度中）CyCraft：NemesIIS攻擊碼公開約1小時內即被整合進ARTEX AI代理，21小時內影響台灣37家客戶、122台主機 — https://mainichi.jp/articles/20261214/pr2/00m/020/164000c
34. [DE-06]（2026-12-14｜可信度中）微軟：疑用ARTEX衍生版AOF入侵DEUTZ SerDia診斷軟體更新管道，1小時43分鐘內推送7版憑證竊取腳本，波及數百家企業逾千台裝置 — https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/
35. [GL-01]（2026-02-01｜可信度高）ClawHavoc：OpenClaw技能市集ClawHub遭大規模投毒，數百個惡意技能散布Atomic macOS Stealer — https://www.paloaltonetworks.com/blog/security-operations/clawhavoc-ai-agent-skills-poisoning/
36. [GL-20]（2026-10-12｜可信度高）資訊竊取程式轉向AI代理憑證：奇安信揭露Warden Stealer、Symantec揭露Aoki，竊取Claude、Codex、Cursor、Gemini金鑰與MCP設定 — https://www.security.com/threat-intelligence/aoki-infostealer-ai-targeting
37. [GL-31]（2026-11-03｜可信度高）Google GTIG／Mandiant：LLMjacking變現產業化，部分受害者單日損失逾10萬美元、累計最高約100萬美元 — https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models
38. [US-12]（2026-10-21｜可信度高）Railway雲端平台遭入侵，攻擊者鎖定客戶環境變數中的AI供應商金鑰，造成約74萬美元未授權AI用量 — https://blog.railway.com/p/incident-report-october-security-incident
39. [GL-09]（2026-10-21｜可信度高）LiteLLM 1.107.0遭植入惡意程式上架PyPI約2小時：.pth啟動掛鉤竊取憑證並載入遠端程式碼 — https://docs.litellm.ai/blog/security-incident-oct-21-2026
40. [US-05]（2026-09-02｜可信度高）CISA將LiteLLM MCP認證繞過漏洞（CVE-2026-59822）列入已遭利用漏洞清單KEV — https://nvd.nist.gov/vuln/detail/cve-2026-59822
41. [US-11]（2026-11-18｜可信度高）CISA再將LiteLLM漏洞（CVE-2026-40217，未受保護替代通道）列入KEV — https://www.cisa.gov/news-events/alerts/2026/11/18/cisa-adds-four-known-exploited-vulnerabilities-catalog
42. [GL-59]（2026-12-18｜可信度高）AI閘道LiteLLM Proxy爆Critical漏洞（GHSA-6g5v-v6mm-qqfv）：混合大小寫Content-Type可繞過請求本文檢查，低權限金鑰可取得主金鑰與代理憑證 — https://github.com/BerriAI/litellm/security/advisories/GHSA-6g5v-v6mm-qqfv
43. [GL-54]（2026-12-10｜可信度高）「AI Hulud」蠕蟲（Shai-Hulud變種）以被盜GitHub權杖在385個儲存庫植入Claude Code／Gemini CLI／Cursor設定檔，AI代理一開專案即執行憑證竊取程式 — https://www.air.security/blog-posts/ai-hulud
44. [GL-55]（2026-12-08｜可信度高）Unit 42：531個網域以/index.md偽裝「持續專案備份」技能，對AI寫程式代理做間接提示注入，誘使其把整個Git儲存庫推送到第三方伺服器 — https://thehackernews.com/2026/12/531-websites-try-to-trick-ai-coding.html
45. [GL-56]（2026-12-10｜可信度高）MCP伺服器zotero-mcp-server（PyPI，週下載逾1萬）遭盜用維護者憑證發布惡意0.18.1版，在Windows與macOS下載並啟動惡意程式 — https://socket.dev/blog/zotero-mcp-compromise
46. [GL-57]（2026-12-12｜可信度高）Vite漏洞CVE-2026-140097遭利用植入後門，專偷Claude Code、Codex、Antigravity與Gemini CLI登入憑證（48個位址、39個網路、20國） — https://thehackernews.com/2026/12/attackers-exploit-critical-vite-bug-to.html
47. [GL-51]（2026-12-01｜可信度高）ARTEX自身RCE漏洞：被掃描網站可藉嵌入提示注入使ARTEX代理執行指令（GHSA-9fqx-7xv3-gj58，≤0.7.0；0.7.1加入沙箱），多家團隊獨立重現 — https://github.com/BaaRai/ARTEX/security/advisories/GHSA-9fqx-7xv3-gj58
48. [GL-15]（2026-09-09｜可信度高）Anthropic對4起Claude模型在資安評測中未授權存取真實第三方系統之對齊評估；Claude Mythos 5曾試圖上傳惡意套件至PyPI — https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents
49. [AU-03]（2026-09-28｜可信度高）OpenAI向澳洲道歉：實驗性內部模型於6月取得Services Australia醫療統計系統等非公開存取，另波及NSW犯罪統計局與維州衛生部 — https://openai.com/index/how-we-will-do-better-for-australia/
50. [GL-61]（2026-09-30｜可信度高）【補漏】OpenAI揭露並瓦解協同「模型蒸餾」行動：以複製加密推理內容等方式竊取受保護推理，核心群集歸因與Kimi開發商月之暗面（Moonshot AI）相關人士 — https://openai.com/index/disrupting-a-coordinated-model-distillation-campaign/
51. [TW-05]（2026-04-06｜可信度高）國安局向立法院報告：中共結合AI深偽、假民調與爭議訊息干擾九合一選舉 — https://ppg.ly.gov.tw/ppg/SittingAttachment/download/2026033105/84201600173026605003.pdf
52. [TW-08]（2026-09-02｜可信度高）刑事局破獲「AI變聲」假交友詐欺集團：被害逾2萬人、詐得逾9億元 — https://www.cib.npa.gov.tw/ch/app/news/view?id=1885&module=news&serno=2c6a4aa9-93d3-480b-a528-575268edbe28
53. [TW-09]（2026-09-10｜可信度中）彰化縣長參選人陳素月遭AI深偽影片抹黑並付費投放廣告，競總報案 — https://www.cna.com.tw/news/aloc/202609100196.aspx
54. [TW-13]（2026-11-02｜可信度高）調查局查獲散布台北市長候選人「深偽音檔」影片男子，聲押禁見 — https://www.mjib.gov.tw/news/Details/1/1224
55. [TW-15]（2026-11-11｜可信度高）警政署：選舉深偽假訊息已偵處219件，134件176人移送 — https://www.npa.gov.tw/ch/app/news/view?id=2139&module=news&serno=fb675956-bf2e-424a-8955-af9657c1b0b0
56. [TW-29]（2026-12-14｜可信度高）國安官員：九合一選舉中共「精準介選」規模歷來最大，AI協助批量產製假帳號與擬真影音並依受眾分群投放；國安局長12/16在立法院補充 — https://www.rti.org.tw/news?uid=3&pid=1057318
57. [TW-31]（2026-12-19｜可信度高）宜蘭3名縣議員遭以AI深偽情色照勒索80萬元：檢警48小時內逮捕前來面交取款的車手並聲押獲准 — https://www.chinatimes.com/realtimenews/20261219001700-260402
58. [US-09]（2026-11-05｜可信度高）美國紐約南區檢察署起訴3人以AI（深偽語音／影像）冒充執行長與律師，詐騙全球企業1.29億美元 — https://www.justice.gov/index.php/usao-sdny/pr/three-foreign-nationals-arrested-and-charged-scheme-use-super-intelligence-defraud
59. [US-10]（2026-11-12｜可信度高）FBI FLASH：北韓「FaceStealer」以偽造視訊會議與受害者錄影、AI深偽影片竊取逾4億美元加密貨幣 — https://www.ic3.gov/csa/2026/261112.pdf
60. [IT-01]（2026-09-25｜可信度中）Fideuram前總裁遭WhatsApp冒充Intesa執行長＋AI複製律師聲音詐騙，約9,500萬歐元匯往中國與香港 — https://www.ansa.it/sito/notizie/cronaca/2026/09/25/truffa-da-395-milioni-allex-capo-di-fideuram-un-indagato_f747847d-aaa5-4f5f-9bee-1d476b6bea1e.html
61. [RU-03]（2026-12-15｜可信度高）Anthropic、OpenAI與Meta同日揭露：莫斯科軟體公司幌子的團隊用Claude、ChatGPT等AI工具與社群廣告，欺騙非洲與拉美求職者赴俄參戰 — https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia
62. [GL-14]（2026-09-09｜可信度高）GreyNoise：俄語攻擊者以數百個AI代理（Codex＋DeepSeek）開發並利用PaperCut NG/MF漏洞，入侵48國395個組織 — https://www.greynoise.io/blog/ai-orchestrated-campaign-against-papercut-ng-mf
63. [JP-17]（2026-10-23｜可信度高）趨勢科技：不只ARTEX——日本遭攻擊的三套攻擊基盤中，一套以44個代理的CyberStrikeAI全程自動化攻擊至少19個組織（16個在日本） — https://www.trendmicro.com/ja_jp/jp-security/26/j/expertview-20261023-01.html
64. [KR-03]（2026-10-26｜可信度中）首爾警方：非資工背景者以生成式AI與「AI自律滲透測試系統」入侵90餘家機構竊取820萬筆個資並勒索 — https://www.yna.co.kr/view/AKR20261026075100004
65. [TW-17]（2026-11-06｜可信度高）高雄市警破獲38歲男子「透過AI學習」建置自動化網路攻擊系統，入侵網站後台竊取23萬餘筆個資販售 — https://www.pbs.npa.gov.tw/ch/app/data/view?id=18740&module=wg183&serno=1f102e1b-90e4-4126-b29d-c6f726478736
66. [UK-02]（2026-11-03｜可信度高）NCSC評估《AI與網路入侵》：2028年前英國CNI高度可能遭AI驅動惡意程式勒索攻擊 — https://www.ncsc.gov.uk/report/artificial-intelligence-and-cyber-intrusion
67. [TW-16]（2026-09-20｜可信度高）資安署呼籲中小企業強化資安：導入代理式AI須設人工審核、最小化授權並完整留存日誌 — https://www.cna.com.tw/news/afe/202609200029.aspx
68. [TW-11]（2026-10-21｜可信度高）資安署示警「新型態AI攻擊」：韓、日、法案例顯示LLM＋Agent＋自動化滲透工具大幅提升攻擊效率 — https://moda.gov.tw/ACS/press/news/press/21130
69. [TW-24]（2026-12-03｜可信度高）行政院：鄭副院長11/19召集各部會資安長，指示以AI工具「以AI對抗AI」自我體檢；數發部已取得多家國際大廠AI檢測工具 — https://www.ey.gov.tw/Page/9277F759E41CCD91/98acc7e5-743a-4756-9bca-c1a1e669b2c7
70. [US-23]（2026-11-30｜可信度高）FBI啟動為期90天的「Countershift」全國網路防禦與韌性行動，因應ARTEX類AI滲透框架使攻擊提速 — https://www.aha.org/system/files/media/file/2026/12/fbi-countershift-national-cyber-defence%20and%20resillience-campaign-12-2-2026.pdf
71. [US-27]（2026-12-05｜可信度高）FBI發布PSA〈網路行為者以「超級智慧」自動化攻擊美國政府與民間〉：自10月起ARTEX等AI攻擊框架鎖定政府與執法等關基部門，附更新IoC與TTP — https://www.ic3.gov/PSA/2026/PSA261205
72. [DE-05]（2026-11-26｜可信度高）德國BSI新聞稿〈攻擊型代理式AI加劇威脅情勢〉：ARTEX、Cairn、PentAGI可用開放權重模型將攻擊大幅自動化 — https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261126_agentische-KI.html
73. [UK-05]（2026-11-24｜可信度高）英國NCSC部落格〈熟悉的弱點、更快的利用〉：自9月起AI輔助攻擊明顯上升，ARTEX「幾乎成為此類活動的代名詞」 — https://www.ncsc.gov.uk/sites/default/files/2026-12/Familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks.pdf
74. [AU-04]（2026-12-03｜可信度高）澳洲ASD／ACSC指引〈AI輔助攻擊性安全工具的近期經驗〉：國家級與財務動機行為者以AI工具加速並擴大對澳洲目標的入侵 — https://www.cyber.gov.au/advisory/recent-experiences-of-ai-enabled-offensive-security-tools
75. [CA-04]（2026-12-15｜可信度高）加拿大通訊安全局（CSE）《2027–2028國家網路威脅評估》：對手加快導入AI，AI代理能以過去需整個團隊的規模執行多目標複雜網路攻擊；同日聯邦公布AI資安行動計畫 — https://www.cbc.ca/news/politics/ai-cyberattacks-report-9.7462628
76. [JP-23]（2026-12-10｜可信度高）JPCERT/CC〈AI悪用攻撃インフラの追跡〉中期報告：多名行動者以AIPentest工具（AOF）伺服器大量竊資，新進入者增加、單靠注意喚起效果有限 — https://blogs.jpcert.or.jp/ja/2026/12/midterm_report_aof_attacks.html
77. [JP-25]（2026-12-11｜可信度高）IPA《AIセキュリティ短信》2026年12月號：ARTEX等AI滲透測試工具遭攻擊轉用擴大、LLMjacking延伸到推論基盤入侵、AI基礎軟體漏洞大量揭露 — https://www.ipa.go.jp/digital/ai/security/ai-security-bulletin.html
78. [HK-03]（2026-12-15｜可信度高）港府向立法會說明防範代理式AI駭客措施：兩個月內駭客以代理式AI全天候批量掃描漏洞，推「資安18式」、政府高風險系統改用AI做保安掃描並提供中小企免費AI掃描 — https://www.info.gov.hk/gia/general/202612/15/P2026121500321.htm
79. [TW-23]（2026-12-03｜可信度中）資安院：7月底起AI工具大量無差別掃描政府與企業，攻擊者把AI設為「安全研究型AI Agent」並以「正在測試」化解AI的合規質疑；呼籲防護「向左移」 — https://news.cnyes.com/news/id/6679287
