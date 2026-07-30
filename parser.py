"""
parser.py

使用 BeautifulSoup 解析 HTML
"""

from bs4 import BeautifulSoup


def parse(html, keyword):
    """
    解析HTML

    Parameters
    ----------
    html : str

    keyword : str

    Returns
    -------
    list
    """

    soup = BeautifulSoup(

        html,

        "lxml"

    )

    results = []

    # -------------------------
    # 取得網站標題
    # -------------------------

    if soup.title:

        results.append({

            "keyword": keyword,

            "title": soup.title.text.strip(),

            "url": ""

        })

    # -------------------------
    # 找出所有超連結
    # -------------------------

    for a in soup.find_all(

        "a",

        href=True

    ):

        text = a.get_text(strip=True)

        href = a["href"]

        # 忽略沒有文字的連結
        if text == "":

            continue

        results.append({

            "keyword": keyword,

            "title": text,

            "url": href

        })

    return results