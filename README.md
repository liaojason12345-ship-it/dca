# DCA 定投計算機

選擇台股、美股或加密貨幣，比較每天、每週、每月定期定額與單筆投入的報酬。
價格來自 Yahoo Finance（還原股價），由 GitHub Actions 每天自動更新。

## 架站步驟（免費，約 10 分鐘）

1. 到 https://github.com 註冊帳號並登入。
2. 右上角「+」→「New repository」，名稱例如 `dca`，選 **Public**，按「Create repository」。
3. 在新專案頁面點「uploading an existing file」，把這個資料夾裡的
   `index.html`、`build_data.py`、`README.md` 和整個 `data` 資料夾拖進去，按「Commit changes」。
4. 建立自動更新：點「Add file」→「Create new file」，
   檔名輸入 `.github/workflows/update-prices.yml`，
   內容貼上本資料夾 `.github/workflows/update-prices.yml` 的全部文字，按「Commit changes」。
5. 開網站：「Settings」→ 左側「Pages」→ Source 選「Deploy from a branch」，
   Branch 選 `main`、資料夾 `/ (root)`，按「Save」。
   約 1–2 分鐘後網址會顯示在同一頁，格式是 `https://你的帳號.github.io/dca/`。
6. 測一次自動更新：「Actions」→ 左側「update-prices」→「Run workflow」。
   跑完是綠色勾勾，`data/index.json` 裡的更新時間會變成剛剛。

之後每天台灣時間 07:40（美股收盤後）和平日 14:10（台股收盤後）會自動更新價格。

## 增減標的

編輯 `build_data.py` 最上面的 `SYMBOLS` 清單，存檔後到 Actions 手動跑一次 update-prices。
台股代號加 `.TW`（上市）或 `.TWO`（上櫃），加密貨幣用 `BTC-USD` 這種寫法。

## 注意

- Yahoo Finance 為非官方資料來源，偶爾會出錯；台股若有單日超過 11% 的跳動，會自動捨棄之前的資料。
- 歷史回測不代表未來報酬，也不是投資建議。
