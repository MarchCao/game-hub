# 海策游戏岛 / Game Hub

独立静态站，已上线 https://games.haicechina.com/ 。首个游戏为已验收的智慧岛 V1.5.0（简体中文、英语、日语）。不使用后端或数据库，不涉及其他子域名。

## 目录
- `public/index.html`：游戏大厅。
- `public/wisdom-island/index.html`：智慧岛 V1.5.0。
- `public/wisdom-island/cover.webp`：该游戏的原有素材封面。
- `wrangler.json`：仅为 games.haicechina.com 配置的静态 Cloudflare Worker。
- `.github/workflows/deploy.yml`：校验、部署及线上验证。
- `scripts/check.py`：校验文件完好、链接、域名范围。

## 本地预览
在目录执行 `python3 scripts/check.py`，再执行 `python3 -m http.server 8000 --directory public`。访问 http://localhost:8000/。

## 线上状态

- 2026-12-30：智慧岛 V1.5.0。小兔衣柜、猜星、每关最多 50 岛币、全屏。每个档案单独保存，在主线与游乐场之间按关卡共用最高星数与首次猜中记录。老档案的已过关关卡补发首通与一星共 20 枚。
- 2026-12-30：智慧岛 V1.4.0。首页、第一关、设置和规则弹窗可切换语言。默认中文，选择单独保存在本机浏览器，不改变存档格式。
- 2026-12-29：智慧岛更新至 V1.3.3，修复第三关胜负判定与下一关入口。

- 2026-12-28：通过 Cloudflare API 直接部署了当前仓库的四个静态资源，并绑定 games.haicechina.com；浏览器确认大厅、智慧岛入口、第一关正常打开。
- Worker：game-hub，独立于其他服务；域名和 TLS 由 Cloudflare 管理。
- GitHub Actions 校验已通过，自动发布暂未启用；后续可通过 Cloudflare 连接器发布，或另行授权专用 CI 部署凭据。

## 后续自动部署（推荐：Cloudflare Git 集成）

1. 登录 Cloudflare 控制台，进入 Workers & Pages → Create application → GitHub。
2. 对已部署的 game-hub 使用 Settings → Builds → Connect（不要新建或覆盖其他 Worker）。选择 MarchCao/game-hub 仓库，生产分支 main，Worker 名称 game-hub，根目录为仓库根目录，Build command 留空，Deploy command 为 `npx wrangler deploy`。
3. 保存并部署。项目已配置 Custom Domain，Cloudflare 会为该域名管理 DNS / TLS。遇到域名冲突时停止，不覆盖现有记录。
4. 验证游戏大厅与智慧岛均可访问。连接完成后，Cloudflare 会随 main 分支推送自动部署。
5. 采用此方案无需配置 GitHub Actions 的 Cloudflare 密钥；保持 GAME_HUB_DEPLOY_ENABLED 未设置，避免两套部署同时运行。GitHub Actions 继续负责静态校验。

## 备选自动部署（GitHub Actions）

仅在不采用 Cloudflare Git 集成时使用以下方案。
1. 确认 Cloudflare 中 game-hub Worker 名称和 games.haicechina.com 尚未用于其他项目，并确认 haicechina.com 区域在正确账号下处于 Active。
2. 创建仅限必要账户和 haicechina.com 区域的 Cloudflare API Token（Workers Scripts 编辑、该区域 Workers Routes 编辑及所需 Zone 读取权限，按官方部署指引确认）。公开仓库仅存放可公开的游戏与配置，绝不把 Token 写入源码、聊天或日志。
3. 在本 GitHub 仓库 Settings → Secrets and variables → Actions → Repository secrets 添加 CLOUDFLARE_API_TOKEN 与 CLOUDFLARE_ACCOUNT_ID。
4. Actions → Game Hub → Run workflow，选择 main。首次确认运行通过并检查主页和游戏。Cloudflare Custom Domain 自动管理对应 DNS 和 TLS；如已存在冲突停止部署，不删除原记录。
5. 后续如需自动发布，在 Repository variables 添加 GAME_HUB_DEPLOY_ENABLED=true。每次 main 的相关文件提交后自动校验并部署。未设置时 push 只校验，不部署。

## 新增游戏
按 public/<游戏英文名>/index.html 存放游戏，更新大厅入口与测试。无需新建额外域名。要更新智慧岛，请同步更新脚本中的 SHA-256 校验。
