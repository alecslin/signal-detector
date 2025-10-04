# config.py

# 定義我們要探測的訊號源列表
# 每個訊號源都是一個字典，包含類型、名稱和目標URL
# 我們使用 .json URL，這樣可以直接獲取結構化數據，避免解析HTML的複雜性

TARGETS = [
    {
        "type": "reddit",
        "name": "sysadmin",
        "url": "https://www.reddit.com/r/sysadmin/new.json?limit=100"
    },
    {
        "type": "reddit",
        "name": "videography",
        "url": "https://www.reddit.com/r/videography/new.json?limit=100"
    },
    # 未來可以輕鬆擴展到其他來源
    # {
    #     "type": "github_trending",
    #     "name": "python",
    #     "url": "..." # 假設的API URL
    # }
]