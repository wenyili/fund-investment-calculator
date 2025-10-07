"""
基金定投计算示例
"""

from datetime import date
from src.fund import Fund


def example_monthly_investment():
    """示例1：每月定投"""
    print("=" * 60)
    print("示例1：每月定投")
    print("=" * 60)

    # 创建基金对象：易方达蓝筹精选混合（005827）
    fund = Fund(
        fund_code="005827",
        buy_fee_rate=0.0015,  # 0.15% 申购费
        regular_rule={
            "start_date": date(2024, 1, 15),  # 从2024年1月15日开始
            "interval": "monthly",             # 每月定投
            "day": 15,                         # 每月15日
            "amount": 1000                     # 每次1000元
        },
        skip_dates=[
            # date(2024, 3, 15),  # 假设3月15日定投失败
        ],
        manual_investments=[
            {"date": date(2024, 2, 10), "amount": 5000},  # 2月10日手动买入5000元
        ]
    )

    print(f"\n基金名称: {fund.fund_name}")
    print(f"基金代码: {fund.fund_code}")
    print(f"申购费率: {fund.buy_fee_rate * 100}%")

    # 获取所有投资日期
    print("\n所有投资日期:")
    dates = fund.get_all_investment_dates()
    for d in dates:
        print(f"  {d}")

    # 获取投资记录
    print("\n投资记录明细:")
    records = fund.get_investment_records()
    print(f"{'日期':<12} {'投入':<10} {'手续费':<10} {'净值':<10} {'份额':<10}")
    print("-" * 60)
    for r in records:
        print(f"{r['date']} {r['amount']:>8.2f} {r['fee']:>8.2f} {r['nav']:>8.4f} {r['shares']:>8.4f}")

    # 计算总体收益
    print("\n总体收益情况:")
    result = fund.calculate_return()
    print(f"  计算日期: {result['as_of_date']}")
    print(f"  总投入: ¥{result['total_cost']:.2f}")
    print(f"  总份额: {result['total_shares']:.4f}")
    print(f"  当前净值: {result['current_nav']:.4f}")
    print(f"  当前价值: ¥{result['current_value']:.2f}")
    print(f"  收益金额: ¥{result['profit']:.2f}")
    print(f"  收益率: {result['return_rate']:.2f}%")
    print(f"  年化收益率: {result['annualized_return']:.2f}%")
    print(f"  IRR: {result['irr']:.2f}%")

    # 每笔投资收益
    print("\n每笔投资收益明细:")
    each_result = fund.calculate_each_investment_return()
    print(f"{'日期':<12} {'投入':<10} {'买入净值':<10} {'当前净值':<10} {'收益':<10} {'收益率':<10}")
    print("-" * 70)
    for r in each_result:
        print(f"{r['date']} ¥{r['amount']:>7.2f} {r['buy_nav']:>8.4f} {r['current_nav']:>8.4f} "
              f"¥{r['profit']:>7.2f} {r['return_rate']:>6.2f}%")


def example_weekly_investment():
    """示例2：每周定投"""
    print("\n\n" + "=" * 60)
    print("示例2：每周定投")
    print("=" * 60)

    fund = Fund(
        fund_code="110022",  # 易方达消费行业股票
        buy_fee_rate=0.0012,
        regular_rule={
            "start_date": date(2024, 9, 1),
            "interval": "weekly",
            "weekday": 4,      # 每周五（0=周一, 4=周五）
            "amount": 500
        }
    )

    print(f"\n基金名称: {fund.fund_name}")
    print(f"基金代码: {fund.fund_code}")

    dates = fund.get_all_investment_dates()
    print(f"\n共有 {len(dates)} 个投资日")
    print("前5个投资日:", dates[:5])

    result = fund.calculate_return()
    print(f"\n收益率: {result['return_rate']:.2f}%")
    print(f"IRR: {result['irr']:.2f}%")


def example_calculate_historical_return():
    """示例3：计算历史某一天的收益"""
    print("\n\n" + "=" * 60)
    print("示例3：计算历史收益")
    print("=" * 60)

    fund = Fund(
        fund_code="005827",
        regular_rule={
            "start_date": date(2024, 1, 15),
            "interval": "monthly",
            "day": 15,
            "amount": 1000
        }
    )

    # 计算9月底的收益
    historical_date = date(2024, 9, 30)
    result = fund.calculate_return(as_of_date=historical_date)

    print(f"\n截止 {historical_date} 的收益:")
    print(f"  总投入: ¥{result['total_cost']:.2f}")
    print(f"  当时价值: ¥{result['current_value']:.2f}")
    print(f"  收益: ¥{result['profit']:.2f} ({result['return_rate']:.2f}%)")

    # 对比当前收益
    current_result = fund.calculate_return()
    print(f"\n当前收益:")
    print(f"  总投入: ¥{current_result['total_cost']:.2f}")
    print(f"  当前价值: ¥{current_result['current_value']:.2f}")
    print(f"  收益: ¥{current_result['profit']:.2f} ({current_result['return_rate']:.2f}%)")


if __name__ == "__main__":
    try:
        # 运行示例1
        example_monthly_investment()

        # 运行示例2
        # example_weekly_investment()

        # 运行示例3
        # example_calculate_historical_return()

    except Exception as e:
        print(f"\n错误: {e}")
        import traceback
        traceback.print_exc()
