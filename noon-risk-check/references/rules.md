# Noon 18 条风险完整条款

## 🔴 致命级

### R1. 假货 / 仿品
- **触发**：销售大牌（Apple/三星/Nike/Adidas/雅诗兰黛等）但无授权链；从 1688 或白牌工厂拿货冒充品牌；做 "平替"、"同源工厂"
- **后果**：最高罚款 AED 200,000，无需法院判决；永久封号 + 上报政府 + 法律追诉
- **修复**：明确货源授权链，保留完整 invoice；无授权品牌一律 `Generic`
- **KB**：[Brand Registration](https://support.noon.partners/portal/en/kb/articles/brand-registration)

### R2. 违禁品 / 未注册受限品
- **触发**：销售保健品、药品、化妆品（未注册）、电子烟、无线电设备、玩具、食品、宗教敏感物品、酒精、猪相关
- **后果**：下架 + 罚款 + 账号风险
- **修复**：先查禁售类目表；需 SFDA / MOHAP / TDRA 注册的品类必须先办证再上
- **KB**：搜 "Restricted Categories" / "SFDA"

### R3. 刷单 / 虚假交易 / 刷评
- **触发**：用户提到 "冲销量"、"起量技巧"、"自买自卖"、"补单"、"测评"
- **后果**：最低罚款 AED/SAR 200,000（埃及 EGP 1,600,000）+ 封号
- **修复**：Noon 反欺诈机制严格（设备指纹 + IP + 收货地址 + 支付聚类），绝对不要碰

### R4. 账号关停后历史负债追缴
- **触发**：用户提到 "不行就关店重开"、"换主体再来"
- **后果**：Noon 有权 set off 任何应付款抵扣历史欠款，法律追诉到原法人
- **修复**：历史罚款 + 退货负债无法一关了之；遇问题正面解决

## 🟡 重度级

### R5. VAT 没算进定价
- **触发**：算利润/定价/成本结构时只算 "成本+佣金+物流"，没提 VAT
- **后果**：KSA 15% / UAE 5% / EG 14% 从结算款里扣
- **修复**：定价公式预留 VAT；KSA 15% 直接吃 1/7 毛利
- **联动 skill**：`noon-pricing-calc`

### R6. FBN 长期滞销 → 仓储费吞利润
- **触发**：用户计划 "大批量备货测款"、"一次性囤 500 件"、"先铺量后做爆款"
- **后果**：月度仓储费按体积计，滞销 3 个月以上仓储费可能超过商品本身
- **修复**：小批量测款（50-100 件）；爆款再补货；滞销及时转 FBP 或清仓
- **KB**：[FBN Fees in UAE](https://support.noon.partners/portal/en/kb/articles/fulfilled-by-noon-fbn-fees-in-uae-11-3-2024)

### R7. FBP 取消率 / 拒单率超标
- **触发**：用户提到 "多平台同步库存"、"手动管理库存"、"一件代发"、"国内现货直发"
- **后果**：取消费 = 该品类佣金率（最高按 ASP 最高档算）；高拒单直接下架+停店
- **修复**：库存自动同步；国内直发预留物流时效 buffer；超卖立刻补货

### R8. 核心 KPI 踩线（无预警封号）
- **阈值**：
  - 缺陷率 > **1%**（差评、破损、描述不符）
  - 预履约取消率 > **2.5%**
  - 延迟发货率 > **4%**
  - 卖家评分 < **3.0**（硬门槛）
- **后果**：Noon 可无预警暂停或永久封号
- **修复**：每日监控 Account Health；异常立刻处理

### R9. FBN 退货超期罚款
- **触发**：FBN 退货流程、退货处理策略
- **后果**：超过 Noon 给的两个归还窗口，每 5 个工作日累加罚款，最高罚到商品 100% 全价
- **修复**：按时处理 Noon 退回的退货

### R10. 广告超支 / ROI 为负
- **触发**：用户提到 "大力投广告"、"PLA 冲排名"、"前期不计成本起量"
- **后果**：广告费会让账户变负余额 → 从后续销售抵扣 → 可能卡打款
- **修复**：先算 breakeven ACOS；广告预算不超过当期预计毛利的 50%

## 🟢 轻度级

### R11. 主体英文不一致
- **触发**：入驻材料、修改法人、绑新收款
- **修复**：营业执照英文 + 护照英文 + 收款账户名英文，**大小写完全一致**

### R12. 万里汇 AVL 授权书没申请
- **触发**：选择万里汇收款
- **修复**：万里汇后台提交申请 AVL 授权书，提前办

### R13. Sales Promise 违反
- **触发**：修改配送时效、缺货、延迟发货
- **后果**：违反 Noon Sales Promise，KPI 受损
- **修复**：所有承诺必须兑现

### R14. 月营收超 SAR 375,000 未注册 VAT
- **触发**：沙特月销售额接近 SAR 31,250/月（约 ¥6 万）
- **后果**：ZATCA 强制 VAT 注册门槛，未注册被罚
- **修复**：接近门槛前切换 "自有 VAT 入驻" 模式

### R15. Global 模式定价没预留平台费用
- **触发**：用 Noon Global（一件代发）模式定价
- **后果**：Global 模式只显示结算价，没拆分佣金和履约，容易低估
- **修复**：Global 定价预留 20-30% 平台费用空间

## 🟡 自动加入类

### R16. Supermall 默认加入 + 库存物理调拨
- **触发**：入驻 Noon / 首次使用 FBN / 库存分布 / 45-90 分钟速达
- **机制**：
  - 所有卖家默认自动加入 Supermall
  - Noon 把 FBN 库存物理调拨到 Mini Warehouse（更靠近客户）
  - Seller Lab 设的所有价格和促销自动同步到 Supermall
  - 假货罚款有单独条款
- **后果**：库存分散、价格策略被强制应用、退出需公司抬头函件 + 7 工作日 notice
- **修复**：入驻第一件事去 Seller Lab → Supermall Catalog Management 核对；不想做速达的 SKU 主动 delist
- **KB**：[Supermall Model Policy](https://support.noon.partners/portal/en/kb/articles/supermall-model-policy)

### R17. Funded Deal 无主动退出机制
- **触发**：促销策略 / Noon 突然给商品降价 / BuyBox / 品牌分销
- **机制**：
  - Noon 单方面识别 "定价机会" 把 SKU 纳入 Funded Deal
  - Noon 补贴差价（卖家拿原价），但官方文档没写退出方法
  - 只能联系 AM 或 Seller Support
- **后果**：品牌 SKU 可能违反 RRP 协议；销量暴涨履约跟不上 → 触发 R6/R7/R8；用户低价心智
- **修复**：
  - 品牌分销合同提前写豁免条款
  - 被纳入 SKU 优先 FBN 仓
  - 安全库存拉高 1.5 倍
  - 定期联系 AM 确认 SKU 是否在池里
- **KB**：[Noon-Funded Deal Program](https://support.noon.partners/portal/en/kb/articles/noon-funded-deal-program-how-it-works)

### R18. Price Engine 和 Supermall 价格联动
- **触发**：同时开启 Price Engine 和 Supermall / 自动调价 / 多渠道价格策略
- **机制**：
  - Supermall 政策："All prices and deals set by sellers in Seller Lab will automatically apply to Supermall"
  - Price Engine 调价 → 同步到 Supermall
  - Funded Deal 降低展示价 → Price Engine 误判为被对手压价 → 触发 Min 价
  - 三系统叠加可能跌穿保本线
- **修复**：
  - 被 Funded Deal 的 SKU 临时关 Price Engine
  - Min 价按最苛刻场景设（含所有补贴叠加）
  - 每周检查 Statements
  - 多渠道有统一 "Min 保本价" 基线
