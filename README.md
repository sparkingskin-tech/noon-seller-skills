# noon-seller-skills

Claude Code / Claude Agent SDK skills for **Noon.com** sellers — Middle East e-commerce (UAE / Saudi Arabia / Egypt).

Three project-scoped skills sharpened on real cross-border listing work:

| Skill | What it does |
|---|---|
| **`noon-listing-create`** | End-to-end Noon Global / Direct Ship listing pipeline — generates the NIS xlsx + global product CSV + global price CSV, with category map, title/bullet SOP, QC pitfall checklist, and a ready-to-edit Python scaffold. |
| **`noon-risk-check`** | Proactive review of seller operations against 18 known pitfalls (R1–R18) — counterfeit risk, restricted categories, fake orders, KPI thresholds, FBN storage fees, Funded Deal opt-out, Supermall auto-enrolment, Price Engine min-price collisions, etc. Cites concrete fines (AED 200,000 ceiling) and KB links. |
| **`noon-pricing-calc`** | Cross-border landed-cost & target-margin pricing calculator — fixed costs (goods + freight tier + tariff + clearance + last mile), 39% variable cost stack, three-country VAT differential (AE 5% / SA 15% / EG 14%), break-even and margin-target prices. Includes a tested Python CLI. |

## Why these exist

Cross-border selling on Noon has a lot of non-obvious traps: image URLs from 1688 CDN are blocked by Catalog QC, the `price_usd` column actually wants local currency, Supermall auto-enrolls every seller and physically relocates FBN inventory, Funded Deal has no documented opt-out path, and the Price Engine can punch through your minimum price when stacked with Funded Deal subsidies.

These skills encode that knowledge so Claude can apply it consistently — no more re-deriving the cost structure or forgetting R16 every time you onboard a new SKU.

## Install

### As a project-scoped skill (recommended)

```bash
cd <your-noon-project>
mkdir -p .claude/skills
git clone https://github.com/sparkingskin-tech/noon-seller-skills.git /tmp/noon-skills
cp -r /tmp/noon-skills/noon-* .claude/skills/
```

Skills load automatically when Claude Code sees `.claude/skills/<name>/SKILL.md`.

### As user-level skills (available everywhere)

```bash
git clone https://github.com/sparkingskin-tech/noon-seller-skills.git /tmp/noon-skills
cp -r /tmp/noon-skills/noon-* ~/.claude/skills/
```

## Usage

The skills are described to Claude via their YAML frontmatter and trigger automatically on relevant keywords (上架、定价、囤货、广告、Supermall、Funded Deal …). You can also invoke them explicitly:

```
/noon-listing-create
/noon-risk-check
/noon-pricing-calc
```

### `noon-pricing-calc` quick demo

```bash
python noon-pricing-calc/assets/calc.py \
  --goods-cny 25 --weight-kg 1.0 --margin 0.30 --countries ae,sa,eg
```

```
📊 Noon 跨境定价

固定成本（每单）：
  货款+国内运费    $3.47
  跨境头程         $6.39
  关税             $0.49
  清关             $0.5
  末端配送         AED 12
  ─────────────
  合计            AED 51.83

变动成本：39.0% (佣金 15% + 支付 2.5% + 退货 5% + 推广 15% + 汇率 1.5%)

保本价 & 目标售价：
  AE  保本 AED 89.44   → 目标净利 30% 售价 AED 185.44   (净到手 AED 55.63)
  SA  保本 SAR 102.14  → 目标净利 30% 售价 SAR 242.38   (净到手 SAR 72.71)
  EG  保本 EGP 1319.12 → 目标净利 30% 售价 EGP 3081.07  (净到手 EGP 924.32)

⚠️ R5 提醒：以上为含 VAT 售价，结算时 AE/SA/EG 各扣 5%/15%/14%
⚠️ R18 提醒：Min 价至少设到保本价 × 1.05
```

## Skill structure

Each skill follows the standard Claude Code layout:

```
noon-listing-create/
├── SKILL.md                           # frontmatter + main instructions
├── references/                        # detail loaded on demand
│   ├── category_map.md
│   ├── title_bullet_sop.md
│   └── qc_pitfalls.md
└── assets/
    └── build_listing_template.py      # copy & edit per product
```

## Caveats

- **Numbers are reference, not guarantees.** Noon fees, VAT rates, and KPI thresholds change. The 39% variable cost stack and the 1kg-tableware AED 200-280 price band are anchored to early-2026 conditions. Verify against current Noon Seller Lab and the official KB before pricing decisions.
- **Region-locked.** Built for AE / SA / EG. Bahrain / Kuwait listings need separate calibration.
- **Brand authorization is non-negotiable.** No skill replaces an authorization chain. R1 (counterfeit) carries an AED 200,000 ceiling and permanent ban — the skill warns, you decide.
- **Catalog template column mapping** in `build_listing_template.py` is a starting point. Open `template/NIS-e+a.xlsx` and verify column letters before running — Noon updates the template periodically.

## License

MIT. Use it, fork it, improve it. PRs welcome — especially:
- Updated Noon fee structures
- Additional category mappings
- Better Arabic localization patterns
- Skills for the bits I didn't cover (image pipeline, bulk update, KB search)

## Related

- [Noon Seller Help Center](https://support.noon.partners/portal/en/kb/seller-help-center)
- [Claude Code skills documentation](https://docs.claude.com/claude-code/skills)
