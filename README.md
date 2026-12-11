# 数字能源技术中心 / Digital Energy Lab V1.2

公开脱敏的光储后端调测与系统集成研发原型。仅含通用技术概念、匿名功能适配档案、合成样本和教学用例模板，不包含真实项目、单位、厂家名称或工程配置；不向任何设备发出指令。

## 运行

直接在浏览器打开 `index.html`，或用任意静态 HTTP 服务。无 npm 安装、构建步骤、外部 CDN 或后台服务。

## GitHub Pages 部署

1. 先完成技术及公开发布审查。使用新的匿名仓库名称，如 `digital-energy-lab`。不上传旧版、原始文件、真实工程记录或含单位名的历史提交。仓库所有者、账号、提交作者及组织名称也可能公开，发布前需核查。
2. 将本包解压后的 `index.html`、`src/`、`data/`、`docs/`、`tests/`、`.nojekyll`、`README.md` 上传到仓库根目录。
3. 在支持 Pages 的仓库中设置 Settings → Pages → Deploy from a branch → main → /(root) → Save。实际 URL 以部署界面为准。公开 Pages 不提供数据保密，noindex 不是访问控制。
4. 发布后打开页面并依次检查设备、关系图、方法、用例、四源校验以及手机端；不要输入真实工程数据。

## 技术目录与数据模型

- `data/catalog.json`：设备、适配档案、关系、阶段、方法、用例、章节的标准数据源。
- `data/catalog.js`：同一数据的浏览器载入版本（使 file:// 也可运行）。更新 JSON 后执行 `python tests/sync_catalog.py`。
- `src/app.js`：查询、导航、概念图、离线规则、教学草稿和导出。
- `src/style.css`：响应式页面。
- `docs/TECHNICAL_MODEL.md`：技术结构与验证边界。
- `tests/check_catalog.py`：数据一致性检查。

## 使用边界

网页没有数据库账号或云同步。教学草稿使用当前浏览器 localStorage，可导出 JSON 或清除；不能用于受控审批。真实数据、具体机型、固件、点表、客户文件、人员、权限和批准判据均应在未来经过审核的独立私有环境管理。四类匿名适配档案仅用于研究功能差异，不构成任何品牌验证结论。模型与用例模板不能直接用于带能操作、保护试验或现场放行。
