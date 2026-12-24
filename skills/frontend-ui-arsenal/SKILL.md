---
name: frontend-ui-arsenal
description: >-
  AI 前端与 UI 视觉升级军火库（7 大门类 75+ 顶级设计/组件/Shader/字体网站直连索引 + 大厂 DESIGN.md 规范拉取 +
  shadcn/MagicUI/Aceternity 源码提取 + SVGL 正版品牌图标检索 + 60FPS 零卡顿光影配方）。当用户要求美化网页、
  优化前端 UI 质感、去除 AI 模板廉价感（AI Slop）、寻找高大上的官网/落地页/Bento/微交互/背景着色器设计参考，
  或构建高颜值 Astro/React/Vue/HTML 界面时激活此 Skill。
---

# Frontend UI Arsenal — AI 前端审美与组件直连军火库

本 Skill 将全球 **7 大类 75+ 个顶级前端与 UI 设计资源站** 转化为 AI 智能体可直接调用的工作流与命令行接口，专治 AI 直出界面的“塑料模板感（Inter 字体 + 蓝紫渐变 + 粗灰边框 + 均分三栏白卡）”以及盲目堆特效导致的“核显掉帧卡顿”。

> **与本地其他 Skill 的黄金分工**：
> - **`ui-ux-pro-max`**：查本地 194 套行业配色、74 组字体配对与 141 条 UX 无障碍底线规则。
> - **`frontend-ui-arsenal`（本 Skill）**：**向外借力大厂实测 Token 与顶尖零件源码**——直拉 Stripe/Linear/Claude 等大厂 `DESIGN.md`、提取 Magic UI / Aceternity / Motion Primitives 组件源码、拉取 SVGL 官方精确矢量 Logo、套用 60FPS 零依赖高级光影配方。
> - **`humanizer-zh` / `humanizer` / `copywriting`**：需要改写页面文案、去 AI 翻译腔时调用。

---

## 一、快速命令行工具（零依赖 Python 脚本）

在终端运行内置脚本（将路径替换为本 `SKILL.md` 所在目录下的 `scripts/ui_arsenal.py`）：

```bash
# 1. 按痛点检索 7 大类 75+ 神级 UI 网站（支持关键词或 --category 1..7）
python "<skill-dir>/scripts/ui_arsenal.py" catalog "bento"
python "<skill-dir>/scripts/ui_arsenal.py" catalog --category 3

# 2. 实时拉取顶级大厂 DESIGN.md 设计系统规范（Stripe / Linear / Anthropic / Vercel / Raycast / Apple / Cursor 等）
python "<skill-dir>/scripts/ui_arsenal.py" design-md --list
python "<skill-dir>/scripts/ui_arsenal.py" design-md stripe
python "<skill-dir>/scripts/ui_arsenal.py" design-md linear --save "./DESIGN.reference.md"

# 3. 实时拉取高阶动效组件库真实源码（magicui / aceternity / motion-primitives / animate-ui / shadcn / coss）
#    即使项目是 Astro / Vue / 原生 HTML，也可拉出源码后零依赖移植其 CSS/SVG 动画结构！
python "<skill-dir>/scripts/ui_arsenal.py" component magicui --list
python "<skill-dir>/scripts/ui_arsenal.py" component magicui animated-beam
python "<skill-dir>/scripts/ui_arsenal.py" component aceternity 3d-card
python "<skill-dir>/scripts/ui_arsenal.py" component motion-primitives --list

# 4. 实时检索官方正版品牌/技术栈矢量 SVG Logo（严禁 AI 凭空手搓残次 SVG <path>！）
python "<skill-dir>/scripts/ui_arsenal.py" svgl "github" --raw

# 5. 输出跨框架 60FPS 零依赖高阶 CSS/SVG 配方（Stripe 阴影、晶莹浏览器壳、流光连线、毛玻璃顶栏等）
python "<skill-dir>/scripts/ui_arsenal.py" recipe --list
python "<skill-dir>/scripts/ui_arsenal.py" recipe browser-mockup
```

---

## 二、遇到具体 UI 痛点时，去哪借力？（7 大门类路由表）

完整 75+ 站点清单与端点见 [directory-7-categories.md](./references/directory-7-categories.md)：

| 当前 UI 痛点 | 首选参考门类与标杆站点 | AI 落地动作 |
| :--- | :--- | :--- |
| **整站显得土、灰框显脏、缺乏大厂统一秩序** | **门类 1：`DESIGN.md` 规范库**<br>`getdesign.md` · `VoltAgent/awesome-design-md` · `designmd.app` · `a1.gallery` | 若仓库已有 `DESIGN.md` 必先精读；若无，用 `design-md <brand>` 拉取相近调性大厂规范（浅色光影学 **Stripe**，人文书卷学 **Anthropic/Claude**，深色精密学 **Linear/Raycast**），建立 CSS 变量 |
| **截图/录屏“裸奔”、卡片呆板没交互锚点** | **门类 2：源码直拷组件库**<br>`21st.dev` · `magicui.design` · `ui.aceternity.com` · `cult-ui.com` · `motion-primitives.com` · `originui.com` · `coss.com/ui` | 用 `component` 子命令或 `recipe` 提取 **Browser Mockup（晶莹浏览器壳）**、**Animated Beam（流光连线）**、**立体快捷键帽 `<kbd>`** 或精致表单态 |
| **首屏背景太素，或渐变太像廉价 AI 紫** | **门类 3：着色器与轻量纹理**<br>`shaders.paper.design` · `unicorn.studio` · `bg.ibelick.com` · `fffuel.co` | 优先用 `bg.ibelick.com` 纯 CSS 点阵/径向微光或 `fffuel.co` 内联噪点 SVG；需水波/流体时用 0.5x 分辨率、30FPS 封顶、离屏休眠的轻量 WebGL 着色器 + CSS 极光静态降级 |
| **不知道首屏、Bento、导航栏、价格表怎么排** | **门类 4：区块专科画廊**<br>`unsection.com` · `supahero.io` · `bentogrids.com` · `navbar.gallery` · `godly.website` · `mobbin.com` · `refero.design` | 摒弃平铺直叙的“左三行字 + 右一张裸图”或均分三小卡；首屏右侧搭可交互立体舞台，特性区改 `12` 列非对称 **Bento Grid（7:5 + 4:4:4）** |
| **想并行探索多套版式或直接拖拽改本地代码** | **门类 5：AI 视觉画布**<br>`v0.app` · `aura.build` · `superdesign.dev` · `onlook.com` · `magicpath.ai` | 推荐用户搭配 `Onlook`（可视化微调本地 React）或 `Superdesign`（IDE 内多方案画布） |
| **字体单一寡淡、颜色刺眼、缺正版 Logo** | **门类 6：字体 / OKLCH / 图标**<br>`fontshare.com` · `uncut.wtf` · `oklch.com` · `radix-ui.com/colors` · `svgl.app` · `utopia.fyi` | 建立 **三体混排（点睛斜体衬线 + 主力干净无衬线 + 参数等宽体 `tabular-nums`）**；用 `svgl` 拉正版品牌 SVG；用统一描边图标库（严禁用 Emoji 当功能图标） |

---

## 三、执行铁律：既要高大上，又必须丝滑不卡顿（60FPS 门禁）

动手改代码前，按需阅读 [craft-recipes-60fps.md](./references/craft-recipes-60fps.md)，并严格遵守以下 **5 条硬红线**：

1. **尊重项目既有约束**：不擅自篡改用户已锁定的品牌主色、合规文案或零外链隐私架构（若项目禁止外部 CDN，所有字体 `.woff2`、SVG 与着色器必须 100% 本地自托管内联）。
2. **克制使用毛玻璃（`backdrop-filter`）**：全场只允许在 **窄小的顶部悬浮胶囊导航栏** 使用 `backdrop-filter: blur()`；大尺寸滚动卡片一律改用 **高不透明度微渐变亚克力色 + `inset 0 1px 0` 顶部折射高光 + 四层色温弥散阴影**，滚动零掉帧。
3. **拒绝主线程重绘动画**：禁止常驻 `@property` 旋转 `conic-gradient` 边框动画（改用 `padding-box + border-box` 静态对角光学水光边）；动画只动 `transform`、`opacity` 或轻量 SVG `stroke-dashoffset`。
4. **无障碍与静态降级完备**：所有 WebGL / CSS 动效必须支持 `prefers-reduced-motion: reduce` 与无 JS 完整可读渲染；正文对比度 $\ge 4.5:1$。
5. **实机多端视觉验收**：交付前用构建检查与无头浏览器（Playwright）验证 **桌面 1440px**、**暗黑模式** 与 **手机 360px 窄屏（确认 `document.documentElement.scrollWidth <= clientWidth` 零横向滚动条）**。
