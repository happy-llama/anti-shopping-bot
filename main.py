import os
import re
import discord
from discord.ext import commands
from dotenv import load_dotenv
import requests
from io import BytesIO
from PIL import Image

# 載入環境變數 (必須在匯入 ai_agent 之前執行)
load_dotenv()

from scraper import scrape_product_info
from ai_agent import agent

TOKEN = os.getenv('DISCORD_BOT_TOKEN')
# 支援多個頻道 ID，請用逗號分隔，例如: 123456,789012
target_channels_str = os.getenv('TARGET_CHANNEL_IDS', '')
TARGET_CHANNEL_IDS = [str(x).strip() for x in target_channels_str.split(',') if x.strip()]

# 讀取觸發關鍵字，預設為：勸退,滅火,不買,拔草
trigger_keywords_str = os.getenv('TRIGGER_KEYWORDS', '勸退,滅火,不買,拔草,想買')
TRIGGER_KEYWORDS = [k.strip() for k in trigger_keywords_str.split(',') if k.strip()]

# 正則表達式用於偵測網址
URL_PATTERN = r'https?://[^\s]+'

# 設定 Discord Bot 的權限
intents = discord.Intents.default()
intents.message_content = True 

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'機器人已上線：{bot.user.name} (ID: {bot.user.id})')
    if TARGET_CHANNEL_IDS:
        print(f'目前監聽的頻道 ID: {TARGET_CHANNEL_IDS}')
    else:
        print('目前監聽所有頻道 (未設定白名單)')
    print(f'目前的觸發關鍵字: {TRIGGER_KEYWORDS}')
    print('------')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    # 1. 檢查頻道白名單
    if TARGET_CHANNEL_IDS and str(message.channel.id) not in TARGET_CHANNEL_IDS:
        return

    # 2. 檢查觸發條件 (Tag 機器人 或 包含關鍵字)
    is_mentioned = bot.user.mentioned_in(message)
    has_keyword = any(keyword in message.content for keyword in TRIGGER_KEYWORDS)

    # 如果既沒有 Tag 也沒有關鍵字，就直接忽略
    if not (is_mentioned or has_keyword):
        return

    # 處理圖片附件
    if message.attachments:
        for attachment in message.attachments:
            if any(attachment.filename.lower().endswith(ext) for ext in ['png', 'jpg', 'jpeg', 'webp']):
                await message.channel.typing()
                
                # 下載圖片並轉換為 PIL 格式給 Gemini
                resp = requests.get(attachment.url)
                img = Image.open(BytesIO(resp.content))
                
                # 如果訊息中也有文字，一起傳入
                text_context = message.content if message.content else "這張圖片裡的產品值得買嗎？"
                
                result = await agent.get_diss_reasons(text_info=text_context, image_data=img)
                await message.reply(result)
                return # 處理完圖片就先結束，避免重複觸發網址偵測

    # 偵測並處理網址
    urls = re.findall(URL_PATTERN, message.content)
    if urls:
        await message.channel.typing()
        first_url = urls[0]
        product_info = scrape_product_info(first_url)
        
        if product_info:
            context = f"標題: {product_info['title']}\n描述: {product_info['description']}\n網址: {product_info['url']}"
            result = await agent.get_diss_reasons(text_info=context)
            await message.reply(result)
        else:
            await message.reply("這網址我看不懂，可能是你的品味太獨特了。")
        return

    await bot.process_commands(message)

if __name__ == "__main__":
    if not TOKEN:
        print("錯誤：找不到 DISCORD_BOT_TOKEN。請在 .env 檔案中設定。")
    else:
        bot.run(TOKEN)
