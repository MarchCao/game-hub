# 海策游戏岛 / Game Hub

独立静态站，目标地址 https://games.haicechina.com/ 。首个游戏为已验收的智慧岛 V1.3（原始 HTML 字节保留）。不使用后端或数据库，不涉及其他子域名。

## 目录
- `public/index.html`：游戏大厅。
- `public/wisdom-island/index.html`：智慧岛 V1.3。
- `public/wisdom-island/cover.webp`：该游戏的原有素材封面。
- `wrangler.json`：仅为 games.haicechina.com 配置的静态 Cloudflare Worker。
- `.github/workflows/deploy.yml`：校验、部署及线上验证。
- `scripts/check.py`：校验文件完好、链接、域名范围。

## 本地预览
在目录执行 `python3 scripts/check.py`，再执行 `python3 -m http.server 8000 --directory public`。访问 http://localhost:8000/。

## 首次部署
1. 确认 Cloudflare 中 game-hub Worker 名称和 games.haicechina.com 尚未用于其他项目，并确认 haicechina.com 区域在正确账号下处于 Active。
2. 创建仅限必要账户和 haicechina.com 区域的 Cloudflare API Token（Workers Scripts 编辑、该区域 Workers Routes 编辑及所需 Zone 读取权限，按官方部署指引确认）。公开仓库仅存放可公开的游戏与配置，绝不把 Token 写入源码、聊天或日志。
3. 在本 GitHub 仓库 Settings → Secrets and variables → Actions → Repository secrets 添加 CLOUDFLARE_API_TOKEN 与 CLOUDFLARE_ACCOUNT_ID。
4. Actions → Game Hub → Run workflow，选择 main。首次确认运行通过并检查主页和游戏。Cloudflare Custom Domain 自动管理对应 DNS 和 TLS；如已存在冲突停止部署，不删除原记录。
5. 后续如需自动发布，在 Repository variables 添加 GAME_HUB_DEPLOY_ENABLED=true。每次 main 的相关文件提交后自动校验并部署。未设置时 push 只校验，不部署。

## 新增游戏
按 public/<游戏英文名>/index.html 存放游戏，更新大厅入口与测试。无需新建额外域名。要更新智慧岛，请同步更新脚本中的 SHA-256 校验。
