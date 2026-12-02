# MS83｜Underworlds Database

[公開網站](https://johnnymilk.github.io/warhammer-underworlds-db/)

非官方繁體中文 Warhammer Underworlds 第二版靜態資料庫。

**目前版本 V0.9 公開查核版，尚未達成完整資料 V1.0 驗收。** 收錄69個戰幫名稱（秩序25、混沌19、死亡13、毀滅12）。名單核對與各詳細欄位的驗證程度不同，不能以收錄數量宣稱全部內容完整。

## 已完成

- 中英文名稱／勢力／成員搜尋、四大聯盟篩選、戰術與資格篩選、排序。
- 詳情對話框與獨立 hash 分享網址；可比較2–3支戰幫。
- 原創抽象替代圖、手機／平板／桌面響應式版面。
- 官方事實摘要與 AI 戰術分析分開；來源、版本、待查清單逐筆保存。
- GitHub Pages 使用 main 根目錄，不需要建置工具或後端。

## 資料範圍與限制

查證日期2026-12-02。已取得官方 Autumn 2026 Rules Updates（2026-11-20公告，Core Rules v1.4）、Grand Alliance PDF，以及 February 2026 Rivals/Nemesis 格式文件。

尚未取得並驗證完整的最新競賽格式／禁限PDF。11月20日公告已出現與2月格式不同的卡片禁限，故資格顯示為「依已取得格式可用／不在已取得競賽輪替」，並非無條件的最新競賽合法認證。依已取得資料51支屬可用新版卡範圍，18支使用非輪替的大聯盟共用規則。

部分紙本戰幫完整卷軸、背景、成員及分析仍缺。詳見 [查核報告](AUDIT.md) 與每筆 pending。部分人數採 UnderworldsDB 次級來源，官卡數待查。Eyes of the Nine 涉及恐魔替換，未直接把六張卡當六名起始戰士。Thyrielle的Tzul不是額外戰士；Borgit的Rigg and Shamm共用戰士卡。

模型圖片尚無已確認的再發布授權，採CSS原創抽象替代圖，明示非官方模型；不附官方PDF或模型圖片副本。官方名稱與相關權利歸原權利人。

## 維護

- `data/warbands.json`：前端資料，每筆有穩定 `id`。請勿更動已分享的ID。
- `data/sources.json`：網站版本、查證日期、來源與整體限制。
- `data/roster-audit.json`：名單與官方分組證據，非全部卷軸驗證完成的證明。
- `js/app.js` / `css/style.css`：互動與樣式。
- `tests/validate.py`：結構、去重、名單一致性檢查。

更新時讀最新官方下載／FAQ／格式及卡片；逐欄記來源。僅有勘誤片段時不可宣稱完整卷軸。每次替換版本應保留日期與舊版本差異。未知內容留 `null` 並在 `pending` 說明，不以推測填滿。

本機：`python3 -m http.server 8133`。檢查：`python3 tests/validate.py`、`node --check js/app.js`。提交main後由GitHub Pages發布，務必檢查實際公開網址及資料JSON。

Google Fonts為可選外部字型；連線失敗時使用系統字型，主要功能不依賴外部服務。網站為靜態hash路由，搜尋引擎與社群預覽不會為每個戰幫產生獨立標題卡。
