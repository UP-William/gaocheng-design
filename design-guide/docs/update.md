# 更新与发布

在线地址：<https://up-william.github.io/design-guide/>

## 每周更新

1. 打开页面，切换四个栏目，把过期活动 / 岗位 / 获客线索标出来。
2. 编辑 <code>data/guide.json</code>（AI 实践、留学资助、设计求职）或 <code>data/growth.json</code>（获客变现 48 条）。
   - 新活动加进 <code>ai</code>，写清截止日、门槛、动作。
   - 资助路径加进 <code>study</code>，先核提名资格与首笔到账时间。
   - 岗位加进 <code>jobs</code>，按证据等级写 <code>evidence</code>。
   - 获客路径加进 <code>growth</code>，按 A–F 写 <code>status</code>，links 用 [标签, URL]。
3. 重建并校验：

~~~bash
python scripts/build.py
python scripts/validate.py
~~~

4. 浏览器打开 <code>index.html</code>：确认四个入口都能切换，搜索 / 筛选 / 收藏正常，获客月报能试算和导出；否则不要提交。
5. 提交：

~~~bash
git add -A
git commit -m "data: 更新 2026-12-20 周"
git push origin main
~~~

## 发布

- 仓库：<code>UP-William/design-guide</code>（公开）
- 分支：<code>main</code>
- GitHub Pages：仓库根目录的 <code>index.html</code>；有 <code>.nojekyll</code>，无需构建服务器。
- 发布后打开 <https://up-william.github.io/design-guide/>，等 Pages 部署完成，在桌面和窄屏各检查四个入口。
- 旧仓库 <code>UP-William/ai-design-fieldbook</code> 已归档；其 Pages 首页只保留跳转。两站在同一个 <code>up-william.github.io</code> origin，原有 <code>paths26.*</code> 本地数据可直接沿用。

## 校验与备份

- <code>scripts/validate.py</code> 检查条数 59 / 65 / 200 / 48、必填字段与 ID 唯一性、构建同步、外链资源、四个 data-mode 和 localStorage 键。
- 本地修改前可用 <code>git diff</code> 确认差异；不要把含个人信息的月报、客户资料或私有证据提交到公开仓库。
- 导出 / 备份靠页面自带的 CSV 导出或用户自己的浏览器备份；不要清空 localStorage 来“修复”问题。

## 记录口径

- 截止日期以官方页面为准，冲突时正文写两个日期与来源。
- 金额写原币 + 人民币估算，并注明汇率假设。
- “待核实”不等于“可报名”。
- 获客 A–F 证据等级与公开案例、个人复盘的说明，以页面正文为准。
