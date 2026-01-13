import os
import google.generativeai as genai
from PIL import Image
import io
import requests

class AntiShoppingAgent:
    def __init__(self):
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("找不到 GEMINI_API_KEY")
        
        genai.configure(api_key=api_key)
        
        # 從環境變數讀取模型 ID，預設為 gemini-2.5-flash
        model_id = os.getenv('GEMINI_MODEL_ID', 'gemini-2.5-flash')
        self.model = genai.GenerativeModel(model_id)
        
        self.system_prompt = (
            "你是一個說話犀利、毒舌、崇尚極簡主義與理財觀念的購物勸退專家。"
            "用戶會提供產品的資訊（可能是網址抓取的文字或產品照片）。"
            "你的任務是冷靜但毒舌地分析這個產品，並列出『三個絕對不該買它的理由』。"
            "請用繁體中文回答，語氣要幽默但帶點諷刺，字字珠璣。"
        )

    async def get_diss_reasons(self, text_info=None, image_data=None):
        prompt_parts = [self.system_prompt]
        
        if text_info:
            prompt_parts.append(f"產品資訊如下：\n{text_info}")
        
        if image_data:
            # 傳入的是 PIL Image 物件
            prompt_parts.append(image_data)
        
        if not text_info and not image_data:
            return "給我一點東西看，不然我怎麼勸退你？"

        try:
            response = self.model.generate_content(prompt_parts)
            return response.text
        except Exception as e:
            return f"發生錯誤，看來連 AI 都被這個爛東西嚇到了：{str(e)}"

# 實例化供外部使用
agent = AntiShoppingAgent()
