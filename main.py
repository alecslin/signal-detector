# main.py

import schedule
import time
from datetime import datetime

from config import TARGETS
from scraper import scrape_target

def run_pipeline():
    """
    運行一次完整的探測流程，遍歷所有目標。
    """
    print("\n==================================================")
    print(f"🚀 開始執行新一輪的訊號探測 @ {datetime.now()}")
    print("==================================================")
    for target in TARGETS:
        scrape_target(target)
        time.sleep(2) # 在抓取不同目標之間稍作停頓，避免請求過於頻繁

def main():
    """
    主函數，設置排程並啟動無限循環。
    """
    print("🤖 訊號探測器引擎已啟動。")
    
    # 在程式啟動時先立即執行一次
    run_pipeline()

    # 設定排程：每 1 小時執行一次探測流程
    # 為了方便測試，您可以改成 .every(1).minutes
    schedule.every(1).hour.do(run_pipeline)

    print(f"🕒 已設定排程，每1小時執行一次。下次執行時間: {schedule.next_run}")

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()