"""存款計算機：單筆存款、每月存款、達標年數。"""

PRINCIPAL = 100000   # 本金（元）
RATE = 0.02          # 年利率 2%
YEARS = 10           # 存幾年
MONTHLY = 3000       # 每月存入（元）
GOAL = 150000        # 目標金額（元）


def compound_value(principal, rate, years):
    """一筆錢存 years 年，每年複利一次，回傳到期金額。"""
    return principal * (1 + rate) ** years


def monthly_saving_value(monthly, rate, years):
    """每月月底存入固定金額，回傳到期金額。"""
    month_rate = rate / 12
    months = years * 12
    return monthly * ((1 + month_rate) ** months - 1) / month_rate


def years_to_goal(principal, rate, goal):
    """回傳本金要存滿幾年才會達到目標金額。"""
    if principal <= 0:
        raise ValueError("本金必須大於 0")
    if rate <= 0:
        raise ValueError("年利率必須大於 0，否則永遠達不到目標")
    years = 0
    while compound_value(principal, rate, years) < goal:
        years += 1
    return years


if __name__ == "__main__":
    print(f"單筆存款到期金額：{compound_value(PRINCIPAL, RATE, YEARS):,.0f} 元")
    print(f"每月存款到期金額：{monthly_saving_value(MONTHLY, RATE, YEARS):,.0f} 元")
    print(f"存到 {GOAL:,} 元需要：{years_to_goal(PRINCIPAL, RATE, GOAL)} 年")

    # 示範輸入檢查：利率填 0 會被擋下來
    try:
        years_to_goal(PRINCIPAL, 0, GOAL)
    except ValueError as error:
        print(f"輸入檢查：{error}")
