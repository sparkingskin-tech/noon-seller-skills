# Noon Catalog QC 常见拒绝原因

## 1. 图片相关

| 现象 | 原因 | 修复 |
|---|---|---|
| Image URL not accessible | 1688 CDN（cbu01.alicdn.com）防盗链 | 转 GitHub raw CDN |
| Image URL not accessible | Drive `/view` URL 偶发拒 | 同上 |
| Image too small | < 1000×1000 | 重新出图，1500×1500 起 |
| Watermark detected | 图上有水印 | PS 去水印或重新拍 |
| Multiple products in main image | 主图带配件未声明 | 主图只放主体 |

## 2. 标题/描述相关

| 现象 | 原因 | 修复 |
|---|---|---|
| Misleading claims | "Best / #1 / World's First" | 改写为可证实的描述 |
| Medical claims | "Heals / Cures / Therapeutic" | 改为通用功能描述 |
| Brand misuse | 蹭大牌名（"Like Apple"） | 完全去掉品牌名 |
| Promotional content in title | 标题里有 "Sale / Offer / Free" | 移到价格端 |
| AR machine translation | 阿语机翻明显 | 母语 reviewer 重写 |

## 3. 类目相关

| 现象 | 原因 | 修复 |
|---|---|---|
| Wrong category | Family / Type / Subtype 错配 | 重查 Classification Directory |
| Restricted category | 化妆品/保健品/食品未注册 | 先办 SFDA / MOHAP / TDRA |
| Sensitive content | 宗教敏感、酒精、猪相关 | 撤下，中东禁售 |

## 4. 跨境合规相关

| 现象 | 原因 | 修复 |
|---|---|---|
| HS Code missing | global product CSV 没填 hs_code | 补 8 位 HS |
| Weight mismatch | actual_weight_kg 和 NIS 包装重量不一致 | 统一以实际净重为准 |
| Country of origin missing | 没填 country_of_origin | 一般填 CN |

## 5. 价格相关

| 现象 | 原因 | 修复 |
|---|---|---|
| Price below floor | 低于 Noon 设的品类 floor | 提价或申请 floor 调整 |
| Price unit confusion | 以为 price_usd 真填美元 | 改填本地币种数字（AED/SAR/EGP）|

## 6. 应对策略

- **第一次提交**：所有字段宽松点，先看 QC 反馈再优化
- **被拒后**：72h 内修改重提，否则需要重新进队
- **反复被拒**：联系 Account Manager 走人工 review

## 7. 申诉路径

1. Catalog Tool → 看 QC 拒绝详情
2. 改完 → Resubmit
3. 仍被拒 → seller@noon.com 邮件 + SKU + 附图 + 申诉说明
4. AM 渠道：直接联系对接 AM
