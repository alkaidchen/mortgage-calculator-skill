#!/usr/bin/env python3
"""房贷计算器：支持等额本息和等额本金两种还款方式，组合贷款（公积金+商贷）"""

import argparse


def equal_installment(principal, annual_rate, months):
    """等额本息：每月还款额固定
    返回：月供, 总利息
    """
    monthly_rate = annual_rate / 12
    if monthly_rate == 0:
        monthly_payment = principal / months
        return monthly_payment, 0.0
    monthly_payment = principal * monthly_rate * (1 + monthly_rate) ** months / (
        (1 + monthly_rate) ** months - 1
    )
    total_payment = monthly_payment * months
    total_interest = total_payment - principal
    return monthly_payment, total_interest


def equal_principal(principal, annual_rate, months):
    """等额本金：每月本金固定，利息递减
    返回：首月还款额, 末月还款额, 总利息
    """
    monthly_rate = annual_rate / 12
    principal_per_month = principal / months
    first_month_payment = principal_per_month + principal * monthly_rate
    last_month_payment = principal_per_month + principal_per_month * monthly_rate
    total_interest = (principal * monthly_rate * (months + 1)) / 2
    return first_month_payment, last_month_payment, total_interest


def format_money(amount):
    """格式化金额，保留2位小数，加千分位"""
    return f"{amount:,.2f}"


def main():
    parser = argparse.ArgumentParser(description="房贷计算器（组合贷款：公积金+商贷）")
    parser.add_argument("total_price", type=float, help="房子总价（万元）")
    parser.add_argument("down_payment", type=float, help="首付款（万元）")
    parser.add_argument("--years", type=int, default=30, help="还款年限（默认30年）")
    parser.add_argument("--gjj-amount", type=float, default=108, help="公积金贷款额度（万元，默认108万）")
    parser.add_argument("--gjj-rate", type=float, default=2.35, help="公积金贷款年利率（%%，默认2.35%%）")
    parser.add_argument("--sd-rate", type=float, default=3.35, help="商贷年利率（%%，默认3.35%%）")
    args = parser.parse_args()

    total_price = args.total_price
    down_payment = args.down_payment
    years = args.years
    gjj_amount = args.gjj_amount
    gjj_rate = args.gjj_rate / 100
    sd_rate = args.sd_rate / 100

    total_loan = total_price - down_payment
    if gjj_amount > total_loan:
        gjj_amount = total_loan
    sd_amount = total_loan - gjj_amount
    months = years * 12

    print("=" * 60)
    print("                    房 贷 计 算 器")
    print("=" * 60)
    print(f"  房屋总价：{format_money(total_price)} 万元")
    print(f"  首付款：  {format_money(down_payment)} 万元")
    print(f"  贷款总额：{format_money(total_loan)} 万元")
    print(f"    ├─ 公积金贷款：{format_money(gjj_amount)} 万元 | 利率 {args.gjj_rate}%")
    print(f"    └─ 商业贷款：  {format_money(sd_amount)} 万元 | 利率 {args.sd_rate}%")
    print(f"  还款年限：{years} 年（{months} 期）")

    # --- 等额本息 ---
    gjj_monthly_ei, gjj_interest_ei = equal_installment(gjj_amount * 10000, gjj_rate, months)
    sd_monthly_ei, sd_interest_ei = equal_installment(sd_amount * 10000, sd_rate, months)
    total_monthly_ei = gjj_monthly_ei + sd_monthly_ei
    total_interest_ei = gjj_interest_ei + sd_interest_ei
    total_repay_ei = total_loan * 10000 + total_interest_ei

    print()
    print("-" * 60)
    print("  【方案一】等额本息（每月还款额固定）")
    print("-" * 60)
    print(f"  每月还款：{format_money(total_monthly_ei)} 元")
    print(f"    ├─ 公积金部分：{format_money(gjj_monthly_ei)} 元/月")
    print(f"    └─ 商贷部分：  {format_money(sd_monthly_ei)} 元/月")
    print(f"  利息总额：{format_money(total_interest_ei)} 元（{format_money(total_interest_ei / 10000)} 万元）")
    print(f"    ├─ 公积金利息：{format_money(gjj_interest_ei)} 元")
    print(f"    └─ 商贷利息：  {format_money(sd_interest_ei)} 元")
    print(f"  还款总额：{format_money(total_repay_ei)} 元（{format_money(total_repay_ei / 10000)} 万元）")

    # --- 等额本金 ---
    gjj_first_ep, gjj_last_ep, gjj_interest_ep = equal_principal(gjj_amount * 10000, gjj_rate, months)
    sd_first_ep, sd_last_ep, sd_interest_ep = equal_principal(sd_amount * 10000, sd_rate, months)
    total_first_ep = gjj_first_ep + sd_first_ep
    total_last_ep = gjj_last_ep + sd_last_ep
    total_interest_ep = gjj_interest_ep + sd_interest_ep
    total_repay_ep = total_loan * 10000 + total_interest_ep

    print()
    print("-" * 60)
    print("  【方案二】等额本金（每月本金固定，利息递减）")
    print("-" * 60)
    print(f"  首月还款：{format_money(total_first_ep)} 元")
    print(f"    ├─ 公积金部分：{format_money(gjj_first_ep)} 元")
    print(f"    └─ 商贷部分：  {format_money(sd_first_ep)} 元")
    print(f"  末月还款：{format_money(total_last_ep)} 元")
    print(f"    ├─ 公积金部分：{format_money(gjj_last_ep)} 元")
    print(f"    └─ 商贷部分：  {format_money(sd_last_ep)} 元")
    print(f"  利息总额：{format_money(total_interest_ep)} 元（{format_money(total_interest_ep / 10000)} 万元）")
    print(f"    ├─ 公积金利息：{format_money(gjj_interest_ep)} 元")
    print(f"    └─ 商贷利息：  {format_money(sd_interest_ep)} 元")
    print(f"  还款总额：{format_money(total_repay_ep)} 元（{format_money(total_repay_ep / 10000)} 万元）")

    # --- 对比 ---
    interest_diff = total_interest_ei - total_interest_ep
    print()
    print("-" * 60)
    print("  【两种方案对比】")
    print("-" * 60)
    print(f"  等额本息利息总额：{format_money(total_interest_ei / 10000)} 万元")
    print(f"  等额本金利息总额：{format_money(total_interest_ep / 10000)} 万元")
    print(f"  等额本金比等额本息少付利息：{format_money(interest_diff)} 元（{format_money(interest_diff / 10000)} 万元）")
    print("=" * 60)


if __name__ == "__main__":
    main()
