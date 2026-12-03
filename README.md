# MS83｜Underworlds Database

[公開網站](https://johnnymilk.github.io/warhammer-underworlds-db/)

非官方繁體中文 Warhammer Underworlds 第二版靜態資料庫。

**目前版本 V0.9.2 公開查核版，尚未達成完整資料 V1.0 驗收。** 收錄69個戰幫名稱（秩序25、混沌19、死亡13、毀滅12）。名單核對與各詳細欄位的驗證程度不同，不能以收錄數量宣稱全部內容完整。

## 已完成

- 中英文名稱／勢力／成員搜尋、四大聯盟篩選、戰術與資格篩選、排序。
- 詳情對話框與獨立 hash 分享網址；可比較2–3支戰幫。
- 官方模型縮圖、來源連結、手機／平板／桌面響應式版面。
- 官方事實摘要與 AI 戰術分析分開；來源、版本、待查清單逐筆保存。
- GitHub Pages 使用 main 根目錄，不需要建置工具或後端。

## 資料範圍與限制

查證日期2026-12-02。已核對官方現行14項英文下載清單、Autumn 2026 Rules Updates、競賽格式與禁限表（皆2026-11-20更新）。51支戰幫在現行輪替範圍內，18支共用大聯盟規則不在輪替；須使用有效現行卡片。Nemesis禁用4張卡、限制12張卡；限制卡在任務及力量牌組合計最多1張。完整來源見data/downloads-audit.json。

本次逐一核對8支數位戰幫PDF第1頁，補正成員、戰士人數與背景；不代表各戰幫完整卷軸已全部核驗。

部分紙本戰幫完整卷軸、背景、成員及分析仍缺。詳見 [查核報告](AUDIT.md) 與每筆 pending。部分人數採 UnderworldsDB 次級來源，官卡數待查。Eyes of the Nine 涉及恐魔替換，未直接把六張卡當六名起始戰士。Thyrielle的Tzul不是額外戰士；Borgit的Rigg and Shamm共用戰士卡。

圖片查證日期2026-12-03；規則查證日期仍為2026-12-02。57支戰幫已加入官方模型縮圖，12支照片待補，見data/images-audit.json。照片直接由Warhammer Community載入640px版本，未將官方圖片檔案提交GitHub。保留完整構圖與來源；代表模型／戰場實景分別標示，點圖開啟官方頁面。外部圖片失效時顯示明確提示及來源入口。圖片與名稱著作權屬原權利人；未聲稱取得再授權或官方背書。

## 維護

- `data/warbands.json`：前端資料，每筆有穩定 `id`。請勿更動已分享的ID。
- `data/sources.json`：網站版本、查證日期、來源與整體限制。
- `data/roster-audit.json`：名單與官方分組證據，非全部卷軸驗證完成的證明。
- `js/app.js` / `css/style.css`：互動與樣式。
- `tests/validate.py`：結構、去重、名單一致性檢查。

更新時讀最新官方下載／FAQ／格式及卡片；逐欄記來源。僅有勘誤片段時不可宣稱完整卷軸。每次替換版本應保留日期與舊版本差異。未知內容留 `null` 並在 `pending` 說明，不以推測填滿。

本機：`python3 -m http.server 8133`。檢查：`python3 tests/validate.py`、`node --check js/app.js`。提交main後由GitHub Pages發布，務必檢查實際公開網址及資料JSON。

Google Fonts為可選外部字型；連線失敗時使用系統字型，主要功能不依賴外部服務。網站為靜態hash路由，搜尋引擎與社群預覽不會為每個戰幫產生獨立標題卡。
