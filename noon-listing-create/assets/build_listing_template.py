"""Build Noon Global import bundle for <PRODUCT>:
1. NIS xlsx (product creation, EN+AR)
2. Global product update CSV (HS code / weight / country of origin)
3. Global price update CSV (local currency per country, despite "price_usd" header)

复制到 /Users/skin/Projects/Noon/Noon/import/<product>/build_listing.py 后改字段。
参考已上线实现：/Users/skin/Projects/Noon/Noon/import/jianzhan/build_listing.py
"""
from openpyxl import load_workbook
import csv
from pathlib import Path

OUT_DIR = Path(__file__).parent
TEMPLATE = '/Users/skin/Projects/Noon/Noon/template/NIS-e+a.xlsx'

# ============ EDIT THESE ============
SKU = 'BRAND-CATEGORY-VARIANT-001'
BRAND = 'Generic'  # 无授权必须 Generic

# Cross-border attributes
HS_CODE = '69120000'        # 8 位 HS code
ACTUAL_WEIGHT_KG = 1.0      # 净重
COUNTRY_OF_ORIGIN = 'CN'

# Category mapping (查 Classification Directory)
FAMILY = 'Kitchen & Dining'
PRODUCT_TYPE = 'Coffee & Tea'
SUBTYPE = 'Tea Cup'

# VAT (default Std for AE/SA/EG)
VAT_AE = 'Std'
VAT_SA = 'Std'
VAT_EG = 'Std'

# Pricing: column header is "price_usd" but value MUST be local currency
PRICES = [
    # (country_code, local_price)
    ('ae', 229),   # AED
    ('sa', 259),   # SAR
    # ('eg', 3450),  # EGP
]

# Images: must be GitHub raw CDN, not 1688 CDN, not Drive /view
CDN_BASE = "https://raw.githubusercontent.com/sparkingskin-tech/noon-product-images/main/<product>"
IMAGES = [
    f"{CDN_BASE}/01.jpg",
    f"{CDN_BASE}/02.jpg",
    f"{CDN_BASE}/03.jpg",
    f"{CDN_BASE}/04.jpg",
    f"{CDN_BASE}/05.jpg",
    f"{CDN_BASE}/06.jpg",
    f"{CDN_BASE}/07.jpg",
]

TITLE_EN = "TODO: [品类] + [规格] + [材质工艺] + [文化卖点] + [场景受众] + [颜色]"
TITLE_AR = "TODO: 完整 RTL 翻译，不要机翻"

LONG_DESC_EN = "TODO: 300-600 字，3-5 段，故事开场 / 工艺 / 规格 / 场景与礼品定位"
LONG_DESC_AR = "TODO: 同步翻译"

# 5 条 bullet — 排序：核心差异点 / 文化血统 / 工艺独特性 / 材质规格 / 场景礼品
BULLETS_EN = [
    "TODO: BULLET 1 — 核心差异点（CAPS 开头）",
    "TODO: BULLET 2 — 文化/血统",
    "TODO: BULLET 3 — 工艺/独特性",
    "TODO: BULLET 4 — 材质/规格（带数据）",
    "TODO: BULLET 5 — 场景/礼品/装箱",
]
BULLETS_AR = ["TODO"] * 5

WIB_EN = "1 x [Product Name]"
WIB_AR = "١ × [اسم المنتج]"

# ============ BUILD ============

def build_nis():
    """Fill NIS xlsx template with product data."""
    wb = load_workbook(TEMPLATE)
    ws = wb['Listing Sheet']  # actual sheet name varies; verify before run

    # Map fields → cells (column letters depend on template version)
    # Inspect template once and lock down the mapping. Common columns:
    # A: SKU, B: Brand, C: Family, D: Product Type, E: Subtype
    # F: Title EN, G: Title AR
    # H: Description EN, I: Description AR
    # J-N: Bullet 1-5 EN, O-S: Bullet 1-5 AR
    # T: WIB EN, U: WIB AR
    # V-AB: Image 1-7
    # AC-AE: VAT AE/SA/EG
    # ⚠️ Don't trust this mapping blindly — open template and verify.

    out = OUT_DIR / f'{SKU}_NIS.xlsx'
    wb.save(out)
    print(f'✅ {out}')


def build_global_product():
    """Generate global product update CSV (HS / weight / origin)."""
    out = OUT_DIR / f'{SKU}_global_product.csv'
    with open(out, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['partner_sku', 'hs_code', 'actual_weight_kg', 'country_of_origin'])
        w.writerow([SKU, HS_CODE, ACTUAL_WEIGHT_KG, COUNTRY_OF_ORIGIN])
    print(f'✅ {out}')


def build_price():
    """Generate price update CSV. Header says price_usd but value is local currency."""
    out = OUT_DIR / f'{SKU}_price.csv'
    with open(out, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['partner_sku', 'country_code', 'price_usd'])
        for cc, p in PRICES:
            w.writerow([SKU, cc, p])
    print(f'✅ {out}')


if __name__ == '__main__':
    build_nis()
    build_global_product()
    build_price()
    print('\n📦 Upload order: NIS xlsx → wait for QC → global product CSV → price CSV')
