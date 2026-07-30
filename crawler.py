"""
crawler.py

負責下載網頁
"""

import requests


def fetch(url, headers):
    """
    下載網頁

    Parameters
    ----------
    url : str
        網址

    headers : dict
        HTTP Header

    Returns
    -------
    str
        HTML內容

    None
        如果失敗
    """

    try:

        # 發送 GET Request
        response = requests.get(

            url,

            headers=headers,

            timeout=10

        )

        # HTTP錯誤會丟出例外
        response.raise_for_status()

        # 回傳HTML
        return response.text

    except Exception as e:

        print(f"下載失敗：{url}")

        print(e)

        return None