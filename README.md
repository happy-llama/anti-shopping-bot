# 🛍️ Anti-Shopping Bot (購物勸退機器人)

這是一個基於 **Discord** 與 **Google Gemini AI** 的理財輔助機器人。它的核心目標只有一個：**阻止你亂花錢**。

當你貼上商品連結或圖片時，機器人會化身為一位「毒舌理財專家」，分析該產品的缺點、過度行銷的話術，並列出**三個你不該買的理由**。

## ✨ 功能特色

*   **多模態分析**：支援 **圖片** (Gemini Vision) 與 **網址連結** (爬蟲 + 文字分析)。
*   **省錢模式 (觸發機制)**：機器人不會隨便插嘴，只有在被 **Tag (@)** 或出現 **關鍵字** (如：勸退、滅火) 時才會運作，節省 API 費用。
*   **頻道管理**：可指定機器人只在特定的頻道 (白名單) 中運作。
*   **毒舌人設**：採用幽默且犀利的語氣，打破你的購物衝動。

---

## 🛠️ 安裝與執行

### 1. 環境需求
*   Python 3.8 或以上
*   一個 Discord 帳號
*   Google Gemini API Key

### 2. 安裝套件
在專案目錄下執行：
```bash
pip install -r requirements.txt
```

### 3. 設定環境變數
請複製 `.env.example` 為 `.env`：
```bash
cp .env.example .env
```
然後編輯 `.env` 檔案，填入您的設定 (詳細教學見下節)。

### 4. 啟動機器人
```bash
python main.py
```

---

## 🤖 如何建立與設定 Discord Bot

要讓機器人運作，您需要先去 Discord 申請一個機器人帳號。

### 第一步：建立應用程式
1.  前往 [Discord Developer Portal](https://discord.com/developers/applications)。
2.  點擊右上角的 **"New Application"**。
3.  輸入名稱 (例如：`購物勸退專家`)，勾選同意條款後點擊 Create。

### 第二步：建立 Bot 與取得 Token
1.  在左側選單點選 **"Bot"**。
2.  (可選) 上傳一個看起來很嚴肅或好笑的頭像。
3.  點擊 **"Reset Token"** 按鈕。
    *   ⚠️ **注意**：這串 Token 只會顯示一次，請立即複製並貼到您的 `.env` 檔案中的 `DISCORD_BOT_TOKEN` 欄位。

### 第三步：開啟權限 (Privileged Intents) 🌟 重要
為了讓機器人能讀取訊息，您**必須**開啟以下權限：
1.  在 **Bot** 頁面下方找到 **"Privileged Gateway Intents"** 區塊。
2.  **勾選全部三個選項**：
    *   ✅ Presence Intent
    *   ✅ Server Members Intent
    *   ✅ **Message Content Intent** (這個最重要！)
3.  點擊下方的 **"Save Changes"**。

### 第四步：邀請機器人進入伺服器
1.  在左側選單點選 **"OAuth2"** -> **"URL Generator"**。
2.  在 **Scopes** 區塊勾選：`bot`。
3.  在 **Bot Permissions** 區塊勾選：
    *   `Send Messages`
    *   `Read Message History`
    *   `Embed Links`
    *   `Attach Files`
    *   `View Channels`
4.  複製最下方的 **Generated URL**，貼到瀏覽器，選擇您的伺服器進行邀請。

---

## ⚙️ 詳細設定說明 (.env)

打開您的 `.env` 檔案，您可以調整以下參數：

| 變數名稱 | 說明 | 範例                                         |
| :--- | :--- |:-------------------------------------------|
| `DISCORD_BOT_TOKEN` | Discord 機器人的 Token (必填) | `MTEy...`                                  |
| `GEMINI_API_KEY` | Google Gemini API 金鑰 (必填) | `AIza...`                                  |
| `GEMINI_MODEL_ID` | AI 模型型號 | `gemini-2.5-flash` (預設) 或 `gemini-2.5-pro` |
| `TARGET_CHANNEL_IDS` | 限制運作的頻道 ID (選填) <br> 若不填則所有頻道皆可使用。多個 ID 用逗號分隔。 | `12345678, 87654321`                       |
| `TRIGGER_KEYWORDS` | 觸發關鍵字 (選填) <br> 只有包含這些字或 Tag 機器人時才會回應。 | `勸退,滅火,不買,智商稅`                             |

### 💡 如何取得頻道 ID？
1.  在 Discord 設定中開啟 **開發者模式** (User Settings -> Advanced -> Developer Mode)。
2.  對著頻道名稱按右鍵，點擊 **"Copy Channel ID"**。

---

## 🚀 使用範例

**情境 1：網址勸退**
> **User**: @購物勸退專家 這鍵盤好帥，幫我勸退 https://www.example.com/keyboard
>
> **Bot**: 這裡有三個你不該買的理由... (開始分析網頁內容)

**情境 2：圖片勸退**
> **User**: (上傳一張包包的照片) 這包包值得買嗎？ #勸退
>
> **Bot**: (分析圖片) 1. 這個材質看起來很難保養... 2. 這種顏色下一季就過氣了...

---

## 📝 專案結構

*   `main.py`: 程式進入點，處理 Discord 事件監聽。
*   `ai_agent.py`: 封裝 Google Gemini API 的呼叫邏輯與 Prompt。
*   `scraper.py`: 簡易網頁爬蟲，用於抓取商品標題與描述。
