# AI 日报

每天自动抓取 15 个 AI 信息源（官方博客、科技媒体、arXiv、Hacker News），去重打分后
用 DeepSeek 为每条新闻标注**重要性、前景判断和一句点评**，最后生成中文日报（Markdown + 网页）。

---

## 目录

- [它做什么](#它做什么)
- [快速开始（新电脑从零配置）](#快速开始新电脑从零配置)
- [日常使用](#日常使用)
- [每天自动运行](#每天自动运行)
- [配置说明](#配置说明)
- [工作原理](#工作原理)
- [目录结构](#目录结构)
- [常见问题](#常见问题)

---

## 它做什么

一条命令产出一期日报：

```
✓ 2026-12-12 日报已生成（精选 43 条）
  网页  ...\reports\2026-12-12\report.html
  正文  ...\reports\2026-12-12\report.md
  数据  ...\reports\2026-12-12\items.json
  来源  15/15 成功 · 抓取 961 条 · 去重 753 条 · 用时 24s
  AI    43 条点评 + 今日速览已写入
```

每期包含：

- **今日速览**：300–500 字主线总结 + 4–6 条带原文链接的要点
- **分栏条目**：头条 / 模型与产品 / 研究前沿 / 开源与工具 / 行业与商业 / 社区热议 / 其他动态
- **逐条点评**：重要性 ★★★★★、前景（看好 / 中性 / 承压 / 分化）、40–60 字中文点评
- **来源状态**：每个来源成功/失败/缓存兜底一目了然

---

## 快速开始（新电脑从零配置）

> 目标：在任意目录输入 `ai-daily` 就能出报。共 6 步（含第 0 步环境检查），约 3 分钟。
> 适用于 Windows 10/11 + PowerShell。

### 第 0 步：确认 Python 和 pip

```powershell
python --version        # 需要 3.10 或更高
python -m pip --version
```

- 没有 Python：去 <https://www.python.org/downloads/> 下载安装，**安装时勾选 “Add python.exe to PATH”**。
- 如果 `python` 弹出应用商店：说明装的是 Microsoft Store 的占位程序，请安装 python.org 版本。
- `pip` 报“不是内部或外部命令”时，一律用 `python -m pip` 代替 `pip`。

> 可选但推荐：用虚拟环境隔离依赖。
>
> ```powershell
> cd D:\tools\ai-daily          # 换成你放项目的路径
> python -m venv .venv
> .\.venv\Scripts\Activate.ps1
> ```
>
> 用虚拟环境时，后面的安装和命令都要在这个已激活的终端里执行。

### 第 1 步：安装项目

```powershell
cd E:\workspaces\dsh_workspace\ai-daily    # 换成你放项目的路径
python -m pip install -e .
```

看到 `Successfully installed ai-daily-1.3.1` 即成功。

说明：

- `-e`（editable）表示命令指向这个项目目录，**项目文件夹不要随意移动或删除**；移动后需要在新的位置重新执行本步。
- 安装需要联网下载构建依赖；失败时先执行 `python -m pip install -U pip setuptools` 再重试。
- 如果提示权限不足（Python 装在 `Program Files` 且没有管理员权限），改用按用户安装：

  ```powershell
  python -m pip install --user -e .
  ```

  此时下一步的 Scripts 目录要改用：

  ```powershell
  python -c "import sysconfig; print(sysconfig.get_path('scripts', 'nt_user'))"
  # 例：C:\Users\A\AppData\Roaming\Python\Python313\Scripts
  ```

### 第 2 步：把 `ai-daily` 加入 PATH

`pip install -e .` 会把启动器装到当前 Python 的 Scripts 目录，但这个目录不一定在 PATH 里。
先查出来：

```powershell
python -c "import sysconfig; print(sysconfig.get_path('scripts'))"
# 例：D:\Program Files\Python\Scripts
```

把这个路径追加到**用户** PATH（只影响当前用户，不需要管理员）：

```powershell
$scripts = python -c "import sysconfig; print(sysconfig.get_path('scripts'))"
$userPath = [Environment]::GetEnvironmentVariable('Path', 'User')
if ($userPath -notlike "*$scripts*") {
    [Environment]::SetEnvironmentVariable('Path', "$userPath;$scripts", 'User')
}
```

**关闭当前 PowerShell，重新打开一个**，让新的 PATH 生效。

> - 不要用 `setx PATH ...`，它可能截断 PATH 或写坏系统变量。
> - 用虚拟环境时，`scripts` 会指向 `.venv\Scripts`；要么同样加进 PATH，要么每次先 `Activate.ps1`。
> - 用 `--user` 安装时，把上面的 `scripts` 换成 `sysconfig.get_path('scripts', 'nt_user')` 的结果。
> - 不想改 PATH 也可以：安装后任意目录用 `python -m ai_daily`，效果等同 `ai-daily`。

### 第 3 步：验证

```powershell
where.exe ai-daily       # 应输出 ...\Scripts\ai-daily.exe
ai-daily --version       # 应输出 ai-daily 1.3.1
```

两条都通过，说明“一行命令”已经可用。

### 第 4 步：配置 API Key

第一次运行会提示输入 DeepSeek API Key（输入不回显）：

```powershell
ai-daily
```

```text
首次使用需要配置 DeepSeek API Key（只配置一次，保存在 C:\Users\...\AppData\Roaming\ai-daily\secrets.json）。
获取地址：https://platform.deepseek.com/api_keys
DeepSeek API Key（输入不回显）:
✓ 已保存到 C:\Users\...\AppData\Roaming\ai-daily\secrets.json
```

也可以主动配置：

```powershell
ai-daily auth              # 重新配置
ai-daily auth --status     # 查看脱敏 Key 与可用性
ai-daily auth --key sk-... # 非交互写入（注意会留在命令历史里）
```

### 第 5 步：生成第一期

```powershell
ai-daily --open
```

首次约 60 秒（抓取 + AI），产物在 `reports\<日期>\`，并自动打开网页。

---

## 日常使用

```powershell
ai-daily                        # 生成今天的日报
ai-daily --open                 # 生成并打开网页
ai-daily --hours 12             # 只看最近 12 小时
ai-daily --limit 30             # 只保留 30 条
ai-daily --source hn            # 只跑 Hacker News
ai-daily --date 2026-12-11      # 补生成指定日期
ai-daily review                 # 不重新抓取，用 AI 重写点评和速览
ai-daily render                 # 只重新渲染（不抓取、不调 AI）
ai-daily open                   # 打开归档首页 reports/index.html
ai-daily open --date 2026-12-12 # 打开某一天的网页版
ai-daily brief                  # 打印条目清单（调试/手写点评用）
ai-daily sources                # 列出全部来源
ai-daily --no-ai                # 跳过 AI 调用
```

`--open` 是“生成完顺手打开当天网页”；`open` 是独立入口，用来浏览归档首页或某一天的网页。

| 文件 | 位置 | 说明 |
| --- | --- | --- |
| 网页版 | `reports\<日期>\report.html` | 深/浅色自适应，可直接发人 |
| 正文 | `reports\<日期>\report.md` | Markdown，适合贴文档/群 |
| 数据 | `reports\<日期>\items.json` | 全部条目、来源状态、原始字段 |
| 点评 | `reports\<日期>\insight.json` | 每条的重要性/前景/点评 |
| 速览 | `reports\<日期>\summary.md` | 今日速览原文 |
| 归档 | `reports\index.html` | 所有期数的入口 |

---

## 每天自动运行

### 方式一：GitHub Actions + GitHub Pages（云端，已配置）

仓库内置 `.github/workflows/daily.yml`，每天 **08:00（Asia/Shanghai）** 在
GitHub 云端自动运行，并把 `reports/` 发布到 GitHub Pages。**不需要自己的电脑开机。**

- 在线阅读：<https://indigova.github.io/ai-daily/>
- 手动补生成：在仓库 **Actions → AI Daily Pages → Run workflow**，可选填
  `date`、`hours`、`limit`、`source`、`no_ai`，不需要在本地运行。
- DeepSeek Key 保存在仓库 Actions Secret `AI_DAILY_API_KEY` 中，不会进入代码或网页。
- 每次运行会把新报告提交回 `main`，因此历史归档和跨天去重可以持续累积。
- 来源抓取缓存通过 GitHub Actions Cache 在多次运行间保留。

### 方式二：DSH 定时任务（本机）

每天 **08:00（Asia/Shanghai）** 自动执行并汇报。Key 配置好后无需人工介入；
非交互环境下不会弹输入框，缺 Key 时自动跳过 AI 部分，由 agent 按
[`docs/AGENT_PROMPT.md`](docs/AGENT_PROMPT.md) 兜底。

### 方式三：Windows 任务计划程序

1. 打开「任务计划程序」→ 创建基本任务 → 每天 08:00。
2. 操作选「启动程序」：
   - 程序：`C:\...\Scripts\ai-daily.exe`（用 `(Get-Command ai-daily).Source` 查完整路径）
   - 起始于：你的项目文件夹（就是前面 `cd` 的那个路径）
3. 保存后右键「运行」测试一次。

> 计划任务不会继承你当前终端的 PATH，所以这里要填 **exe 的完整路径**。
> 也可以命令行创建（路径含空格时注意引号）：
>
> ```powershell
> $exe = (Get-Command ai-daily).Source
> schtasks /Create /SC DAILY /ST 08:00 /TN "AI Daily" /TR "`"$exe`""
> ```

任何能执行 `ai-daily` 的调度器（cron、CI）都可以，产物会落在 `reports\`。

---

## 配置说明

### `config/config.json`：运行参数

| 字段 | 默认 | 说明 |
| --- | --- | --- |
| `timezone` | `Asia/Shanghai` | 报告时区 |
| `window_hours` | `26` | 统计窗口（小时），略大于 24 防止漏抓 |
| `limits` | 见文件 | 每个分栏最多展示多少条 |
| `llm.base_url` | `https://api.deepseek.com/v1` | 兼容 OpenAI 协议即可替换 |
| `llm.model` | `deepseek-chat` | 模型名 |
| `llm.batch_size` | `12` | 每次送给 AI 的条数 |

### `config/sources.json`：数据源

默认 15 个，全部免 Key：

- **官方博客**：OpenAI、Google DeepMind、NVIDIA、Hugging Face
- **科技媒体**：The Decoder、TechCrunch AI、The Verge AI、MIT Tech Review、WIRED AI、MarkTechPost、Simon Willison
- **论文**：arXiv cs.AI / cs.LG / cs.CL
- **社区**：Hacker News（按热度过滤）

新增一个 RSS 源：

```json
{ "id": "my-blog", "name": "My Blog", "type": "rss", "url": "https://example.com/feed.xml", "weight": 1.0 }
```

`type` 支持 `rss`（RSS 2.0 / Atom）、`arxiv`、`hn`；`weight` 越大越容易进头条。

### 环境变量（优先级最高）

| 变量 | 作用 |
| --- | --- |
| `AI_DAILY_API_KEY` | DeepSeek API Key，设置后不再弹首次配置 |
| `AI_DAILY_BASE_URL` | 兼容 OpenAI 协议的网关地址 |
| `AI_DAILY_MODEL` | 模型名 |

```powershell
# 只对当前终端生效
$env:AI_DAILY_API_KEY = "sk-..."
ai-daily

# 持久化到用户环境变量（新开终端生效）
[Environment]::SetEnvironmentVariable('AI_DAILY_API_KEY', 'sk-...', 'User')
```

优先级：环境变量 > `%APPDATA%\ai-daily\secrets.json` > `config/config.json`。
环境变量对本机所有进程可见，长期使用建议用 `ai-daily auth`；环境变量更适合临时换 Key 或 CI。

---

## 工作原理

```
15 个来源并发抓取（失败回退本地缓存）
        ↓
按时间窗口过滤 → URL/标题/同一模型事件三重去重
        ↓
打分（来源权重 + 时效 + 关键词 + HN 热度）→ 分栏
        ↓
DeepSeek 逐条点评（分批并发）+ 生成今日速览
        ↓
渲染 Markdown / HTML / 归档索引
```

- **去重**：URL 规范化 + 标题相似度预筛 + 同模型同版本聚合，保留权重更高的来源并合并 HN 热度。
- **容错**：单源失败不影响整体；AI 批次失败重试一次，仍失败照常出报。
- **跨天去重**：最近两天出现过的 URL 不会重复收录。

---

## 目录结构

```
ai-daily/
├── pyproject.toml           # 打包 + 全局命令 ai-daily（src 布局）
├── config/
│   ├── config.json          # 时间窗口、分栏条数、LLM 配置
│   └── sources.json         # 数据源列表
├── docs/
│   └── AGENT_PROMPT.md      # 定时任务 / 兜底流程
├── src/ai_daily/
│   ├── cli.py               # 命令、参数、输出
│   ├── storage.py           # 归档目录、索引、跨天去重
│   ├── config.py            # 配置加载
│   ├── fetch.py             # HTTP / RSS / Atom / arXiv / HN
│   ├── pipeline.py          # 分类、打分、去重、分栏
│   ├── llm.py               # Key 管理 + DeepSeek 调用
│   ├── insight.py           # insight.json 校验与合并
│   └── render.py            # Markdown / HTML / 归档页
├── reports/                 # 按日期归档的产物
└── .cache/                  # 每个来源最近一次抓取结果
```

---

## 常见问题

| 现象 | 原因 / 解决 |
| --- | --- |
| `ai-daily : 无法将“ai-daily”项识别为 cmdlet` | PATH 没配或没重开终端。回到[第 2 步](#第-2-步把-ai-daily-加入-path)，重开 PowerShell；用 venv 的话先激活。 |
| `pip : 无法将“pip”项识别为...` | 用 `python -m pip install -e .`。 |
| `python` 打开微软商店 | 安装 python.org 版本，勾选 Add to PATH。 |
| 安装成功但命令指向旧代码 | `-e` 安装指向项目目录；移动过项目就重新 `pip install -e .`。 |
| 装了多个 Python，行为不一致 | `where.exe python` 和 `where.exe ai-daily` 对比路径，用同一个解释器的 `python -m pip`。 |
| `ai-daily --version` 显示旧版本 | 重新 `pip install -e .`（版本号在 `src/ai_daily/__init__.py`）。 |
| Key 无效 / 401 | `ai-daily auth` 重新配置；或检查环境变量是否覆盖了本地 Key。 |
| 报告里没有点评 | 没配 Key（非交互环境不会弹窗）。`ai-daily auth` 后 `ai-daily review`。 |
| 某个来源显示 failed | 单源失败自动回退 24 小时缓存，不影响出报；稍后重跑即可。 |
| 计划任务运行失败（0x1） | 任务里用 exe 完整路径，并设置「起始于」项目目录。 |
| 改了代码要重装吗 | 不用，`-e` 模式改完即生效；只有改版本号或依赖时才需要重跑 `pip install -e .`。 |
| 怎么卸载 | `python -m pip uninstall ai-daily`，再删掉项目文件夹即可。 |
| 想换端口/网关 | 改 `config/config.json` 的 `llm.base_url`，或设 `AI_DAILY_BASE_URL`。 |
