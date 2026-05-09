#!/usr/bin/env python3
"""Noon 跨境定价计算器。

计算保本价、目标净利率售价、三国（AE/SA/EG）差异化定价。

用法：
  python calc.py --goods-cny 25 --weight-kg 1.0 --margin 0.30 --countries ae,sa,eg
  python calc.py --cost-aed 52 --commission 0.15 --margin 0.30
"""
import argparse

# ===== 常量 =====
CNY_TO_USD = 1 / 7.2
USD_TO_AED = 3.67
AED_TO_SAR = 1.02   # 近似（实际 AED→USD→SAR）
USD_TO_SAR = 3.75
USD_TO_EGP = 49.0   # 2025 年区间，实际查日汇率

# 头程报价（元/kg）— 阶梯
FREIGHT_TIERS_CNY_PER_KG = [
    (50, 46),
    (100, 40),
    (300, 37),
    (500, 33),
    (1000, 30),
]

# VAT
VAT = {'ae': 0.05, 'sa': 0.15, 'eg': 0.14}

# 默认变动成本拆分
DEFAULT_VARIABLE = {
    'commission': 0.15,
    'payment': 0.025,
    'returns': 0.05,
    'acos': 0.15,
    'fx_buffer': 0.015,
}


def freight_cny_per_kg(monthly_volume_kg: float) -> float:
    """按月发货量返回阶梯单价（元/kg）。"""
    for cap, rate in FREIGHT_TIERS_CNY_PER_KG:
        if monthly_volume_kg <= cap:
            return rate
    return FREIGHT_TIERS_CNY_PER_KG[-1][1]


def fixed_cost_aed(goods_cny: float, domestic_cny: float, weight_kg: float,
                   monthly_volume_kg: float = 50,
                   last_mile_aed: float = 12,
                   tariff_rate: float = 0.05,
                   clearance_usd: float = 0.5) -> dict:
    """计算单件固定成本（AED）。"""
    goods_usd = (goods_cny + domestic_cny) * CNY_TO_USD
    freight_usd = weight_kg * freight_cny_per_kg(monthly_volume_kg) * CNY_TO_USD
    cif_usd = goods_usd + freight_usd
    tariff_usd = cif_usd * tariff_rate
    fixed_usd = goods_usd + freight_usd + tariff_usd + clearance_usd
    fixed_aed = fixed_usd * USD_TO_AED + last_mile_aed
    return {
        'goods_usd': round(goods_usd, 2),
        'freight_usd': round(freight_usd, 2),
        'tariff_usd': round(tariff_usd, 2),
        'clearance_usd': round(clearance_usd, 2),
        'last_mile_aed': last_mile_aed,
        'total_aed': round(fixed_aed, 2),
        'total_usd': round(fixed_aed / USD_TO_AED, 2),
    }


def variable_pct(parts: dict = None) -> float:
    parts = parts or DEFAULT_VARIABLE
    return sum(parts.values())


def price_for_country(fixed_aed: float, country: str, margin: float,
                      var_parts: dict = None) -> dict:
    """求满足目标净利率的含税售价（本地币种）。

    含税价 P 满足：
      P × (1 - VAT) × (1 - 变动%)  - 固定 = P × 净利率
    解出：
      P = 固定 / [(1 - VAT) × (1 - 变动%) - 净利率]
    """
    var_parts = var_parts or DEFAULT_VARIABLE
    var = variable_pct(var_parts)
    vat = VAT[country]

    # 固定换算到本地币种
    if country == 'ae':
        fixed_local = fixed_aed
        symbol = 'AED'
    elif country == 'sa':
        fixed_local = fixed_aed / USD_TO_AED * USD_TO_SAR
        symbol = 'SAR'
    elif country == 'eg':
        fixed_local = fixed_aed / USD_TO_AED * USD_TO_EGP
        symbol = 'EGP'
    else:
        raise ValueError(f'unknown country: {country}')

    denom = (1 - vat) * (1 - var) - margin
    if denom <= 0:
        return {
            'country': country,
            'symbol': symbol,
            'price': None,
            'error': f'变动+VAT+净利率超过 100%（{(var+vat+margin)*100:.0f}%），不可解'
        }

    price = fixed_local / denom
    breakeven = fixed_local / ((1 - vat) * (1 - var))
    net_per_unit = price * (1 - vat) * (1 - var) - fixed_local
    return {
        'country': country,
        'symbol': symbol,
        'fixed_local': round(fixed_local, 2),
        'breakeven': round(breakeven, 2),
        'price': round(price, 2),
        'net_per_unit': round(net_per_unit, 2),
        'vat': vat,
        'variable': var,
        'margin': margin,
    }


def fmt_report(fixed: dict, results: list) -> str:
    out = []
    out.append('📊 Noon 跨境定价')
    out.append('')
    out.append('固定成本（每单）：')
    out.append(f'  货款+国内运费    ${fixed["goods_usd"]}')
    out.append(f'  跨境头程         ${fixed["freight_usd"]}')
    out.append(f'  关税             ${fixed["tariff_usd"]}')
    out.append(f'  清关             ${fixed["clearance_usd"]}')
    out.append(f'  末端配送         AED {fixed["last_mile_aed"]}')
    out.append(f'  ─────────────')
    out.append(f'  合计            AED {fixed["total_aed"]} (≈ ${fixed["total_usd"]})')
    out.append('')
    out.append(f'变动成本：{variable_pct()*100:.1f}% '
               f'(佣金 {DEFAULT_VARIABLE["commission"]*100:.0f}% + 支付 {DEFAULT_VARIABLE["payment"]*100:.1f}% + '
               f'退货 {DEFAULT_VARIABLE["returns"]*100:.0f}% + 推广 {DEFAULT_VARIABLE["acos"]*100:.0f}% + '
               f'汇率 {DEFAULT_VARIABLE["fx_buffer"]*100:.1f}%)')
    out.append('')
    out.append('保本价 & 目标售价：')
    for r in results:
        if r.get('error'):
            out.append(f'  {r["country"].upper()}  ❌ {r["error"]}')
            continue
        out.append(f'  {r["country"].upper()}  保本 {r["symbol"]} {r["breakeven"]}  '
                   f'→ 目标净利 {r["margin"]*100:.0f}% 售价 {r["symbol"]} {r["price"]}  '
                   f'(净到手 {r["symbol"]} {r["net_per_unit"]})')
    out.append('')
    out.append('⚠️ R5 提醒：以上为含 VAT 售价，结算时 AE/SA/EG 各扣 5%/15%/14%')
    out.append('⚠️ R18 提醒：Min 价至少设到保本价 × 1.05')
    return '\n'.join(out)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--goods-cny', type=float, help='货款 CNY')
    p.add_argument('--domestic-cny', type=float, default=0, help='国内段运费 CNY')
    p.add_argument('--weight-kg', type=float, help='净重 kg')
    p.add_argument('--cost-aed', type=float, help='直接传固定成本 AED（绕开计算）')
    p.add_argument('--monthly-volume-kg', type=float, default=50, help='月发货量（决定头程阶梯）')
    p.add_argument('--last-mile-aed', type=float, default=12)
    p.add_argument('--commission', type=float, default=0.15)
    p.add_argument('--acos', type=float, default=0.15)
    p.add_argument('--margin', type=float, default=0.30, help='目标净利率')
    p.add_argument('--countries', default='ae,sa', help='逗号分隔，ae/sa/eg')
    args = p.parse_args()

    if args.cost_aed:
        fixed = {
            'goods_usd': 0, 'freight_usd': 0, 'tariff_usd': 0,
            'clearance_usd': 0, 'last_mile_aed': 0,
            'total_aed': args.cost_aed,
            'total_usd': round(args.cost_aed / USD_TO_AED, 2),
        }
    else:
        if not (args.goods_cny and args.weight_kg):
            p.error('需要 --goods-cny 和 --weight-kg，或 --cost-aed')
        fixed = fixed_cost_aed(args.goods_cny, args.domestic_cny, args.weight_kg,
                               args.monthly_volume_kg, args.last_mile_aed)

    var_parts = {**DEFAULT_VARIABLE,
                 'commission': args.commission,
                 'acos': args.acos}

    results = [price_for_country(fixed['total_aed'], c.strip(), args.margin, var_parts)
               for c in args.countries.split(',')]

    print(fmt_report(fixed, results))


if __name__ == '__main__':
    main()
