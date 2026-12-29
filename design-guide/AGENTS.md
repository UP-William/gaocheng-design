# AGENTS.md — 给编码代理的维护说明

本仓库是《设计行动指南》：一个自包含的单页站点。正典是 <code>data/guide.json</code>、<code>data/growth.json</code> 和 <code>src/guide.template.html</code>，页面由脚本生成。按下面的约定工作，不要重新发明结构。

## 1. 目标与非目标

**目标**：让读者在一个页面里完成四件事——挑一个本周能参加的活动、核对一条资助路径的预算、找到一批能投的岗位、把一项获客实验按证据复盘。每条记录都应能点回来源。

**非目标**：不做后端、不接数据库、不加登录、不引入前端框架或 CDN。页面必须能离线双击打开。

## 2. 不变量

- <code>index.html</code> 是构建产物，不要手改；改 <code>data/guide.json</code>、<code>data/growth.json</code> 或 <code>src/guide.template.html</code> 后重建。
- 四组数据的条数固定为 <code>ai: 59</code>、<code>study: 65</code>、<code>jobs: 200</code>、<code>growth: 48</code>；增删条目要同步改 <code>scripts/validate.py</code> 的期望值。
- 每条记录必须保留 <code>id</code> 与来源链接（ai/study 为 <code>urls</code>，jobs/growth 为带标签的 <code>links</code>）。编号删除后留空，不重排，不改旧 ID。
- 浏览器记忆约定：存储前缀是 <code>paths26.</code>，读取 <code>paths26.favs</code>、<code>paths26.done</code>、<code>paths26.growth1</code>。不要改名、清空或迁移这些键。旧页面同属一个 origin，数据通过同源共享。
- 页面保持单文件自包含：不引外部 script、样式、字体、统计脚本。canonical link 和 data URI 图标除外。
- 隐私边界：不把姓名、学号、联系方式、账号密码、精确住址或客户资料写进任何文件。本仓库当前是公开资料库；不要自行更改可见性。

## 3. 数据契约

<code>data/guide.json</code> 顶层含 <code>ai</code>、<code>study</code>、<code>jobs</code>、<code>prompt</code>；<code>data/growth.json</code> 是 48 条获客对象的数组。

~~~text
ai     id, group, title, status, proof, info, action, urls
study  id, group, status, country, school, program, fund, budget, when, gate, fit, urls
jobs   id, company, position, city, group, type, sector, evidence, info, advice, links
growth id, group, status, title, who, proof, way, ai, action, links
~~~

<code>urls</code> 是 URL 字符串列表；<code>links</code> 是 <code>[标签, URL]</code> 对的列表。获客分组的 status：A 收款记录、B 买家评价、C 平台案例、D 个人复盘、E 渠道规则、F 实操教程。

## 4. 命令

~~~bash
python scripts/build.py      # 两份数据 + 模板 → index.html
python scripts/validate.py   # 结构、条数、同步、自包含、记忆键；失败退出码 1
python -m http.server 8000   # 本地预览
~~~

Python ≥ 3.9，无第三方依赖。构建与校验只读源文件和模板。

## 5. 新增一条记录

1. 在对应数组末尾追加，取下一个未用 <code>id</code>，保持升序。
2. 打开来源页面，记录日期、门槛、名额；页面冲突时在正文写明“页面 A 写 X，页面 B 写 Y”。
3. 不确定的写“待核实”，不要写成“可报名”。
4. 追加来源链接，保留原始链接；获客记录按真实证据等级填写。
5. 跑 <code>build.py</code> 与 <code>validate.py</code>，确认新条目在页面四个入口能搜到、链接能点。

## 6. 风格

- 中文用中文标点；数字与英文两侧留半角空格。
- 每条先给结论，再给动作；一句话说清“谁、什么时候、要什么”。
- 不用“含金量高”“性价比之王”这类无法核实的形容。

## 7. 禁止

- 不得编造日期、金额、名额；不确定写“待核实”。
- 不得把“待核实/线索”写成“可报名/在招”。
- 不得引入 npm 依赖、CDN 字体、外链统计。
- 不得重排或复用旧记录 ID，不得更换 <code>paths26.*</code> 存储键。
- 不得在公开文件中写入个人隐私或客户敏感资料。

## 8. 完成定义

- <code>python scripts/validate.py</code> 退出码 0；
- <code>index.html</code> 已重建且与两份源数据和模板同步；
- 四个 data-mode 入口、搜索、收藏、试算、获客月报与导出可用；
- 清空浏览器数据前用户能导出；原有 paths26 键仍被读取；
- 没有引入新依赖，没有新增外链资源。
