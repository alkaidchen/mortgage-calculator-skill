---
name: mortgage-calculator
description: >-
  计算房贷月供、利息总额，支持组合贷款（公积金+商贷）的等额本息和等额本金两种还款方式对比。
  Use when the user asks about mortgage calculation, home loan, monthly payment,
  房贷计算, 月供, 等额本息, 等额本金, 买房支出, or housing loan comparison.
---

# 房贷计算器

计算组合贷款（公积金 + 商贷）下的等额本息和等额本金还款方案，输出月供明细、利息总额及两种方案对比。

## 使用方式

运行脚本（纯 Python 标准库，无额外依赖）：

```bash
python scripts/mortgage_calculator.py <房子总价(万)> <首付款(万)> [可选参数]
```

**注意**：脚本位于本 Skill 目录下的 `scripts/mortgage_calculator.py`，执行时需使用绝对路径：

```bash
python ~/.cursor/skills/mortgage-calculator/scripts/mortgage_calculator.py <总价> <首付>
```

## 参数说明

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| `total_price` | float | 是 | - | 房子总价（万元） |
| `down_payment` | float | 是 | - | 首付款（万元） |
| `--years` | int | 否 | 30 | 还款年限 |
| `--gjj-amount` | float | 否 | 108 | 公积金贷款额度（万元） |
| `--gjj-rate` | float | 否 | 2.35 | 公积金年利率（%） |
| `--sd-rate` | float | 否 | 3.35 | 商贷年利率（%） |

## 使用示例

### 基本用法

房屋总价 300 万，首付 100 万，使用默认利率和年限：

```bash
python ~/.cursor/skills/mortgage-calculator/scripts/mortgage_calculator.py 300 100
```

### 自定义参数

房屋总价 500 万，首付 200 万，公积金贷款 120 万，还款 25 年：

```bash
python ~/.cursor/skills/mortgage-calculator/scripts/mortgage_calculator.py 500 200 \
  --years 25 --gjj-amount 120 --gjj-rate 2.35 --sd-rate 3.35
```

### 纯商贷（无公积金）

将公积金额度设为 0：

```bash
python ~/.cursor/skills/mortgage-calculator/scripts/mortgage_calculator.py 300 100 --gjj-amount 0
```

## 输出内容

脚本会输出以下信息：

1. **贷款概况** — 总价、首付、贷款拆分（公积金 / 商贷）、利率、年限
2. **等额本息方案** — 固定月供金额（含公积金和商贷明细）、利息总额、还款总额
3. **等额本金方案** — 首月和末月还款额（含明细）、利息总额、还款总额
4. **两种方案对比** — 利息差额

## 计算公式

### 等额本息

月供 = P × r × (1+r)^n / ((1+r)^n - 1)

- P = 贷款本金，r = 月利率，n = 总期数

### 等额本金

第 k 月还款 = P/n + (P - P×(k-1)/n) × r

- 每月本金固定为 P/n，利息逐月递减

## 注意事项

- 贷款总额 = 总价 - 首付，若公积金额度超过贷款总额，自动调整为贷款总额
- 金额单位：输入为**万元**，输出月供为**元**
- 利率为年利率百分比（如 2.35 表示 2.35%）
- 默认利率可能随政策调整，请根据实际情况通过参数指定
