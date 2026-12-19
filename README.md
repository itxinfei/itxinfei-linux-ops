<p align="center"><img src="docs/brand/banner.png" alt="心飞运维 · ITXINFEI LINUX OPS" width="100%"/></p>

<h1 align="center">心飞运维 · itxinfei-linux-ops</h1>

<p align="center">
  <b>按「初级 → 中级 → 高级 → 专家」四阶段整理的 Linux 云计算与运维学习资料库</b><br/>
  Linux 基础 · 网络与安全 · 服务器与云服务 · 自动化运维与 DevOps 四大体系 · 五套课程体系归档 · 资料查阅型仓库（无构建程序）
</p>

<p align="center">
  <b>GitHub Pages</b>　
  <a href="https://itxinfei.github.io/itxinfei-linux-ops/"><b>🌐 官网</b></a> ·
  <a href="https://itxinfei.github.io/itxinfei-linux-ops/demo/admin/"><b>🖥️ 运营后台演示</b></a> ·
  <a href="https://itxinfei.github.io/itxinfei-linux-ops/demo/mobile/"><b>📱 移动端演示</b></a> ·
  <a href="https://itxinfei.github.io/itxinfei-linux-ops/demo/path/"><b>🧭 学习路径演示</b></a>
</p>

<p align="center">
  <b>Cloudflare Pages</b>　
  <a href="https://itxinfei-linux-ops.pages.dev/"><b>🌐 官网</b></a> ·
  <a href="https://itxinfei-linux-ops.pages.dev/demo/admin/"><b>🖥️ 运营后台演示</b></a> ·
  <a href="https://itxinfei-linux-ops.pages.dev/demo/mobile/"><b>📱 移动端演示</b></a> ·
  <a href="https://itxinfei-linux-ops.pages.dev/demo/path/"><b>🧭 学习路径演示</b></a>
</p>

<p align="center">
  <a href="https://gitee.com/itxinfei/itxinfei-linux-ops" target="_blank">Gitee</a> ·
  <a href="https://github.com/itxinfei/itxinfei-linux-ops" target="_blank">GitHub</a> ·
  <a href="https://gitee.com/itxinfei/itxinfei-linux-ops/releases">版本发布</a>
</p>

<p align="center">
  <a href="https://gitee.com/itxinfei/itxinfei-linux-ops/stargazers"><img src="https://gitee.com/itxinfei/itxinfei-linux-ops/badge/star.svg?theme=gvp" alt="star"></a>
  <a href="https://gitee.com/itxinfei/itxinfei-linux-ops/members"><img src="https://gitee.com/itxinfei/itxinfei-linux-ops/badge/fork.svg?theme=gvp" alt="fork"></a>
</p>

<p align="center">
  <img src="docs/badges/license.svg" alt="License Apache-2.0"/>
</p>

<p align="center"><b>简体中文</b> · <a href="README.en.md">English</a></p>

<p align="center"><sub>演示站为静态 mock 数据，不对接真实后端；入口访问码 <code>itxinfei</code>（Cloudflare 与 GitHub Pages 一致），演示账号 <code>admin / demo123456</code> 已预填，各端登录页直接点「登录」即可。本仓库是学习资料归档，没有需要构建或启动的业务程序。GitHub Pages 为备用镜像。</sub></p>

---

## 60 秒看懂

心飞运维（itxinfei-linux-ops）是一个**资料查阅型仓库**：把 Linux 云计算与运维学习资料按「初级 → 中级 → 高级 → 专家」四个阶段、四大知识体系、五套主流课程体系归档整理，配套大量图文笔记与一个纯静态演示站。仓库**没有可构建或启动的业务程序**（无 Java / 无 npm 工程 / 无数据库），克隆后直接阅读 Markdown 即可，也可用任意静态服务器预览 `docs/` 下的站点页。

| 维度 | 说明 |
| --- | --- |
| 定位 | Linux 云计算与运维学习资料库（归档 + 笔记 + 静态演示站），非可运行软件项目 |
| 内容组织 | 4 个学习阶段 · 4 大知识体系 · 5 套课程体系目录 · 约 136 篇 Markdown 文档 |
| 运行方式 | 无需编译；直接阅读，或 `python -m http.server` 预览 `docs/` 静态站 |
| 演示 | `docs/demo/` 提供 admin / mobile / path 三组纯前端静态演示（全假数据） |
| 开源 | Apache-2.0，可自由使用、修改与商用（资料版权与来源见「边界与限制」） |

> **克隆提示**：本仓含两套教学视频与配套图文资料（黑马 Linux 云计算+运维开发约 368 MB、尚硅谷 Linux 云计算约 88 MB），完整克隆约 450 MB、历史提交打包后约 453 MB。只需要文档和笔记时用浅克隆：`git clone --depth=1 https://gitee.com/itxinfei/itxinfei-linux-ops.git`。

## 三条主线

1. **阶段进阶主线**：初级打 Linux 基础（命令行、文件权限、Shell、用户组、包管理、服务管理），中级补网络与安全（TCP/IP、iptables、SELinux、SSH、审计），高级上服务器与云服务（Nginx、MySQL/PostgreSQL、DNS/邮件、虚拟化、Docker/K8s），专家走自动化运维与 DevOps（Ansible、CI/CD、Zabbix/Prometheus、ELK、云原生）。
2. **课程归档主线**：按五套主流课程体系分目录存放（黑马、尚硅谷、兄弟连、老男孩、马哥），每套课程自带图文笔记与 `media/` 配图，`linux笔记.md` 作为汇总笔记入口，便于按课程或按主题两种方式查阅。
3. **静态站点与演示主线**：`docs/` 下是整理后的静态站点与 `docs/demo/` 纯前端演示（运营后台、移动端、学习路径），由 GitHub Actions 部署到 GitHub Pages / Cloudflare Pages，仅用于展示站点形态，不代表资料库本身有业务系统。

## 关键数字

以下为 2026-12-19 对当前工作区的结构统计（可在仓库目录核对）：

- **4** 个学习阶段：初级 / 中级 / 高级 / 专家。
- **4** 大知识体系：Linux 基础 / 网络与安全 / 服务器与云服务 / 自动化运维与 DevOps。
- **5** 套课程体系归档：`1、黑马程序员-Linux云计算+运维开发`、`2、尚硅谷-Linux云计算`、`3、兄弟连-Linux云计算`、`4、老男孩-云计算`、`5、马哥全新Linux云计算就业+架构套餐班`。
- **约 136 篇 Markdown 文档**（以仓库实际文件为准），配图笔记数以千计，按课程分目录存放。
- **克隆体积**：完整克隆约 450 MB，历史提交打包后约 453 MB；仅取文档建议 `--depth=1` 浅克隆。
- **演示与素材**：`docs/demo/` 含 **admin / mobile / path / assets** 四组静态演示；`docs/screenshots/` 附 **4 张**在线演示实拍截图；`docs/paid/` 附商业交付说明（md + docx）；`docs/brand/` 为 Banner 等品牌素材。
- **CI / 部署**：`.github/workflows/` 含 `ci.yml` 与 `deploy-cf-pages.yml`，演示站部署到 GitHub Pages / Cloudflare Pages。
- **许可**：Apache-2.0（见 [LICENSE](LICENSE)）。

## 为什么选它

- **路径清晰**：按四阶段从命令行基础一路排到 DevOps，零基础与有经验者都能找到对应入口，不必在散落资料里摸索顺序。
- **双维度组织**：既按课程体系分目录（保留原课程结构与配图），又按知识体系与 `linux笔记.md` 汇总（便于按主题检索 iptables、Docker、K8s、ELK 等知识点）。
- **开箱即读**：纯 Markdown + 图片，不依赖任何运行时、数据库或构建工具，克隆即可在编辑器 / 浏览器中阅读。
- **静态站点可预览**：`docs/` 自带整理后的站点页与三组演示，可用任意静态服务器本地预览，也可直接访问在线演示。
- **体积友好可选**：提供浅克隆方式，只取文档与笔记时无需下载数百 MB 视频与历史。
- **可商用开源**：Apache-2.0 协议允许自由使用与二次整理（但需尊重原始课程资料的版权与来源，见「边界与限制」）。

## 界面预览

仓库自带截图位于 [docs/screenshots/](docs/screenshots/)（共 4 张，2026-12-15 用 Chrome 实拍、未做修饰），取自在线演示环境（全假数据，非生产实例）：

<div align="center">
<img src="docs/screenshots/demo-admin.png" alt="运营后台 · 工作台" width="100%">
</div>

<p align="center"><sub>运营后台 · 工作台</sub></p>

<div align="center">
<img src="docs/screenshots/demo-admin-narrow-01.png" alt="运营后台 · 1024 窄屏适配" width="100%">
</div>

<p align="center"><sub>运营后台 · 1024 窄屏适配</sub></p>

<div align="center">
<img src="docs/screenshots/demo-login.png" alt="运营后台 · 登录页" width="100%">
</div>

<p align="center"><sub>运营后台 · 登录页</sub></p>

<div align="center">
<img src="docs/screenshots/demo-portal.png" alt="演示入口页" width="100%">
</div>

<p align="center"><sub>演示入口页</sub></p>

在线静态演示（访问码 `itxinfei`，`admin / demo123456`）：

- [运营后台（GitHub Pages）](https://itxinfei.github.io/itxinfei-linux-ops/demo/admin/) · [Cloudflare 镜像](https://itxinfei-linux-ops.pages.dev/demo/admin/)
- [移动端演示（GitHub Pages）](https://itxinfei.github.io/itxinfei-linux-ops/demo/mobile/) · [Cloudflare 镜像](https://itxinfei-linux-ops.pages.dev/demo/mobile/)
- [学习路径演示（GitHub Pages）](https://itxinfei.github.io/itxinfei-linux-ops/demo/path/) · [Cloudflare 镜像](https://itxinfei-linux-ops.pages.dev/demo/path/)

> 在线演示为静态 mock，数据均为示例，不连接真实后端，也不代表资料库本身具备业务系统。

## 系统架构

本仓是**资料与静态站点仓库**，没有运行时服务、没有后端进程，结构以 Markdown 资料目录与 `docs/` 静态站为主。

```text
itxinfei-linux-ops/
├── linux笔记.md                          汇总笔记入口
├── 1、黑马程序员-Linux云计算+运维开发/      课程体系一（含图文笔记与 media/ 配图）
├── 2、尚硅谷-Linux云计算/                  课程体系二
├── 4、老男孩-云计算/                      课程体系四
├── docs/
│   ├── index.html · 404.html · robots.txt · sitemap-*.xml   静态站点页与 SEO 文件
│   ├── _headers · _redirects             Cloudflare Pages 响应头与重定向
│   ├── linux-ops-architecture.svg        资料体系架构图
│   ├── demo/                              admin / mobile / path / assets 纯前端演示
│   ├── screenshots/                       4 张在线演示实拍截图
│   ├── brand/                              Banner 等品牌素材
│   ├── badges/                            本地徽章
│   └── paid/                              商业交付说明（md + docx）
├── .github/workflows/                     ci.yml + deploy-cf-pages.yml
├── AGENTS.md · CLAUDE.md · CONTRIBUTING.md · README.en.md
└── LICENSE                                Apache-2.0
```

- **资料层**：五个课程目录 + `linux笔记.md`，文档与配图（`media/`）相对引用，离线可读。
- **站点层**：`docs/` 为纯静态站点（HTML / CSS / JS / SVG），由 GitHub Actions 部署到 GitHub Pages 与 Cloudflare Pages。
- **演示层**：`docs/demo/` 是独立的纯前端 mock 演示，访问码门禁 `itxinfei`，不依赖任何后端。
- **无服务端**：仓库不包含 Java / Node 服务、数据库或中间件，`ci.yml` 主要做静态站点与链接等检查，不存在需要启动的业务进程。

## 技术栈

| 类别 | 选型 / 说明 |
| --- | --- |
| 资料格式 | Markdown（`.md`）+ 配套图片（`media/`），纯文本可直接用记事本 / 编辑器打开 |
| 静态站点 | 原生 HTML / CSS / JavaScript / SVG，`docs/` 目录可由任意静态服务器托管 |
| 本地预览 | `python -m http.server 8080 -d docs`（或任意静态服务器指向 `docs/`） |
| 演示站 | `docs/demo/` 纯前端静态 mock，访问码门禁，无后端 |
| 部署 | GitHub Pages + Cloudflare Pages，GitHub Actions（`deploy-cf-pages.yml`） |
| 构建程序 | **无**：无 Maven / Gradle / npm 构建，无 Java / Node 运行时依赖 |
| 许可 | Apache-2.0（见 [LICENSE](LICENSE)） |

> 说明：本仓不是软件工程项目，技术栈以「文档 + 静态站点」为主；`docs/demo/` 中出现的前端框架仅用于演示页，不构成对资料库本身的运行要求。

## 快速启动

### 1. 获取仓库（建议浅克隆）

```bash
# 只取文档与笔记（不含数百 MB 教学视频与完整历史）
git clone --depth=1 https://gitee.com/itxinfei/itxinfei-linux-ops.git

# 需要完整历史与视频时再使用完整克隆（约 450 MB）
git clone https://gitee.com/itxinfei/itxinfei-linux-ops.git
```

### 2. 开始查阅

1. 从 [linux笔记.md](linux笔记.md) 或各课程目录的入口文档开始。
2. 按基础选阶段：零基础从「初级 · Linux 基础」起，有经验者直接查「高级 / 专家」对应主题。
3. 图片配套笔记在各课程目录的 `media/` 子目录下，与同名文档对照阅读。

### 3. 本地预览静态站点

```bash
python -m http.server 8080 -d docs
# 浏览器打开 http://localhost:8080
```

也可使用任意静态服务器（如 `npx serve docs`、VS Code Live Server）指向 `docs/`。该命令仅用于预览静态站点与演示页，**不是启动业务系统**。

### 4. 在线演示

访问 [GitHub Pages 演示站](https://itxinfei.github.io/itxinfei-linux-ops/) 或 [Cloudflare 镜像](https://itxinfei-linux-ops.pages.dev/)，输入访问码 `itxinfei`，使用 `admin / demo123456` 查看运营后台、移动端与学习路径静态演示；在线页面不连接真实后端。

## 文档与资源

- [项目官网（GitHub Pages）](https://itxinfei.github.io/itxinfei-linux-ops/) · [Cloudflare 镜像](https://itxinfei-linux-ops.pages.dev/)
- [linux笔记.md](linux笔记.md)：汇总笔记入口。
- [docs/demo/](docs/demo/)：admin / mobile / path 静态演示源码；[docs/screenshots/](docs/screenshots/)：4 张演示截图。
- [docs/paid/商业交付说明-linux-ops.md](docs/paid/商业交付说明-linux-ops.md) · [Word 版](docs/paid/商业交付说明-linux-ops.docx)。
- [README.en.md](README.en.md)：English README。
- 协作规范：[CONTRIBUTING.md](CONTRIBUTING.md)、[AGENTS.md](AGENTS.md)、[CLAUDE.md](CLAUDE.md)。
- 仓库：[Gitee](https://gitee.com/itxinfei/itxinfei-linux-ops) · [GitHub](https://github.com/itxinfei/itxinfei-linux-ops) · [Releases](https://gitee.com/itxinfei/itxinfei-linux-ops/releases)。

## 边界与限制

- **学习资料归档，不是可运行软件**：本仓没有需要构建或启动的业务程序；`docs/demo/` 只是纯前端静态演示页（数据为示例，不对接后端），用于展示站点形态，并不代表资料库本身有业务系统或真实后台。
- **资料来源与版权**：内容来自公开课程体系的整理归档，用于个人学习与查阅；原始课程视频、讲义与配图的版权归原权利人所有，商用或二次分发前请自行确认授权，本仓 Apache-2.0 许可仅覆盖仓库中由作者原创整理的部分。
- **版本较杂、需甄别**：多套课程并列，不同目录间的命令、软件版本与配置可能不一致；未对资料逐条做时效性校验，具体命令与参数以实际环境和官方手册为准。
- **生产操作需验证**：涉及防火墙、SSH、数据库、容器、云资源等操作时，请先在测试机验证并做好备份，避免直接在生产环境执行未经确认的命令。
- **演示站为静态 mock**：`docs/demo/` 中的后台、移动端与学习路径均为假数据，不产生真实业务数据或操作。
- **无 SLA 承诺**：资料按 Apache-2.0 协议「原样」提供，不附带时效性、准确性或适用性保证。

## 开源版与商业交付

- 本仓以 **Apache-2.0** 协议开源（见 [LICENSE](LICENSE)），可自由修改与商用，但需遵守上一节关于原始课程资料版权的说明。
- 若需要在资料归档基础上提供**运维知识库整理、课程资料结构化、静态文档站搭建、运维培训或定制交付**，可参考商业交付说明：
  - [在线查看说明](docs/paid/商业交付说明-linux-ops.md)　·　[下载 Word 版](docs/paid/商业交付说明-linux-ops.docx)
  - 咨询与报价：[itxinfei@gmail.com](mailto:itxinfei@gmail.com)

## 授权与联系

- 开源协议：[Apache-2.0](LICENSE)。
- 作者：心飞为你飞（itxinfei）。
- 邮箱：[itxinfei@gmail.com](mailto:itxinfei@gmail.com)
- QQ：747011882 · QQ 群：[661543188](https://qm.qq.com/cgi-bin/qm/qr?k=gNgch-wCkfUu-QbI7DZSudrax2BN7vY0)
- Gitee：[gitee.com/itxinfei/itxinfei-linux-ops](https://gitee.com/itxinfei/itxinfei-linux-ops) · GitHub：[github.com/itxinfei/itxinfei-linux-ops](https://github.com/itxinfei/itxinfei-linux-ops)

## 常见问题（FAQ）

**1. 为什么克隆下来有 450 MB？**
仓库包含两套教学视频（黑马约 368 MB、尚硅谷约 88 MB）与完整历史提交。只需要 Markdown 笔记和配图时，使用 `git clone --depth=1` 浅克隆即可显著减小体积。

**2. 这个仓库怎么「运行」？**
它不是软件项目，无需编译或启动服务。直接用 Markdown 编辑器 / 记事本阅读 `.md` 即可；想在浏览器看整理好的站点，执行 `python -m http.server 8080 -d docs` 后访问 <http://localhost:8080>。

**3. `docs/demo/` 里的后台是真的吗？**
不是。`docs/demo/` 是纯前端静态演示，数据全为 mock，访问码 `itxinfei`、`admin / demo123456` 仅用于进入演示页，不连接任何后端。

**4. 资料里的命令能直接在生产服务器执行吗？**
不建议。多套课程版本较杂且未逐条时效校验，生产操作前请先在测试环境验证、确认版本与官方文档，并做好备份与回滚方案。

**5. 资料可以商用或二次分发吗？**
仓库原创整理部分遵循 Apache-2.0；但原始课程视频、讲义与配图的版权归原权利人，商用或公开二次分发前必须自行取得授权。

**6. 在线演示怎么进？**
访问 [GitHub Pages](https://itxinfei.github.io/itxinfei-linux-ops/) 或 [Cloudflare 镜像](https://itxinfei-linux-ops.pages.dev/)，输入访问码 `itxinfei`，使用 `admin / demo123456` 查看静态演示。

**7. 如何补充或纠错笔记？**
欢迎提交 Issue 或 Pull Request，建议优先修正过时命令、补充配图与版本说明；提交前阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [AGENTS.md](AGENTS.md)。

## 参与贡献

欢迎提交 Issue 与 Pull Request。提交前请阅读：

- [CONTRIBUTING.md](CONTRIBUTING.md)：贡献流程与提交规范；
- [AGENTS.md](AGENTS.md)：仓库结构与协作约定；
- [CLAUDE.md](CLAUDE.md)：AI 协作约定；
- [README.en.md](README.en.md)：English README。

所有仓库主分支统一为 `master`；提交邮箱使用 `itxinfei@gmail.com`。资料类 PR 请尽量注明来源、适用版本与验证环境，避免提交大体积视频或无关构建产物；新增图片请放在对应课程目录的 `media/` 或 `docs/screenshots/` 下并使用相对路径引用。
