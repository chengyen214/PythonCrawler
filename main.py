"""
main.py

程式入口
"""

# 匯入設定
from config import KEYWORDS
from config import TARGET_SITES
from config import HEADERS

# 匯入下載功能
from crawler import fetch

# 匯入HTML解析
from parser import parse

# 匯入Excel
from exporter import save_excel


# ---------------------
# 建立空清單
# ---------------------

results = []

# ---------------------
# 逐一關鍵字
# ---------------------

for keyword in KEYWORDS:

    print("=" * 50)

    print(f"搜尋關鍵字：{keyword}")

    print("=" * 50)

    # 每個網站都下載一次
    for site in TARGET_SITES:

        print(f"下載網站：{site}")

        html = fetch(

            site,

            HEADERS

        )

        # 如果下載失敗
        if html is None:

            continue

        # 開始解析HTML
        data = parse(

            html,

            keyword

        )

        # 加入結果
        results.extend(data)

# ---------------------
# 匯出Excel
# ---------------------

save_excel(results)

print()

print("全部完成")