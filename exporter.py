"""
exporter.py

輸出 Excel
"""

import pandas as pd


def save_excel(data):
    """
    儲存Excel
    """

    df = pd.DataFrame(data)

    df.to_excel(

        "result.xlsx",

        index=False

    )

    print("已輸出 result.xlsx")