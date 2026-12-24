"""存款計算機：計算單筆存款的到期金額。"""

PRINCIPAL = 100000   # 本金（元）
RATE = 0.02          # 年利率 2%
YEARS = 10           # 存幾年


def compound_value(principal, rate, years):
    """一筆錢存 years 年，每年複利一次，回傳到期金額。"""
    return principal * (1 + rate) ** years


if __name__ == "__main__":
    print(f"單筆存款到期金額：{compound_value(PRINCIPAL, RATE, YEARS):,.0f} 元")
