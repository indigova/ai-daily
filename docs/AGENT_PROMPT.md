# AI 日报 · Agent 执行指令

项目：`E:\workspaces\dsh_workspace\ai-daily`，命令 `ai-daily` 已全局安装。
工具已内置 DeepSeek AI 点评：只要配置过 API Key，`ai-daily` 会自动生成每条新闻的重要性、
前景判断和中文点评，以及「今日速览」。

日期一律用 Asia/Shanghai 时区的 `YYYY-MM-DD`。只使用工具产出的标题、摘要和链接，不编造事实。

## 标准流程

1. 运行：

   ```powershell
   ai-daily
   ```

   约 30–60 秒，产物在 `reports/<今天>/`。

2. 检查是否成功：

   - 输出包含 `AI 分析完成：N 条点评`
   - `reports/<今天>/report.md`、`report.html`、`insight.json`、`summary.md` 都在

3. 向用户汇报：
   - 今日最重要的 3 件事（每条一句话，从 report.md 的「今日速览」提炼）
   - `report.md` 和 `report.html` 的完整路径
   - 来源抓取失败情况（若有）

## 兜底：没配置 API Key 时

定时任务在非交互环境运行，不会弹输入框。如果输出提示「未配置 DeepSeek API Key」：

1. `ai-daily brief --date <今天>` 读条目（`★ <12位id> | 栏目 | 来源 | 标题`）；
2. 为每一条写 `reports/<今天>/insight.json`：

```json
{
  "items": {
    "<id>": { "importance": 4, "outlook": "positive", "note": "40–60 字中文点评" }
  }
}
```

- `importance`：1–5 整数，5 = 当天必读，1 = 可略过
- `outlook`：`positive`（看好）/ `neutral`（中性）/ `negative`（承压）/ `mixed`（分化）
- `note`：说清“意味着什么”，不要复述标题

3. 写 `reports/<今天>/summary.md`：300–500 字，一段主线 + 4–6 条带原文链接的要点；
4. `ai-daily render --date <今天>`；
5. 告诉用户：Key 没配，本次点评由 agent 代写，建议运行 `ai-daily auth` 配置。

## 约束

- 不修改 `config/config.json` 和 `config/sources.json`，不删除历史日报。
- 当天条目少就照实写，不要凑数。
- 命令失败最多重试一次，仍失败就如实报告，不要编造新闻。
