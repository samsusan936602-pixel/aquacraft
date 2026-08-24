# AquaCraft — 交接文档 (Session 1+2 → Session 3)

> 生成时间: 2026-07-22
> 项目路径: `E:\web\web20`
> Git: 已初始化 (未 commit)

---

## 1. 项目概述

**AquaCraft** — Aquascaping & Aquarium Lifestyle 电商前端
- 定位: 水景工具 & 水族生活方式（非宠物用品）
- 公司: Colorado, USA
- Tagline: Bring Nature Into Your Space

---

## 2. 技术栈

| 层 | 技术 | 版本 |
|---|---|---|
| Framework | Next.js 14 (App Router) | 14.2.5 |
| Language | TypeScript | 5.5.3 |
| Styling | Tailwind CSS | 3.4.19 |
| Animation | Framer Motion | 11.3.8 |
| State | Zustand (persisted) | 4.5.4 |
| Icons | lucide-react | 0.408.0 |
| Utils | clsx + tailwind-merge | — |

**无后端** — 全部静态，Zustand persisted localStorage。API 层在 `src/lib/api/client.ts`，设 `staticMode = false` 可切换真实后端。

---

## 3. 设计系统

- **Colors**: Ocean `#0A3D62` (primary), Forest `#2D6A4F`, Aqua `#00B4D8` (accent), Dark `#012A36`, Cream `#F8F9FA` (bg)
- **Fonts**: Playfair Display (headings) + Inter (body)
- **Style**: Japanese aquarium + Western minimalist (ADA Nature Aquarium inspired)
- **Tailwind tokens**: `ocean`, `ocean-light`, `forest`, `aqua`, `aqua-glow`, `cream`, `bg-dark`, `text-primary/secondary/muted`, `border`

---

## 4. 当前状态

### Build: ✅ 通过 — 145 静态页面
### 产品: 140 个真实产品 (Shopify + Amazon)
### 图片: 243 张真实 JPG/PNG (230 JPG + 13 PNG)

### 页面清单 (17 路由)
| 路由 | 说明 |
|---|---|
| `/` | 首页: Hero + 分类入口 + AquaScaper Favorites + Process |
| `/shop` | 全部产品 (140) |
| `/shop/[slug]` | 产品详情 / 分类页 (SSG, 145 paths) |
| `/cart` | 购物车 |
| `/checkout` | 结账 |
| `/account` | 用户账户 |
| `/about` | 品牌故事 |
| `/contact` | 联系表单 |
| `/faq` | FAQ (10 条) |
| `/learn` | Blog 列表 |
| `/learn/beginner-guide` | Blog 文章 |
| `/learn/showcase` | Blog 文章 |
| `/learn/tutorials` | Blog 文章 |
| `/policies/returns` | 退货政策 (7 天) |
| `/policies/shipping` | 运费政策 |
| `/policies/privacy` | 隐私政策 (CCPA/GDPR) |
| `/policies/terms` | 服务条款 (Colorado 法律) |

### 组件清单 (16 个)
| 文件 | 说明 |
|---|---|
| `animations/FadeIn.tsx` | 滚动渐入 |
| `cart/CartDrawer.tsx` | 购物车抽屉 |
| `home/Hero.tsx` | 首页 Hero (水族缸背景图) |
| `home/CategoryGrid.tsx` | 5 分类入口 |
| `home/BuilderFavorites.tsx` | 推荐产品 |
| `home/ProcessSection.tsx` | 4 步流程 |
| `layout/Header.tsx` | 导航 (AquaCraft 品牌) |
| `layout/Footer.tsx` | 页脚 (暗色 + newsletter) |
| `product/ProductCard.tsx` | 产品卡片 |
| `product/ProductDetail.tsx` | 产品详情 |
| `ui/Badge.tsx` | 徽章 |
| `ui/Button.tsx` | 按钮 |
| `ui/FAQAccordion.tsx` | FAQ 手风琴 |
| `ui/Input.tsx` | 输入框 |
| `ui/PaymentIcons.tsx` | 支付图标 (Visa/MC/Amex/PayPal/Apple/Google) |
| `ui/Toaster.tsx` | Toast 通知 |

### Zustand Stores (4)
| 文件 | Persist name | 说明 |
|---|---|---|
| `store/cart.ts` | `aquacraft-cart` | 购物车 |
| `store/auth.ts` | `aquacraft-auth` | 认证 |
| `store/wishlist.ts` | `aquacraft-wishlist` | 收藏 |
| `store/toast.ts` | (无 persist) | Toast 通知 |

---

## 5. 产品数据

### 来源
- **buceplant.com** (Shopify): 88 个 — 水景工具、石头、沉木
- **amazon.com**: 39 个 — 收纳、喂食配件
- **aquariumcoop.com** (Shopify): 7 个 — 清洁工具
- **flipaquatics.com** (Shopify): 5 个 — 清洁工具
- **aquaticarts.com** (Shopify): 1 个

### 分类分布
| 分类 | slug | 数量 |
|---|---|---|
| Aquascaping Tools | `aquascaping-tools` | 30 |
| Aquarium Cleaning | `aquarium-cleaning` | 27 |
| Tank Decoration | `tank-decoration` | 30 |
| Tank Organization | `tank-organization` | 30 |
| Feeding Accessories | `feeding-accessories` | 23 |
| **合计** | | **140** |

### 数据质量
| 字段 | 质量 | 说明 |
|---|---|---|
| title | ✅ 全部真实 | 来自 Shopify/Amazon 商品标题 |
| price | ✅ 全部真实 | 来自 Shopify/Amazon 商品价格 |
| images | ✅ 全部真实 | 243 张 JPG/PNG, 从 Shopify CDN / Amazon CDN 下载 |
| description | ⚠️ 部分默认 | Shopify 有描述, Amazon 产品用标题填充 |
| features | ⚠️ 部分默认 | Shopify 从描述提取, Amazon 用默认值 |
| specs | ⚠️ 稀疏 | 仅 Source 和 Type, 需爬详情页补全 |
| rating | ❌ 全部 0 | Shopify API 不返回评分 |
| reviews | ❌ 全部 0 | 同上 |

### 数据文件
| 文件 | 说明 |
|---|---|
| `data/all_products.json` | 完整 140 产品数据 (最终版) |
| `data/shopify_products.json` | Shopify-only 数据 (中间版) |
| `data/amazon_products.json` | Amazon-only 数据 (中间版) |
| `src/lib/data/products.ts` | 生成的 TS 产品数据 (build 用) |

---

## 6. 爬虫工具

### 文件: `scraper/`

| 文件 | 说明 |
|---|---|
| **`scrape_full.py`** | **主爬虫** — Shopify (5 店) + Amazon 补缺 → `data/all_products.json` |
| **`gen_final_ts.py`** | **代码生成器** — 从 JSON 生成 `products.ts` |
| `scrape_shopify.py` | Shopify-only (legacy) |
| `scrape_amazon.py` | Amazon-only (legacy) |
| `test_*.py` | 测试脚本 |

### 关键配置
- **代理**: `http://127.0.0.1:7890` (系统代理, Python 必须显式设置 `proxies`)
- **输出**: `data/all_products.json`
- **图片目录**: `public/images/products/`

### 重新抓取
```bash
python scraper/scrape_full.py      # 抓取全部产品
python scraper/gen_final_ts.py     # 生成 products.ts
npx next build                     # 构建验证
```

---

## 7. 关键文件索引

```
E:\web\web20\
├── AGENTS.md                           # 项目说明 (已更新)
├── HANDOFF.md                          # 本文档
├── package.json
├── tailwind.config.ts                  # 海洋蓝绿配色
├── tsconfig.json
├── next.config.ts
│
├── data/
│   ├── all_products.json               # 140 产品完整数据
│   ├── shopify_products.json           # Shopify-only 中间数据
│   └── amazon_products.json            # Amazon-only 中间数据
│
├── scraper/
│   ├── scrape_full.py                  # 主爬虫 (Shopify + Amazon)
│   ├── gen_final_ts.py                 # products.ts 生成器
│   └── ...                             # 其他工具脚本
│
├── public/
│   └── images/
│       └── products/                   # 243 张真实图片 (230 JPG + 13 PNG)
│
└── src/
    ├── app/
    │   ├── layout.tsx                  # 根布局 (Playfair + Inter)
    │   ├── globals.css                 # 全局样式
    │   ├── page.tsx                    # 首页
    │   ├── shop/
    │   │   ├── page.tsx               # 全部产品
    │   │   └── [slug]/page.tsx        # 产品详情/分类
    │   ├── cart/page.tsx
    │   ├── checkout/page.tsx
    │   ├── account/page.tsx
    │   ├── about/page.tsx
    │   ├── contact/page.tsx
    │   ├── faq/page.tsx
    │   ├── learn/                      # Blog (3 篇)
    │   └── policies/                   # 政策页 (4 页)
    │
    ├── components/                     # 16 个 React 组件
    │   ├── animations/
    │   ├── cart/
    │   ├── home/
    │   ├── layout/
    │   ├── product/
    │   └── ui/
    │
    └── lib/
        ├── api/client.ts              # API 封装 (staticMode flag)
        ├── data/
        │   ├── products.ts            # 140 产品 (真实数据)
        │   └── categories.ts          # 5 分类
        ├── store/                     # Zustand (aquacraft-*)
        └── utils/                     # cn, format
```

---

## 8. 已知问题 & 待办

### 高优先级
1. **Rating/Reviews 全为 0** — 需爬 Shopify 详情页或接入第三方 review API
2. **Specs 稀疏** — 需爬详情页获取材质、尺寸等技术规格
3. **Features 部分默认** — Amazon 产品用 `["Aquarium safe", "Quality construction"]`
4. **Description 部分重复标题** — Amazon 产品 description = title
5. **`endpoints.ts` / `mock.ts` 未实现** — AGENTS.md 提及但文件不存在

### 中优先级
6. **`learn/` 页面** — 仍使用旧模板内容, 需写水族相关 blog
7. **`policies/` 页面** — 需检查是否已更新为 AquaCraft 品牌
8. **SEO metadata** — 仅 layout.tsx 有, 子页面无
9. **搜索功能** — Header 有搜索 UI 但无实际搜索逻辑
10. **产品筛选/排序** — Shop 页无筛选

### 低优先级
11. **测试** — 无测试文件
12. **CI/CD** — 无配置
13. **移动端优化** — 基本响应式但未细调

---

## 9. 环境信息

- **OS**: Windows (PowerShell 5.1)
- **Node.js**: `D:\Program Files\nodejs\`
- **Python**: 3.14.5, `C:\Python314\`
- **代理**: `http://127.0.0.1:7890` (系统代理, Python 需显式 `proxies`)
- **包管理**: npm

### 启动命令
```bash
npx next dev          # 开发服务器 (port 3000)
npx next build        # 生产构建
npx next start        # 生产服务器
python scraper/scrape_full.py    # 重新抓取产品
python scraper/gen_final_ts.py   # 生成 products.ts
```

---

## 10. Session 1+2 工作日志

1. ✅ 搭建 Next.js 14 项目骨架 (配置、依赖、Tailwind)
2. ✅ 实现设计系统 (海洋蓝绿配色、Playfair Display + Inter 字体)
3. ✅ 创建全部页面 (首页/Shop/产品/购物车/结账/账户/Blog/政策)
4. ✅ 实现 Zustand stores (cart, auth, wishlist, toast) — persisted `aquacraft-*`
5. ✅ 实现 16 个 React 组件 (Hero, CategoryGrid, ProductCard, Header, Footer 等)
6. ✅ Shopify 爬虫: 5 个水族店铺 (buceplant, aquariumcoop, flipaquatics, aquaticarts, aquaticmotiv)
7. ✅ Amazon 爬虫: 补充 tank-organization + feeding-accessories 分类
8. ✅ 140 个真实产品数据 (标题、价格、图片全部来自 Shopify/Amazon)
9. ✅ 243 张真实产品图片 (JPG/PNG, 从 CDN 下载)
10. ✅ 修复 ModelForge → AquaCraft 品牌迁移 (配色、字体、品牌名、导航、文案)
11. ✅ Store 名称从 `modelforge-*` 改为 `aquacraft-*`
12. ✅ Build 通过 — 145 静态页面

---

## 11. Session 3 建议方向

### 方向 A: 补全产品数据质量
- 爬 Shopify 产品详情页获取完整 description/features/specs
- 接入第三方 review API (如 Judge.me, Yotpo) 获取 rating/reviews
- 补全 Amazon 产品的 specs (材质、尺寸、重量)

### 方向 B: 前端功能完善
- 实现搜索功能 (目前 Header 有 UI 无逻辑)
- 添加产品筛选/排序 (分类页 + Shop 页)
- 添加 SEO metadata 到所有子页面
- 重写 `learn/` blog 页面为水族内容
- 实现用户登录/注册页面 (目前 account 页存在但无 login/register 子路由)

### 方向 C: 后端接入
- 实现 `src/lib/api/endpoints.ts` 和 `mock.ts`
- 搭建真实后端 API (Node.js/Express 或 Next.js API Routes)
- 对接支付系统 (Stripe)
- 实现真实订单流程

### 方向 D: 部署
- Vercel/Netlify 部署配置
- CI/CD pipeline
- 域名配置
- 性能优化 (图片优化、代码分割)
