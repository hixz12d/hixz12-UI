# hixz12-UI

个人跨平台 AI 前端与 UI 视觉升级 Skill 仓库（支持 **Windows 本机** 与 **Linux VPS / macOS**，一键挂载到 **Claude Code**、**Codex / Agents** 与 **Antigravity CLI**）。

当前内置核心 Skill：**`frontend-ui-arsenal`（AI 前端审美与组件直连军火库）**

- **7 大门类 · 75+ 顶级前端与设计资源索引**：按 AI 实际调用姿势整理（`DESIGN.md` 规范库、shadcn 源码直拷组件生态、轻量 WebGL 着色器与纯 SVG 纹理、按区块拆解的真实网页画廊、AI 视觉画布、免费商用高级字体与 OKLCH 色彩科学、正版品牌矢量图标）。
- **零依赖 Python 标准库命令行直连（`ui_arsenal.py`）**：无需 `pip install` 任何第三方包，有 Python 3 即可在 VPS 或本机直接运行：
  - `catalog`：离线秒搜 75+ 神级前端网站与调用方式；
  - `design-md`：实时拉取 **Stripe、Linear、Anthropic、Vercel、Raycast、Apple、Cursor** 等 60+ 家大厂的 `DESIGN.md` 设计令牌；
  - `component`：实时拉取 **Magic UI、Aceternity UI、Motion Primitives、Animate UI、shadcn、Coss UI** 的组件真实源码（支持跨框架零依赖移植到 Astro / Vue / 原生 HTML）；
  - `svgl`：实时检索并拉取官方正版品牌/技术栈矢量 SVG Logo（告别 AI 手搓残次图标路径）；
  - `recipe`：一键输出 **8 套 60FPS 零卡顿光影与布局配方**（Stripe 四层蓝调弥散阴影、Linear 暗色表面阶梯与 1px 顶高光、静态光学水光边、晶莹浏览器外壳、纯 SVG 动态流光连线、12 列不对称 Bento 网格、三体混排系统、悬浮毛玻璃胶囊顶栏）。

---

## 安装方法

### 1. Linux VPS / macOS

```bash
git clone https://github.com/hixz12d/hixz12-UI.git ~/hixz12-UI
bash ~/hixz12-UI/install.sh
```

> 若使用 SSH 密钥连接 GitHub，将克隆地址替换为 `git@github.com:hixz12d/hixz12-UI.git` 即可。后续更新只需在仓库目录执行 `git pull`，软链接自动同步生效。

### 2. Windows 本机

```powershell
powershell -NoLogo -NoProfile -ExecutionPolicy Bypass -File C:\Projects\Github_Other_Projects\hixz12-UI\install.ps1
```

脚本会自动创建目录联接（Junction，无需管理员权限）到：
- `~/.claude/skills/frontend-ui-arsenal`（Claude Code）
- `~/.agents/skills/frontend-ui-arsenal`（Codex / 通用 Agent Skills）
- `~/.gemini/config/skills/frontend-ui-arsenal`（若本机装有 Antigravity）

---

## 命令行快速验证

```bash
# Linux VPS 用 python3，Windows 可用 python
python3 skills/frontend-ui-arsenal/scripts/ui_arsenal.py catalog "shader"
python3 skills/frontend-ui-arsenal/scripts/ui_arsenal.py design-md stripe
python3 skills/frontend-ui-arsenal/scripts/ui_arsenal.py component magicui animated-beam
python3 skills/frontend-ui-arsenal/scripts/ui_arsenal.py svgl "github" --raw
python3 skills/frontend-ui-arsenal/scripts/ui_arsenal.py recipe --list
```

---

## 目录结构

```text
hixz12-UI/
├── install.sh                                         # Linux VPS / macOS 一键软链接安装脚本
├── install.ps1                                        # Windows 一键目录联接安装脚本
├── README.md
└── skills/
    └── frontend-ui-arsenal/
        ├── SKILL.md                                   # 主指令与 7 大门类痛点路由表 + 60FPS 性能门禁
        ├── scripts/
        │   └── ui_arsenal.py                          # 零依赖 Python 3 实时抓取与离线检索工具
        └── references/
            ├── directory-7-categories.md              # 7 大门类 75+ 站点深度图鉴
            └── craft-recipes-60fps.md                 # 跨框架 60FPS 零依赖高级光影与组件配方手册
```
