# 小麥與白 KŌHAKU PÂTISSERIE｜甜點作品集網站

以 **Python + Flask** 打造的日系奶油簡約風多頁面甜點作品集網站，已完成 **GitHub** 與 **Vercel** 部署設定。

## 專案結構

```text
.
├── api/
│   └── index.py              # Vercel Serverless Flask 入口
├── app.py                    # 本機開發啟動檔（python app.py）
├── data/
│   └── desserts.json         # 品牌資訊、分類、作品清單、工作室歷程
├── static/
│   ├── css/style.css         # 日系奶油簡約風樣式
│   ├── js/main.js            # 導覽列與捲動互動
│   └── images/               # 甜點攝影圖片
├── templates/
│   ├── base.html             # 共用版型（頁首、頁尾）
│   ├── index.html            # 首頁
│   ├── portfolio.html        # 作品集（分類篩選）
│   ├── dessert_detail.html   # 單一作品詳情頁
│   ├── about.html            # 關於工作室
│   ├── contact.html          # 預約與聯絡表單
│   └── 404.html              # 404 頁面
├── requirements.txt          # Python 套件清單
├── vercel.json               # Vercel 路由設定
└── .gitignore
```

## 1. 本機開發與預覽

```bash
# 建立並啟用虛擬環境（建議）
python -m venv .venv
.venv\Scripts\activate      # Windows PowerShell
# source .venv/bin/activate # macOS / Linux

# 安裝相依套件
pip install -r requirements.txt

# 啟動網站
python app.py
```

打開瀏覽器前往 `http://127.0.0.1:5000` 即可預覽。

## 2. 如何新增或修改甜點作品？

只要編輯 `data/desserts.json` 即可，不需修改 Python 程式碼：
1. 將新甜點照片放進 `static/images/`。
2. 在 `data/desserts.json` 的 `desserts` 陣列中新增一筆物件（含 `slug`、`title`、`category`、`image`、`notes`、`specs` 等欄位）。
3. 設為 `"featured": true` 的作品會同步顯示在首頁「精選季節作品」。

## 3. 上傳到 GitHub

先在 GitHub 建立一個新的 Repository（不要勾選自動產生 README），接著在專案資料夾執行：

```bash
git init
git add .
git commit -m "Initial commit: Flask dessert portfolio website"
git branch -M main
git remote add origin https://github.com/<你的帳號>/<你的repo名稱>.git
git push -u origin main
```

## 4. 部署到 Vercel

1. 登入 [Vercel](https://vercel.com/)，點選 **Add New → Project**。
2. 選擇剛剛上傳到 GitHub 的 Repository 並按 **Import**。
3. Framework Preset 會自動偵測為 **Flask / Python**（不需額外設定 Build Command）。
4. 點選 **Deploy**，數十秒後即可獲得專屬的 `https://xxx.vercel.app` 網址。
5. 之後只要 `git push` 到 GitHub `main` 分支，Vercel 就會自動重新部署。

> **提醒**：Vercel Serverless 環境為唯讀檔案系統，聯絡表單目前為展示模式（送出後顯示提示訊息）。若需要實際收到來信，可串接 [Formspree](https://formspree.io/) 或 [Resend](https://resend.com/)。
