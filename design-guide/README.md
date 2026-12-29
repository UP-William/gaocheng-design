# 设计行动指南
> 2026-12-29：设计行动指南已并入统一工作间仓库 **稿程 × 设计行动指南**。在线版地址为 <https://up-william.github.io/gaocheng-design/guide/>，源码与完整历史位于本仓库 `design-guide/`。原 `UP-William/design-guide` 只保留跳转。浏览器里的 `paths26.*` 记忆继续原样可读。
[打开指南](https://up-william.github.io/gaocheng-design/guide/) · [AI 实践](https://up-william.github.io/gaocheng-design/guide/#ai) · [留学资助](https://up-william.github.io/gaocheng-design/guide/#study) · [设计求职](https://up-william.github.io/gaocheng-design/guide/#jobs) · [获客变现](https://up-william.github.io/gaocheng-design/guide/#growth)
四份清单合成的一个自包含单页指南：从一次试用开始，找到活动、资助、求职和第一次获客的下一步。整站发布为一个 HTML 文件，下载后双击就能用。
| 栏目 | 收录 | 用途 |
| --- | ---: | --- |
| [AI 实践](https://up-william.github.io/gaocheng-design/guide/#ai) | 59 | 试用原型，寻找活动、社群和合作机会 |
| [留学资助](https://up-william.github.io/gaocheng-design/guide/#study) | 65 | 核对学习路径、资格与支出 |
| [设计求职](https://up-william.github.io/gaocheng-design/guide/#jobs) | 200 | 检索设计岗位与团队 |
| [获客变现](https://up-william.github.io/gaocheng-design/guide/#growth) | 48 | 查阅公开案例、试算半年目标并按渠道复盘 |
## 合并说明
2026-12-29：原 <code>UP-William/ai-design-fieldbook</code> 的历史与资料已合并进 <code>UP-William/design-guide</code>。原 fieldbook 的提交历史、59 / 65 / 200 条数据、许可与说明均保留在这里；旧仓库会引导到当前地址。原指南的 48 条获客变现数据继续作为正典。
两份页面同属 <code>up-william.github.io</code> 这一同源站点，所以浏览器里的收藏、任务勾选和手填月报无需迁移。页面继续读写原来的 <code>paths26.favs</code>、<code>paths26.done</code> 和 <code>paths26.growth1</code> 键，不重排记录 ID，也不清空本地数据。
## 获客变现
2026 年 12 月 14 日整理。覆盖设计服务、AI 网站、AI 游戏、Agent 服务、数字产品与内容获客。把支付记录和买家评价单独筛出，另列平台案例、个人复盘、渠道规则和教程。
- [AI 游戏](https://up-william.github.io/gaocheng-design/guide/#growth/games) 和 [AI 网站](https://up-william.github.io/gaocheng-design/guide/#growth/web) 可直接筛选。
- [情景试算](https://up-william.github.io/gaocheng-design/guide/#growth/numbers) 把半年目标设为累计 100 万次阅读与播放，10% 指同批有效咨询在 30 天内首次付费的比例。各项均为可修改的情景假设。
- [实绩记录](https://up-william.github.io/gaocheng-design/guide/#growth/logbook) 按获客月和首次来源保存汇总数据，可导出 CSV。来源链接需接收端另行记录；本页不接入统计平台、不接收客户资料或支付。
## 离线与本地使用
1. 下载本仓库的 <code>index.html</code>，双击即可离线查阅。外部资料链接需要联网。
2. 若浏览器限制本地文件，可在仓库目录运行 <code>python -m http.server 8000</code>，再访问 <code>http://localhost:8000/</code>。
3. 收藏、任务勾选和手填月报存在当前浏览器；清理浏览器数据前请先导出。请勿提交含个人信息的月报或客户材料。
## 文件结构
~~~text
index.html               生成的单页站点（自包含，勿手改）
src/guide.template.html  页面模板，含 __DATA__ 与 __GROWTH__ 占位符
data/guide.json          AI 实践 / 留学资助 / 设计求职与提示词
data/growth.json         获客变现 48 条数据
scripts/build.py         注入两份数据，生成 index.html
scripts/validate.py      校验结构、条数、同步、自包含与本地存储约定
docs/update.md           更新、回归与发布说明
AGENTS.md                给后续维护者和编码代理的约定
.nojekyll、robots.txt、sitemap.xml   GitHub Pages 与索引配置
~~~
## 修改内容
只改 <code>data/guide.json</code> 或 <code>data/growth.json</code>，然后：
~~~bash
python scripts/build.py
python scripts/validate.py
~~~
<code>index.html</code> 是构建产物，手改会在下次构建时被覆盖。栏目条数固定为 59 / 65 / 200 / 48；增删条目时要同步修改 <code>scripts/validate.py</code> 里的期望值，并保留旧记录 ID、旧链接和浏览器存储键。
## 数据口径
- 每条线索都带 URLs（jobs 和 growth 为带标签的 links），指向来源页面；“待核实”“先核实”不等于可报名。
- 留学部分按“年净支出”比较：全部自付学费 + 12 个月生活住宿 + 保险签证 + 交通 + 申请考试一次性支出 + 国内保留学籍净成本 - 确定可领现金资助。
- 求职部分按证据等级排序：申请入口可见 ＞ 官网职位索引/正文可读 ＞ 团队有据 ＞ 潜在需求待核。
- 获客变现的 A / B / C 是交易与买家证据，D / E / F 是个人复盘、渠道规则与教程，不当作独立交易凭证。
## 许可是什么
见 <code>LICENSE</code>：原 fieldbook 的版权说明一并保留。第三方活动、院校、企业名称与链接归各自权利人所有；公开可读不等于转载授权。
