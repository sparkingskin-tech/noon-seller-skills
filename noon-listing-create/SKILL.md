---
name: noon-listing-create
description: 端到端创建 Noon Global / Direct Ship 跨境上架的三件套（NIS xlsx + global product CSV + global price CSV）。当用户要给 Noon 加新品、上架、做 Listing、生成 NIS、跑 Catalog QC 时使用。涵盖选品准入、图片处理、类目映射、标题/bullet 写作、定价、上传顺序、QC 雷区。
---

# Noon Global 跨境上架

跨境（NGS / Direct Ship）单品上架的端到端流程。每次新品照这个清单走。

## 0. 选品准入检查（先过这一步再开工）

| 项 | 标准 |
|---|---|
| 单件重量 | ≤ 2kg 优选；5kg 以内可走 NGS；> 5kg 走 FBN |
| 体积重 | 实重与体积重 (L×W×H/5000) 取大值 |
| 类目敏感 | 锂电、液体、磁、粉末、化妆品、保健品先确认是否能跨境 |
| 品牌授权 | 无授权 → Brand 必须填 `Generic`，**绝不蹭大牌** |

任何一项不过 → **暂停上架**，先解决合规。同步触发 `noon-risk-check` skill。

## 1. 资料采集 checklist

- [ ] 1688 / 阿里链接（供应链关联）
- [ ] 商品标题、规格、容量/尺寸、净重、外箱尺寸
- [ ] 起订量、批发价(¥) + 国内运费(¥)
- [ ] HS Code、原产国（一般 CN）
- [ ] 图片（主图 + 详情图，至少 7 张，1500×1500 起）
- [ ] 卖点提炼（文化/功能/场景，3-5 条）

## 2. 图片处理（关键）

⚠️ **1688 CDN（cbu01.alicdn.com）和 Drive `/view` URL Noon QC 抓不到，必须中转到 GitHub raw CDN。**

```bash
# a. 下载（防盗链需 referer + UA）
mkdir -p /Users/skin/Projects/Noon/Noon/import/<product>/images
curl -sL -A "Mozilla/5.0" -e "https://detail.1688.com/" \
     -o /Users/skin/Projects/Noon/Noon/import/<product>/images/01.jpg \
     "<1688-image-url>"

# b. push 到 GitHub raw CDN
cd /tmp && git clone git@github.com:sparkingskin-tech/noon-product-images.git
mkdir -p noon-product-images/<product>
cp /Users/skin/Projects/Noon/Noon/import/<product>/images/*.jpg noon-product-images/<product>/
cd noon-product-images && git add . && git commit -m "Add <product> images" && git push

# c. 直链格式（NIS xlsx 里填这个）
https://raw.githubusercontent.com/sparkingskin-tech/noon-product-images/main/<product>/01.jpg
```

## 3. 类目映射

打开 `/Users/skin/Projects/Noon/Noon/template/NIS-e+a.xlsx` → `Classification Directory` sheet，搜关键词找 Family / Product Type / Subtype。

常用类目快查（更全见 `references/category_map.md`）：

| 品类 | Family | Product Type | Subtype |
|---|---|---|---|
| 茶杯/咖啡杯 | Kitchen & Dining | Coffee & Tea | Tea Cup |
| 茶具套装 | Kitchen & Dining | Coffee & Tea | Tea Set / Coffee Set |
| 茶壶 | Kitchen & Dining | Coffee & Tea | Teapot |
| 香薰/无火香薰 | Home Decor | Home Fragrance | Reed Diffuser |

VAT 默认 `Std / Std / Std`（AE/SA/EG）。

## 4. 上架文件三件套

**直接复用脚手架**：复制 [assets/build_listing_template.py](assets/build_listing_template.py) 改字段重新生成。参考已上线实现：[Noon/import/jianzhan/build_listing.py](../../../Noon/import/jianzhan/build_listing.py)。

| 文件 | 模板 | 关键列 |
|---|---|---|
| `<sku>_NIS.xlsx` | `template/NIS-e+a.xlsx` | family / type / subtype / sku / brand / title EN+AR / desc EN+AR / 5×bullet EN+AR / WIB EN+AR / 7×image / VAT |
| `<sku>_global_product.csv` | `template/global product update.csv` | partner_sku / hs_code / actual_weight_kg / country_of_origin |
| `<sku>_price.csv` | `template/global price update template.csv` | partner_sku / country_code / **price_usd**（列名误导，值是本地币种） |

### 标题写作公式

```
[品类关键词] + [核心规格] + [材质工艺] + [文化/卖点] + [场景/受众] + [颜色]
```

例：
> Chinese Jianzhan Tenmoku **Tea Cups Set of 5**, Handcrafted Kiln-Transformed Ceramic Cups in **Five Elements Colours (Wu Xing)**, **Imperial Heritage Gongfu Tea Cup Gift Box** for **Chinese Tea, Espresso and Arabic Gahwa**, Multicolour

### 5 条 bullet 排序与写作规则

1. **核心差异点**（放第 1 位）— 让人 5 秒内看懂
2. 文化/血统（适用时）
3. 工艺/独特性
4. 材质/规格（带数据：120ml / 9.2cm / 1300℃）
5. 场景/礼品定位 + 装箱

写作规则：
- 全大写开头吸引眼球（如 `AUTHENTIC IMPERIAL HERITAGE — ...`）
- 数据带单位：120ml / 9.2cm / 1300℃ / 1.0kg
- 中东市场强调：Arabic Gahwa, majlis, Islamic gift, Ramadan, Eid, Hajj
- ⚠️ **避开 Noon QC 雷区**：禁用"最佳/世界第一/拍卖纪录××美元/100% 保证/治愈/疗效"等夸大或医疗宣传

完整写作 SOP 见 [references/title_bullet_sop.md](references/title_bullet_sop.md)。

### 阿拉伯语
- 必须 RTL 完整翻译（不要机翻凑数，AR 描述质量是 Noon 流量加权因子）
- 关键词同样保留：Arabic Gahwa = القهوة العربية، majlis = مجلس、Ramadan = رمضان

## 5. 定价 ⚠️

调用 `noon-pricing-calc` skill 算保本价 + 三国差异化售价。

⚠️ `price_usd` 列**实际填本地币种数字**：

| 国家 | country_code | 单位 |
|---|---|---|
| 阿联酋 | ae | AED |
| 沙特 | sa | SAR |
| 埃及 | eg | EGP |

VAT 差异化（同净收入下，AE 含税价应低于 SA）：AE 5%、SA 15%、EG 14%。

## 6. 上传顺序（严格按这个顺序）

⚠️ **顺序错了会被拒**：

1. 上 NIS xlsx → Catalog QC（24-48h）
2. QC 通过后传 global product CSV
3. 最后传 price CSV → 激活 listing

## 7. QC 失败常见原因

详见 [references/qc_pitfalls.md](references/qc_pitfalls.md)，TL;DR：
- 图片 URL 抓不到（1688 CDN / Drive `/view` 链接）→ 用 GitHub raw CDN
- 标题/描述夸大宣传或医疗宣传 → 改写
- 类目错配（如把茶杯放到 Glassware）→ 重查 Classification Directory
- AR 翻译用机翻 → 找母语 reviewer 过一遍

## 8. 上线后监测

- 第 1 周：search visibility / impression
- 第 2 周：转化率，根据点击调主图/标题
- 第 1 个月：退货率（陶瓷类目标 < 5%）
- White Friday / Ramadan 前批量补货

## 已沉淀的参考实现

| 产品 | 路径 |
|---|---|
| 五行建盏茶杯（单 SKU 礼盒，EN+AR） | [Noon/import/jianzhan/build_listing.py](../../../Noon/import/jianzhan/build_listing.py) |
| Raqia 香薰（多 SKU + 变体） | [Noon/import/Raqia_Reed_Diffuser_NIS.xlsx](../../../Noon/import/Raqia_Reed_Diffuser_NIS.xlsx) |

## 联动其他 skill

- 用户提到上架前 → 先跑 `noon-risk-check` 过一遍方案
- 算价前 → 调 `noon-pricing-calc`
- 政策细节查询 → 查 memory 里的 `reference_noon_seller_kb.md`
