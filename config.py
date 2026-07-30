"""
config.py

集中管理所有設定
之後如果要新增網站或關鍵字
只需要修改這個檔案
"""

# ==============================
# 搜尋關鍵字
# ==============================

KEYWORDS = [

    "Python",

    "Artificial Intelligence",

    "Semiconductor"

]

# ==============================
# 要抓取的網站
# ==============================

TARGET_SITES = [

    "https://www.python.org",

    "https://news.ycombinator.com"

]

# ==============================
# HTTP Header
#
# 有些網站會拒絕沒有 User-Agent 的請求
# ==============================

HEADERS = {

    "User-Agent":
    "Mozilla/5.0"

}