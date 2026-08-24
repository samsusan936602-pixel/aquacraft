# Codex Session 3 — 启动提示词

将以下提示词粘贴到新的 Codex 对话框中：

---

我正在继续开发一个名为 AquaCraft 的水族造景电商网站前端项目。项目路径在 `E:\web\web20`。

## 项目背景

AquaCraft 是一个 Aquascaping & Aquarium Lifestyle 品牌站，定位为水景工具和水族生活方式（非宠物用品）。公司注册在美国科罗拉多州。项目使用 Next.js 14 (App Router) + TypeScript + Tailwind CSS + Framer Motion + Zustand 构建，目前是纯静态前端（无后端），但 API 层已预留 `staticMode` flag。

## 当前进度

项目已完成 Session 1+2，状态如下：
- ✅ Build 通过，145 个静态页面
- ✅ 140 个真实产品（来自 Shopify 5 个水族店铺 + Amazon）
- ✅ 243 张真实产品图片（JPG/PNG）
- ✅ 17 个页面路由全部完成
- ✅ 16 个 React 组件
- ✅ 4 个 Zustand stores (cart/auth/wishlist/toast)
- ✅ 海洋蓝绿配色系统 (#0A3D62 + #00B4D8 + #2D6A4F + #F8F9FA)
- ✅ Playfair Display + Inter 字体

## 关键文件

- `AGENTS.md` — 项目完整说明
- `HANDOFF.md` — 交接文档（含工作日志、已知问题、建议方向）
- `src/lib/data/products.ts` — 140 个产品数据
- `src/lib/data/categories.ts` — 5 个分类
- `data/all_products.json` — 完整产品 JSON 存档
- `scraper/scrape_full.py` — 主爬虫（Shopify + Amazon）
- `scraper/gen_final_ts.py` — products.ts 生成器

## 环境信息

- OS: Windows, PowerShell 5.1
- 代理: `http://127.0.0.1:7890`（Python 爬虫需显式设置 `proxies`）
- Node.js: `D:\Program Files\nodejs\`
- Python: 3.14.5, `C:\Python314\`
- 启动: `npx next dev`（port 3000）

## 需要你做的工作

请先阅读 `AGENTS.md` 和 `HANDOFF.md` 了解完整项目状态，然后根据以下优先级开展工作：

### 高优先级
1. 补全产品数据质量 — 爬取 Shopify 产品详情页获取完整 description/features/specs
2. Rating/Reviews 全为 0 — 需爬详情页或接入第三方 review API
3. 实现搜索功能（Header 有 UI 无逻辑）
4. 添加产品筛选/排序（Shop 页 + 分类页）

### 中优先级
5. 重写 `learn/` blog 页面为水族相关内容
6. 添加 SEO metadata 到所有子页面
7. 实现用户登录/注册页面
8. 检查 `policies/` 页面是否已更新为 AquaCraft 品牌

### 注意事项
- 退换货政策是 **7 天**（不是 30 天）
- 支付方式图标用 SVG（Visa/MC/Amex/PayPal/Apple Pay/Google Pay）
- 所有产品数据必须是真实的，不要生成虚拟/占位产品
- 爬虫需通过代理 `http://127.0.0.1:7890` 访问外网
- 品牌名: AquaCraft，Tagline: Bring Nature Into Your Space
- 配色: Ocean #0A3D62 + Aqua #00B4D8 + Forest #2D6A4F + Cream #F8F9FA

请先阅读项目文件确认当前状态，然后告诉我你的实施计划。
