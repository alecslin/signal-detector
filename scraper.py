# scraper.py

import requests
import json
import os
from datetime import datetime

# 定義原始數據的存儲路徑
RAW_DATA_DIR = "raw_data"

def scrape_target(target: dict):
    """
    根據指定的目標，抓取數據並存儲為JSON檔案。
    """
    print(f"[{datetime.now()}] 開始探測訊號源: {target['name']} ({target['type']})")

    # 設置一個 User-Agent，這是良好的爬蟲禮儀
    headers = {
        'User-Agent': 'SignalDetectorBot/1.0 (by /u/YourUsername)' # 建議換成您自己的Reddit用戶名
    }

    try:
        response = requests.get(target['url'], headers=headers, timeout=15)
        # 檢查請求是否成功
        response.raise_for_status()
        data = response.json()

        # 確保 raw_data 資料夾存在
        os.makedirs(RAW_DATA_DIR, exist_ok=True)

        # 建立一個唯一的檔案名稱，包含來源、名稱和時間戳
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{target['type']}_{target['name']}_{timestamp}.json"
        filepath = os.path.join(RAW_DATA_DIR, filename)

        # 將抓取到的數據寫入檔案
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

        print(f"✅ 訊號儲存成功: {filepath}")

        # 在真實的事件驅動架構中，這裡會發出一個事件到訊息佇列 (Message Queue)
        # 例如： queue.publish('raw_data_received', {'filepath': filepath, 'source': target['name']})
        # 現在，我們只印出訊息來模擬這個動作
        print(f"📢 已發出『新數據』通知，來源: {target['name']}")


    except requests.exceptions.RequestException as e:
        print(f"❌ 探測失敗: {target['name']}. 錯誤: {e}")