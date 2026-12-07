# Medlock Solicitors 曼城律師樓：網站重新設計概念

UX CIRCLES 為 [Medlock Solicitors](https://www.medlocklaw.co.uk/)（曼徹斯特及謝菲爾德）製作的**非官方**重新設計概念。每頁頂部都有概念標示，並設定 `noindex` 及 `robots.txt`，不會與官方網站競爭搜尋排名。

- 英文：`/`　繁體中文（香港用語）：`/zh/`　簡體中文：`/sc/`　烏爾都語（由右至左）：`/ur/`　旁遮普語（Gurmukhi 字母）：`/pa/`
- 五種語言跟官方網站一樣，但每種語言都有自己的網址和 `hreflang`，搜尋引擎可以收錄。官方網站是用表單和 cookie 切換語言，同一個網址只會被收錄成英文版。
- 頁面：首頁（收費計算機、服務範疇、團隊、Google 評價、兩間辦公室地圖、查詢表格）、`fees.html` 收費表、`privacy.html` 私隱聲明草稿、`404.html`

## 如何修改

1. 文字、收費、團隊資料都在 `_build/pages.py`，以 `L(英文, 繁體, 簡體)` 並列；簡體未填時由繁體自動轉換（需要 `pip install opencc-python-reimplemented`）。
   烏爾都語和旁遮普語的譯文放在 `_build/i18n/source.py`，以英文原文作為鍵值；改完先執行 `python3 _build/i18n/source.py`。重建時如果有未翻譯的字串，會列在 `_build/i18n/missing-<lang>.txt`。
2. 重建：`python3 _build/pages.py`
3. 改動中文、烏爾都語或旁遮普語文字後，重新子集化字型：`python3 _build/fonts.py`
4. 修改 CSS／JS 後，把 `pages.py` 頂部的 `V` 加一，避免手機讀取舊檔。

計算邏輯在 `assets/app.js`（律師費分級、印花稅），地圖在 `assets/map.js`（顏色在頂部的 `C` 物件），步行路線在 `_build/routes.json`（OpenStreetMap routed-foot）。

## 設計概念

- **招牌元素**：標誌裏那條 45 度彎曲的青藍色絲帶。它變成首頁右上角的大型彎線、各段之間的分隔線、連接曼徹斯特與謝菲爾德兩張辦公室卡片的線、地圖圖釘及網站圖示，404 頁的絲帶也在那裏「迷路」。
- **首屏類型**：`tool-first`。Medlock 會公開收費，所以首屏直接做成收費計算機：物業買賣（住宅／商業、租賃業權、一手樓、首置／額外物業、非居民，連印花稅估算）和移民申請兩個分頁。律師行網站中首次使用這種首屏。
- **字型**：Red Hat Display／Red Hat Text，接近標誌的幾何小楷字母；數字用 DM Mono，像收費表。中文用 Noto Sans TC／SC 子集。
- **顏色**：全部取自標誌：青藍 `#09B1E0`（文字用加深的 `#006E8F` 以符合 AA 對比）、炭灰 `#2F3033`、灰 `#8A898E`，配白底。
- **標題**：See what we charge before you call／未打電話，先睇收費／先看收费，再打电话
- **與之前的律師行概念不同之處**：Lu Oliphant、Chu & Company 用的是左文右卡／拱形相片、襯線斜體強調、海軍藍＋米色；這裏沒有相片首屏、沒有斜體、沒有拱形，配色是冷色的白＋青藍。
- 相似度檢查只標出「浮動卡片」一項：那是計算機外框的偏移陰影，並非疊在相片上的浮動標籤，所以保留。

## 資料來源及需要律師行確認的地方

全部內容來自 medlocklaw.co.uk（2026-12-07 讀取）：首頁、about、practice-area 六頁、team、fees、contact、complaints-procedure、privacy。

- **物業轉讓收費**：來自 fees 頁，律師行標明「Last revised 08 October 2026」。
- **移民收費**：fees 頁標明「Last Revised 14/09/2020」。已移除內政部已關閉的類別：Tier 1 (Entrepreneur & General)、Tier 2、Tier 4、EEA registration certificate (QP/FM/OFM)、Surinder Singh、EEA family permits，以及 Biometric Card Replacement（BRP 已改為 eVisa）。取代它們的類別（如 Skilled Worker、Student）收費需要律師行提供。
- **印花稅**：英格蘭 2025 年 4 月 1 日起稅率（首置買家 30 萬以下免稅、額外物業附加 5%、非居民附加 2%），標明只屬估算、並非法律意見。
- **團隊**：姓名、職位、範疇來自 team 頁；張律師（Stephen Chung）的資歷和語言、李雪蓮（Xuelian Li）的資歷來自個人頁。其他人的語言沒有資料，所以沒有寫。
- **評價**：從官方網站首頁轉載的 Google 評價，保留原文；沒有選用提及已不在團隊名單上的同事（如 Kevin Liu）的評價。
- **相片**：四位合夥人／顧問的相片來自官方網站，沒有使用圖庫相片。
- **地圖**：曼徹斯特辦公室用 Google 地圖連結上的座標；謝菲爾德辦公室用 S2 4QH 郵編中心點，需要確認準確位置。步行時間：Shudehill 9 分鐘、Victoria 14 分鐘、Piccadilly 15 分鐘、Sheffield station 20 分鐘（OSRM routed-foot）。
- **私隱聲明**：現有網站上的是產生器範本（提到廣告夥伴、美國 CCPA，網域寫成 medlocksolicitors.co.uk），這裏寫了一份草稿，需要律師行審閱。
- **SRA 號碼**：官方網站只嵌入 SRA 數碼徽章，沒有寫出號碼，所以頁尾只連到 SRA 名冊。
- **烏爾都語及旁遮普語**：譯文是 UX CIRCLES 草擬的初稿，**必須由律師行的母語同事校對**後才能使用。烏爾都語標題用 Noto Nastaliq Urdu，內文用 Noto Naskh Arabic；旁遮普語用 Noto Sans Gurmukhi（與官方網站一樣用 Gurmukhi 字母，不是 Shahmukhi）。Google 評價、地址、人名保持英文原文。
- **官方網站語言版本的問題**（2026-12-07 檢查）：沒有 `hreflang`、沒有分語言的網址（`/zh-hant/` 回傳 404）；收費頁在所有語言下都是英文；烏爾都語版把選單的「Home」譯成 گھر（房子）；旁遮普語版把口號的「Shelter」音譯成 ਸ਼ੈਲਟਰ；簡體版的麵包屑導覽出現繁體「首頁」。

表格不會儲存任何資料，只會開啟一封寄往 info@medlocklaw.co.uk 的電郵。
