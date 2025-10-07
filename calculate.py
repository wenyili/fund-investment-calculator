"""使用 Fund 类计算基金收益"""

import json
import argparse
from datetime import datetime, date
from src.fund import Fund


def load_config():
    """加载配置文件"""
    with open('data.json', 'r', encoding='utf-8') as f:
        return json.load(f)


def parse_date(date_str):
    """解析日期字符串"""
    return datetime.strptime(date_str, '%Y-%m-%d').date()


def process_fund(config, debug=False):
    """处理单个基金配置"""
    # 解析定投规则
    regular_rule = None
    if config.get('regular_rule'):
        rule = config['regular_rule']
        regular_rule = {
            'start_date': parse_date(rule['start_date']),
            'interval': rule['interval'],
            'amount': rule['amount']
        }
        if rule['interval'] == 'monthly':
            regular_rule['day'] = rule['day']
        elif rule['interval'] == 'weekly':
            regular_rule['weekday'] = rule['weekday']

    # 解析跳过日期
    skip_dates = []
    if config.get('skip_dates'):
        for d in config['skip_dates']:
            skip_dates.append(parse_date(d))

    # 解析手动投资
    manual_investments = []
    if config.get('manual_investments'):
        for inv in config['manual_investments']:
            manual_investments.append({
                'date': parse_date(inv['date']),
                'amount': inv['amount']
            })

    # 创建基金对象
    fund = Fund(
        fund_code=config['fund_code'],
        buy_fee_rate=config.get('buy_fee_rate', 0.0015),
        regular_rule=regular_rule,
        skip_dates=skip_dates,
        manual_investments=manual_investments
    )

    # 如果配置中有 fund_name，设置基金名称
    if config.get('fund_name'):
        fund.set_fund_name(config['fund_name'])

    print(f"基金代码: {fund.fund_code}")
    print(f"基金名称: {fund.fund_name}")
    print(f"申购费率: {fund.buy_fee_rate * 100}%")

    # 获取投资记录
    records = fund.get_investment_records()

    # 仅在 debug 模式下打印投资明细
    if debug:
        print(f"\n投资明细 (共 {len(records)} 笔):")
        print(f"{'日期':<12} {'金额':<10} {'净值':<8} {'份额':<12} {'手续费':<10}")
        print("-" * 80)

        for r in records:
            print(f"{r['date']} {r['amount']:>10.2f} {r['nav']:>8.4f} {r['shares']:>12.4f} {r['fee']:>10.2f}")

    # 计算收益
    result = fund.calculate_return()

    print(f"\n收益分析 (截至 {result['as_of_date']}):")
    print(f"总投入:       {result['total_cost']:>12.2f} 元")
    print(f"扣费后投入:   {result['total_net_cost']:>12.2f} 元")
    print(f"持有份额:     {result['total_shares']:>12.4f} 份")
    print(f"当前净值:     {result['current_nav']:>12.4f}")
    print(f"当前市值:     {result['current_value']:>12.2f} 元")
    print(f"累计收益:     {result['profit']:>12.2f} 元")
    print(f"收益率:       {result['return_rate']:>12.2f}%")
    print(f"年化收益率:   {result['annualized_return']:>12.2f}%")
    print(f"IRR:          {result['irr']:>12.2f}%")


def main():
    # 解析命令行参数
    parser = argparse.ArgumentParser(description='计算基金收益')
    parser.add_argument('--fund_code', type=str, help='指定基金代码')
    parser.add_argument('--debug', action='store_true', help='显示投资明细')
    args = parser.parse_args()

    # 加载配置
    configs = load_config()

    # 如果指定了基金代码，只处理该基金
    if args.fund_code:
        config = next((c for c in configs if c['fund_code'] == args.fund_code), None)
        if config:
            process_fund(config, debug=args.debug)
        else:
            print(f"错误: 未找到基金代码 {args.fund_code} 的配置")
    else:
        # 处理所有基金
        for i, config in enumerate(configs):
            if i > 0:
                print("\n\n" + "#" * 80 + "\n")
            process_fund(config, debug=args.debug)


if __name__ == '__main__':
    main()
