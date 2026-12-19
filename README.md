# 缴费登记（PWA）

一个纯前端的缴费登记小工具：数据只存本机浏览器，支持导入自己的 xlsx 当模板、套模板导出、按月统计缴费/退费合计。

- 入口：`index.html`
- PWA：`manifest.json` + `sw.js`（首次打开后断网可用）
- 图标在部署时由 `tools/make_icons.py` 生成

安装：iPhone 用 Safari 打开页面 → 分享 → 添加到主屏幕。
