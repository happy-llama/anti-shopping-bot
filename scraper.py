import requests
from bs4 import BeautifulSoup

def scrape_product_info(url):
    """
    抓取網址的基本資訊，如標題和描述。
    """
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 抓取標題
        title = soup.title.string if soup.title else "找不到標題"
        
        # 抓取 Meta Description (通常包含商品簡介)
        description = ""
        meta_desc = soup.find('meta', attrs={'name': 'description'}) or soup.find('meta', attrs={'property': 'og:description'})
        if meta_desc:
            description = meta_desc.get('content', '')

        # 如果是電商網站，可能需要更精確的抓取，這裡先做通用處理
        return {
            "title": title.strip(),
            "description": description.strip(),
            "url": url
        }
    except Exception as e:
        print(f"爬取失敗: {e}")
        return None

if __name__ == "__main__":
    # 測試用
    test_url = "https://www.apple.com/tw/iphone-15-pro/"
    print(scrape_product_info(test_url))
