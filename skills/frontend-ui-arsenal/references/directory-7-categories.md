# AI 前端与 UI 优化神级网站全景图鉴（7 大门类 · 75+ 核心站点）

本手册按 **AI 编程智能体（Antigravity / Claude Code / Cursor / Codex）的实际调用方式** 分类整理。不仅列出人类设计师必逛的灵感源，更标注了 **AI 可直接抓取的机器可读端点（`DESIGN.md`、`llms.txt`、`registry-item.json`、公开 API 与 MCP Server）**。

---

## 一、AI 原生设计规范与机器可读上下文（动笔前先立审美规矩）

> **解决痛点**：防止 AI 默认退化到“Inter 字体 + 蓝紫渐变 + 均分三栏圆角白卡”的廉价模板感（AI Slop）。

| 站点 / 仓库 | 网址 / 端点 | 核心特色 | AI 直接调用姿势 |
| :--- | :--- | :--- | :--- |
| **Awesome DESIGN.md** | `https://github.com/VoltAgent/awesome-design-md`<br>`https://getdesign.md` | 收录 Stripe、Linear、Claude、Vercel、Raycast、Apple、Notion、Cursor、Supabase 等大厂完整 `DESIGN.md` 设计令牌与排版哲学 | 运行本 Skill 脚本 `python scripts/ui_arsenal.py design-md <brand>` 直拉原文，或执行 `npx getdesign@latest add <slug>` 落盘到项目根目录 |
| **DesignMD 提取器** | `https://designmd.app`<br>`https://designmd.me` | 输入任意线上网站 URL，自动逆向抓取其色板、字阶、圆角、阴影与间距，生成标准 `DESIGN.md` | 用户指定参考竞品网址时，提取为项目根目录 `DESIGN.md`，让 AI 严格对齐 Token 写代码 |
| **Google Stitch** | `https://stitch.withgoogle.com` | Google Labs 推出的 AI 多屏界面生成与 `DESIGN.md` 规范发源工具，支持从提示词或 URL 生成整套设计系统 | 支持导出 `DESIGN.md` 与设计 Token，并可通过 MCP 桥接到本地开发环境 |
| **A1 Gallery** | `https://www.a1.gallery` | 严选高审美现代网页画廊，自带针对 AI Agent 优化的实测布局与视觉拆解 | 接入 **A1 Gallery MCP** 后，AI 可直接检索真实上线网站的实测字号、留白与版式结构 |
| **UI 库 `llms.txt` 矩阵** | 见右侧常用直连清单 | 专为大模型准备的纯 Markdown 官方文档索引，零 HTML 噪音，彻底杜绝 AI 编造过期 Props | 直接抓取：<br>• `https://ui.shadcn.com/llms.txt`<br>• `https://magicui.design/llms.txt`<br>• `https://coss.com/ui/llms.txt`<br>• `https://ui.nuxt.com/llms.txt`<br>• `https://www.heroui.com/llms.txt`<br>• `https://ark-ui.com/llms.txt`<br>• `https://bits-ui.com/llms.txt` |

---

## 二、源码直拷型高阶组件与微交互注册表（shadcn Registry 生态）

> **解决痛点**：传统黑盒 npm 组件库难以被 AI 深度定制；而 **源码直拷（Copy-Paste / Registry JSON）** 库把完整 Tailwind + HTML/JSX + CSS 动画源码暴露出来。**即使项目用的是 Astro、Vue、Svelte 或原生 HTML，AI 也能拉取其 JSON 源码，将核心 CSS 光影与 SVG 结构零依赖移植过去。**

### 2.1 基础原语与高精表单基座
| 站点 | 网址 | 杀手锏场景 | AI 获取方式 |
| :--- | :--- | :--- | :--- |
| **shadcn/ui (& AI Elements)** | `https://ui.shadcn.com` | AI 写前端的绝对事实标准；官方新增 **AI Elements**（流式对话气泡、思维链折叠、工具调用卡片、终端块） | `npx shadcn@latest mcp` 或读取 `ui.shadcn.com/llms.txt` |
| **Coss UI** | `https://coss.com/ui` | Cal.com 团队出品，基于 **Base UI** 无头原语 + Tailwind，无障碍与暗黑细节极佳 | 读取 `https://coss.com/ui/llms.txt` 或通过 shadcn CLI 安装 |
| **Origin UI** | `https://originui.com` | 几百种极度精致的输入框、选择器、校验态、按钮变体，专治后台与表单“简陋感” | 支持 shadcn registry JSON 与直接拷贝 Tailwind 类名 |
| **Base UI / Radix / Ark UI** | `https://base-ui.com`<br>`https://www.radix-ui.com`<br>`https://ark-ui.com` | 零样式无头交互原语（键盘导航、焦点陷阱、ARIA 状态全包），让 AI 只专心写视觉层 | 复杂弹窗、下拉菜单、标签页必选做底层行为保障 |

### 2.2 官网落地页高光零件与特效四巨头
| 站点 | 网址 | 王牌视觉零件 | AI 获取方式 |
| :--- | :--- | :--- | :--- |
| **21st.dev** | `https://21st.dev` | 全球最大 AI 前端组件社区市场，聚合数千个带实机悬浮预览的 Hero、Bento、价格卡、着色器包装组件 | `npx -y @21st-dev/cli@latest setup` 一键配置 **21st MCP**，在对话中直接搜组件与品牌 SVG |
| **Magic UI** | `https://magicui.design` | SaaS 营销页特效标杆：`Bento Grid`、`Animated Beam`（流光连线）、`Border Beam`（流光描边）、`Safari/iPhone Mockup`、`Marquee` | 本 Skill 脚本可直拉源码：`python scripts/ui_arsenal.py component magicui animated-beam`（端点 `https://magicui.design/r/<name>.json`） |
| **Aceternity UI** | `https://ui.aceternity.com` | 强视觉冲击力：`3D Card Effect`、`Spotlight`（聚光灯）、`Aurora Background`、`Macbook Scroll`、` Lamp Effect` | 支持 shadcn CLI `@aceternity` 命名空间或提取其 CSS 渐变与透视矩阵 |
| **Cult UI** | `https://www.cult-ui.com` | 极具设计工程品味：Apple 硬件外壳、棱纹毛玻璃（Fluted Glass）、动态岛（Dynamic Island）、AI SDK 积木 | MIT 开源，支持 shadcn CLI 直接拉取源码 |

### 2.3 物理丝滑动效与先锋微交互
| 站点 | 网址 | 王牌视觉零件 | 适用调性 |
| :--- | :--- | :--- | :--- |
| **Motion Primitives** | `https://motion-primitives.com` | 不喧宾夺主的微交互原语：平滑滑动 Tab 指示器、展开卡片、磁吸按钮、渐进模糊（Progressive Blur），原生尊重 `prefers-reduced-motion` | 追求 Apple / Linear 级克制、顺滑品质感的产品界面首选 |
| **Animate UI** | `https://animate-ui.com` | 与 Radix / Base UI / React Aria 无缝兼容的流体动效替换件 | 在不改原有 API 的前提下给常规控件注入物理弹性 |
| **React Bits** | `https://reactbits.dev` | 炫酷文字入场动效（SplitText / BlurText / ShinyText）+ 在线可调参的 **Background Studio** | 独立工作室、创意产品首屏大标题与动态底纹 |
| **Fancy Components** | `https://www.fancycomponents.dev` | Daniel Petho 创作的灵动创意排版、趣味视差悬浮与交互实验零件 | 作品集、设计工具、需要打破沉闷感的品牌站 |
| **Skiper UI** | `https://skiper-ui.com` | 罕见的高定画报级组件：图像揭示遮罩、创意滚轴画廊、精致悬浮预览卡 | 追求不撞脸的先锋官网与视觉叙事页 |
| **Smooth UI** | `https://smoothui.dev` | 黄油般顺滑的状态切换卡片、AI 输入框与微动效积木（`@smoothui` registry） | 现代轻量 Web App 与 AI 工具界面 |

### 2.4 重型业务组件、AI 界面与高颜值图表
| 站点 | 网址 | 专攻领域 |
| :--- | :--- | :--- |
| **Kibo UI** (`https://www.kibo-ui.com`) | 甘特图、看板拖拽（Kanban）、富文本编辑器、树形文件浏览器、高级筛选表等重型 SaaS 状态组件 |
| **Kokonut UI** (`https://kokonutui.com`) | 专为 LLM / Agent 应用打造的输入框、模型切换器、侧边栏与现代 SaaS 卡片 |
| **Evil Charts** (`https://evilcharts.com`) | 基于 Recharts + Tailwind + shadcn 的高颜值带微动效图表库，直接复制即用 |
| **Tremor** (`https://www.tremor.so`) | 财务面板、监控大盘、数据密集型后台的清爽图表与 KPI 卡片标准库 |
| **Uiverse** (`https://uiverse.io`) | 全球最大纯 HTML + CSS / Tailwind 社区零件库（按钮、开关、Loader、微卡片），**零 JS 框架依赖** |
| **Shadcn 生态总目录** | `https://ui.shadcn.com/docs/directory` · `https://www.shadcn.io` · `https://allshadcn.com` · `https://shadcndeck.com` |

---

## 三、光影着色器（Shaders）、噪点纹理与轻量背景生成器

> **性能铁律**：背景特效一旦写重就会让核显笔记本掉帧发烫！引用以下工具时，务必遵守 `references/craft-recipes-60fps.md` 中的降采样（`0.5x` 分辨率）、离屏休眠（`IntersectionObserver`）与静态极光降级规范。

| 站点 | 网址 | 核心能力 | 性能与合规建议 |
| :--- | :--- | :--- | :--- |
| **Paper Shaders** | `https://shaders.paper.design` | `@paper-design/shaders` 零依赖极轻量 WebGL 片段着色器：阳光水波焦散（Water）、流体网格渐变（MeshGradient）、胶片噪点（Grain） | 源码极其干净，适合提炼成 60 行以内原生 WebGL `<canvas>` 内联组件，零外部 CDN |
| **Unicorn Studio** | `https://www.unicorn.studio` | 网页端可视化 WebGL 光影、流体折射、鼠标涟漪与 2.5D 视差图层工作台 | 适合作为光影层次参考；对零外链要求的站点，建议复刻其着色器思路到本地而非外挂重型 SDK |
| **ShaderGradient** | `https://www.shadergradient.co` | 丝绸/液态金属质感的 3D 动态网格渐变（支持 React 与 Figma） | 视觉饱满，注意限制帧率（30 FPS 足够流畅）并只用于首屏局部 |
| **ibelick 背景库** | `https://bg.ibelick.com`<br>`https://ui.ibelick.com` | **零 JS 纯 CSS/Tailwind** 点阵网格、暗黑径向辉光、微光边框代码片段，一键复制 | **性能开销几乎为零（60fps 满帧）**，性价比最高的背景升级神器！ |
| **fffuel** | `https://fffuel.co` | 50+ 款免费在线矢量 SVG 生成器：流体海浪、等高线、颗粒噪点（`nnnoise`）、渐变光斑（`bbblurry`）、几何网格 | 导出纯静态内联 SVG / Base64 噪点，体积仅几 KB，永不卡顿 |
| **Haikei / PatternCraft** | `https://haikei.app`<br>`https://patterncraft.fun` | 有机波浪分割线、层叠山脉/海潮 SVG 与无缝平铺背景纹理片段 | 替代生硬的水平直线分割（Section Divider） |

---

## 四、“按区块拆解”的真实网页与产品灵感画廊

> **用法精髓**：不要漫无目的地看整站大图！卡在哪个局部，就去对应的“专科画廊”查真实成熟范式。

### 4.1 区块专科画廊（写营销页/官网必查）
* **Unsection** (`https://www.unsection.com`)：**按网页区块分类检索**（Hero 首屏、Bento 特性区、Pricing 价格表、Testimonials 口碑墙、FAQ、CTA、Footer），哪里薄弱查哪里。
* **Supahero** (`https://www.supahero.io`)：只收录全球顶尖科技公司的 **首屏（Above-the-Fold）**，专研主标题字号张力、副标题宽度、双按钮主次层级与右侧交互舞台构图。
* **BentoGrids** (`https://bentogrids.com`)：全球最全 **不对称便当盒网格** 展馆（Apple / Linear / Raycast 风格），研究 `12` 列网格中 `7:5`、`8:4`、`4:4:4` 卡片如何搭配微缩 UI 示意。
* **Navbar Gallery** (`https://www.navbar.gallery`)：专收顶部导航栏（悬浮毛玻璃胶囊栏、Mega Menu 多列展开、移动端抽屉菜单、顶部公告条）。
* **Footer.design** (`https://www.footer.design`)：专收高质感页脚排版（巨型水印字底栏、深色收尾区、多列合规链接架构）。
* **Component.gallery** (`https://component.gallery`)：横向对比 Uber、GitHub Primer、Atlassian、 Shopify Polaris、Apple 等几十套顶级大厂设计系统如何命名和实现同一个基础组件（如 Accordion、Badge、Tabs、Toast）。

### 4.2 殿堂级整站美学与真实产品流程库
* **Godly** (`https://godly.website`)：全球前沿交互、排版张力与微动效天花板展馆（想打破平庸、找“哇塞感”必看）。
* **SaaSpo** (`https://saaspo.com`) & **Lapa Ninja** (`https://www.lapa.ninja`) & **Land-book** (`https://land-book.com`)：高转化率 SaaS 官网与独立工具落地页精选库。
* **Dark Mode Design** (`https://www.darkmodedesign.com`)：专收极致暗色模式网站——学习如何不用纯黑 `#000` 和黑阴影，而是靠微蓝/微灰表面阶梯与 `1px` 顶部内高光做出深邃通透感。
* **Minimal Gallery** (`https://minimal.gallery`)：瑞士网格、克制留白与人文杂志感网页典范。
* **Mobbin** (`https://mobbin.com`)：全球第一的 **真实上架 App & Web 用户流程截屏库**（Onboarding 引导、支付结账、空状态、设置中心）。
* **Refero** (`https://refero.design`) & **Page Flows** (`https://pageflows.com`)：专攻桌面 Web 应用深层功能页（仪表盘、筛选器、定价弹窗、404 页）。
* **国内本土审美与 AI 协同生态**：**MasterGo AI** (`https://mastergo.com`)、**Pixso / 即时设计** (`https://pixso.cn` / `https://js.design`)、**花瓣网** (`https://huaban.com`)——做面向国内大众用户的电商、小程序或本土 B 端规范时参考更接地气。

---

## 五、AI 视觉画布、双向源码编辑与原型工作台（2025–2026 新物种）

| 工具 | 网址 | 核心定位与协作角色 |
| :--- | :--- | :--- |
| **v0 (by Vercel)** | `https://v0.app` | 快速通过自然语言或截图打样基于 shadcn 架构的复杂组件，再把干净源码拷回本地仓库精修 |
| **Aura** | `https://aura.build` | 设计师 Meng To 打造，主打高审美电影级光影与动效落地页生成，支持从参考 URL 提取 `DESIGN.md` |
| **Superdesign** | `https://www.superdesign.dev` | 开源 AI 设计 Agent，直接跑在 Cursor / Claude Code / VS Code 内，读取现有代码库在无限画布并行生成多套真实代码变体 |
| **Onlook** | `https://onlook.com` | 开源“设计师版 Cursor”——把本地正在跑的 React/Next.js 页面放上可视化画布，拖拽改间距字号直接双向改写本地源码与 Git |
| **MagicPath** | `https://www.magicpath.ai` | 无限画布 + 多设计 Agent 并行探索多屏原型，支持导入 Figma / 网址作为上下文并与 Claude Code 联动 |
| **Same.dev** | `https://same.dev` | 输入参考网页 URL，高保真逆向拆解并复刻为模块化的 React + Tailwind 代码工程 |
| **Relume** | `https://www.relume.io` | 输入产品简介，几分钟生成完整网站信息架构（Sitemap）、线框图与模块化区块骨架 |

---

## 六、字体排版、OKLCH 色彩科学、正版矢量图标与物理缓动

> **去 AI 味的黄金细节**：换掉滥用的默认字体、用 OKLCH 统一色阶亮度、用正版精确 SVG 代替 AI 瞎编的歪斜图标路径。

### 6.1 免费商用高级字体与流体字阶
* **Fontshare** (`https://www.fontshare.com`)：Indian Type Foundry 出品，**100% 免费商用**！必藏镇店之宝：*Satoshi*、*General Sans*、*Cabinet Grotesk*、*Clash Display*、*Switzer*、*Sentient*（极受海外独立软件与硅谷 SaaS 青睐）。
* **Uncut.wtf** (`https://uncut.wtf`)：精选当代先锋开源字体目录（含极具人文气息的衬线体、机械感等宽体与个性标题体，多为 OFL 开源协议，适合下载 `.woff2` 本地自托管）。
* **Google Fonts 宝藏三体组合（OFL 可自托管）**：
  * 人文点睛斜体衬线：*Instrument Serif* / *Newsreader* / *Playfair Display*
  * 干净现代主力无衬线：*Figtree* / *Plus Jakarta Sans* / *Geist* / *DM Sans*
  * 精密仪表等宽体：*JetBrains Mono* / *Geist Mono* / *IBM Plex Mono*
* **Modern Font Stacks** (`https://modernfontstacks.com`)：**0 KB 零网络请求** 的现代系统原生字体栈速查表。
* **Utopia** (`https://utopia.fyi`)：流体响应式排版与间距计算器，生成纯 CSS `clamp()` 公式，从 360px 手机到 1440px 桌面丝滑缩放无需堆砌断点。

### 6.2 色彩科学（告别灰蒙蒙与刺眼荧光色）
* **OKLCH Color Picker** (`https://oklch.com`)：Evil Martians 出品的感知均匀色彩空间工具——调亮或换色相时保持人眼感知亮度恒定，彻底解决传统 HSL 黄色刺眼、蓝色发黑的问题。
* **Radix Colors** (`https://www.radix-ui.com/colors`)：业界公认最科学的 **12 阶语义色板**（1–2 背景、3–5 控件表面、6–8 边框、9–10 强调实色、11–12 高对比文字），明暗双模式自动满足 APCA / WCAG 对比度。
* **UI Colors** (`https://uicolors.app`) & **Realtime Colors** (`https://www.realtimecolors.com`)：输入一个品牌主色，自动推演全套 Tailwind `50–950` 色阶并在真实界面组件上实时预览。

### 6.3 品牌与界面矢量图标（严禁 AI 凭空手写复杂 SVG `<path>`！）
* **SVGL** (`https://svgl.app` · 开放 API `https://api.svgl.app`)：收录各大技术栈、AI 模型、浏览器、支付与社交平台官方精准明暗双版 SVG Logo。**本 Skill 脚本支持命令行一键搜索拉取：`python scripts/ui_arsenal.py svgl <brand>`**。
* **Icônes** (`https://icones.js.org`)：Anthony Fu 出品，极速检索 Lucide、Phosphor、Tabler、Radix、Material 等上百套开源图标集，一键复制干净 SVG 或 Astro/React/Vue 代码。
* **Phosphor Icons** (`https://phosphoricons.com`) / **Lucide** (`https://lucide.dev`) / **Tabler Icons** (`https://tabler.io/icons`)：现代 UI 界面图标首选三剑客（切记全站统一同一套描边粗细，如 `1.5px` 或 `1.75px`，绝不用 Emoji 冒充功能图标！）。

### 6.4 物理动效缓动曲线
* **Animations.dev** (`https://animations.dev`) & **Easings.net** (`https://easings.net`)：Emil Kowalski 总结的高级 UI 动效法则——弹入弹出微交互用快速外减速 `cubic-bezier(0.16, 1, 0.3, 1)` 或 `cubic-bezier(0.22, 1, 0.36, 1)`（时长 `160ms–260ms`），禁止滥用慢吞吞的默认 `ease-in-out` 或弹跳过头的卡通弹簧。

---

## 七、AI 审美护栏生态（MCP 服务器与配套 Skills 协同）

1. **配套本地设计推理引擎**：已安装的 `ui-ux-pro-max` Skill（负责本地秒查 194 套行业色板、74 组字体配对、141 条 UX 无障碍铁律）。
2. **同行经典开源前端 Skills 参考**：
   * **Impeccable** (`https://impeccable.style` / `pbakaus/impeccable`)：全界面视觉品质审计与精细抛光指令集。
   * **Taste Skill** (`https://tasteskill.dev` / `Leonxlnx`)：强约束去 AI 俗套（硬性封杀廉价紫渐变、千篇一律三栏对称卡）。
   * **Anthropic `frontend-design` & Vercel `web-design-guidelines`**：强制先定鲜明美学锚点再写代码，并用 100+ 条规则做交互与无障碍体检。
3. **Playwright 实机视觉闭环**：写完 UI 后，务必用无头浏览器在 **桌面宽屏（1440px）、暗黑模式、手机极窄屏（360px，`scrollWidth === clientWidth` 零横向溢出）** 下截图自检，眼见为实！
