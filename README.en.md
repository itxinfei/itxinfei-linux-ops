<p align="center"><img src="docs/brand/banner.png" alt="ITXINFEI LINUX OPS" width="100%"/></p>

<h1 align="center">ITXINFEI LINUX OPS</h1>

<p align="center">
  <b>A Linux cloud &amp; operations study archive organised into four levels (beginner → intermediate → advanced → expert) and four knowledge areas: Linux fundamentals, networking &amp; security, servers &amp; cloud, automation &amp; DevOps, with five archived course systems</b><br/>
  A reference-only repository · no build step · 136 Markdown documents · static demo site
</p>

<p align="center">
  <b>GitHub Pages</b>　
  <a href="https://itxinfei.github.io/itxinfei-linux-ops/"><b>🌐 Home</b></a> ·
  <a href="https://itxinfei.github.io/itxinfei-linux-ops/demo/admin/"><b>🖥 Admin demo</b></a> ·
  <a href="https://itxinfei.github.io/itxinfei-linux-ops/demo/mobile/"><b>📱 Mobile demo</b></a> ·
  <a href="https://itxinfei.github.io/itxinfei-linux-ops/demo/path/"><b>🧭 Learning-path demo</b></a>
</p>

<p align="center">
  <b>Cloudflare</b>　
  <a href="https://itxinfei-linux-ops.pages.dev/"><b>🌐 Home</b></a> ·
  <a href="https://itxinfei-linux-ops.pages.dev/demo/admin/"><b>🖥 Admin demo</b></a> ·
  <a href="https://itxinfei-linux-ops.pages.dev/demo/mobile/"><b>📱 Mobile demo</b></a> ·
  <a href="https://itxinfei-linux-ops.pages.dev/demo/path/"><b>🧭 Learning-path demo</b></a>
</p>

<p align="center">
  <a href="https://gitee.com/itxinfei/itxinfei-linux-ops" target="_blank">Gitee</a> ·
  <a href="https://github.com/itxinfei/itxinfei-linux-ops" target="_blank">GitHub</a> ·
  <a href="https://gitee.com/itxinfei/itxinfei-linux-ops/releases">Releases</a>
</p>

<p align="center">
  <a href="https://gitee.com/itxinfei/itxinfei-linux-ops/stargazers"><img src="https://gitee.com/itxinfei/itxinfei-linux-ops/badge/star.svg?theme=gvp" alt="star"></a>
  <a href="https://gitee.com/itxinfei/itxinfei-linux-ops/members"><img src="https://gitee.com/itxinfei/itxinfei-linux-ops/badge/fork.svg?theme=gvp" alt="fork"></a>
</p>

<p align="center">
  <img src="docs/badges/license.svg" alt="License Apache-2.0"/>
</p>

<p align="center"><a href="README.md">简体中文</a> · <b>English</b></p>

<p align="center"><sub>The demos use static mock data and do not connect to a real backend. Access code <code>itxinfei</code> (identical on Cloudflare and GitHub Pages); demo account <code>admin / demo123456</code> is prefilled — just click “Sign in”. This repository is a study-materials archive with no application to build or run. GitHub Pages is the backup mirror.</sub></p>

---

## What is this

ITXINFEI LINUX OPS (心飞运维) is a curated Linux cloud & operations knowledge base arranged by four stages — **beginner → intermediate → advanced → expert** — and four knowledge areas:

1. **Beginner · Linux basics**: OS introduction, common commands, filesystem & permissions, shell scripting, users & groups, package management, boot and service management.
2. **Intermediate · Network & security**: TCP/IP, network configuration & troubleshooting, firewalls / iptables, SELinux, SSH hardening, monitoring & traffic analysis, security hardening and auditing.
3. **Advanced · Servers & cloud**: Apache/Nginx tuning, MySQL/PostgreSQL administration, DNS & mail servers, cloud platforms (Alibaba Cloud / AWS), KVM/Xen virtualisation, Docker/Kubernetes.
4. **Expert · Automation & DevOps**: Ansible/Puppet/Chef, CI/CD, Zabbix/Prometheus monitoring & alerting, ELK logging, microservices, cloud-native applications and DevOps practice.

The repository archives **five course systems** in top-level directories (黑马程序员, 尚硅谷, 兄弟连, 老男孩, 马哥), with illustrated notes; `linux笔记.md` is the summary entry point.

## Key numbers

- **4** learning levels and **4** knowledge areas.
- **5** archived course systems.
- **136** Markdown documents and **29** shell scripts (excluding `.git`).
- Thousands of illustrated note images stored per course directory.
- The full archive (videos + notes) is roughly 450 MB; use a shallow clone if you only need the notes.

## Quick start

There is no application to compile. Start from `linux笔记.md` or the entry document of each course directory, pick a level, and read the matching `media/` images alongside the notes. To preview the static site locally:

```bash
python -m http.server 8080 -d docs
# then open http://localhost:8080
```

The command only previews the static site and demo pages under `docs/`; there is no backend to start.

## Screenshots

The screenshots below are real captures of the bundled static demo site (`docs/demo/`, mock data, no real backend), taken on 2026-12-15 in Chrome, unmodified.

<div align="center">
<img src="docs/screenshots/demo-admin.png" alt="Admin console · workbench" width="100%">
</div>

<p align="center"><sub>Admin console · workbench</sub></p>

<div align="center">
<img src="docs/screenshots/demo-admin-narrow-01.png" alt="Admin console · 1024px narrow-screen adaptation" width="100%">
</div>

<p align="center"><sub>Admin console · 1024px narrow-screen adaptation</sub></p>

<div align="center">
<img src="docs/screenshots/demo-login.png" alt="Admin console · login page" width="100%">
</div>

<p align="center"><sub>Admin console · login page</sub></p>

<div align="center">
<img src="docs/screenshots/demo-portal.png" alt="Demo entry portal" width="100%">
</div>

<p align="center"><sub>Demo entry portal</sub></p>

## Scope and limits

- This is a **study-materials archive**, not a runnable software project. The bundled `docs/demo/` is a pure front-end static demo with sample data; it does not represent a real business system or backend.
- Materials are compiled from public course systems for learning and reference; commands and versions vary across directories — verify against your own environment and official manuals.
- Not reviewed item by item for freshness; validate destructive operations in a test environment first.

## License

Apache License 2.0 — see [LICENSE](LICENSE).

## Contact

- Email: [itxinfei@gmail.com](mailto:itxinfei@gmail.com)
- QQ: 747011882 · QQ group: [661543188](https://qm.qq.com/cgi-bin/qm/qr?k=gNgch-wCkfUu-QbI7DZSudrax2BN7vY0)
- Gitee: [gitee.com/itxinfei/itxinfei-linux-ops](https://gitee.com/itxinfei/itxinfei-linux-ops) · GitHub: [github.com/itxinfei](https://github.com/itxinfei)
