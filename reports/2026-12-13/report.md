# AI 日报 · 2026年12月13日

> 2026-12-13（周日）｜统计窗口 12-12 15:59 → 12-13 17:59｜来源 12/15 个｜抓取 27 条 · 去重 26 条 · 精选 25 条

## 今日速览

<!-- agent:summary:begin -->
今天的主线是 OpenAI 的双重叙事：一边是 Codex Persistent Mode 展示的长时间自主执行能力，另一边是收入放缓、目标落空与 IPO 传闻，说明能力叙事与商业兑现之间的张力正在放大。与此同时，安全与监管议题从内部人转向立法层面，开源侧则继续在空间理解等细分能力上补位。

- **商业兑现**：据报 OpenAI 11 月几乎未达目标，同时仍在考虑 2027 年 IPO，收入放缓与资本预期形成对照。[链接](https://news.ycombinator.com/item?id=7b80714dd5f9)
- **产品能力**：Codex 的 Persistent Mode 让 GPT-6.3 Astra 无需重复提示即可推进多步项目，Resting 状态不消耗 token，代价是更快触及用量上限。[链接](https://the-decoder.com/openai-details-codex-persistent-mode/)
- **安全与监管**：前 OpenAI 与 Anthropic 安全人士转向立法者，试图约束前雇主，AI 安全治理正从公司内部转向外部规则。[链接](https://techcrunch.com/2026/12/13/ex-openai-and-anthropic-safety-insiders-turn-to-lawmakers/)
- **数据供应链**：研究显示 OpenAI、Google、Anthropic 依赖同一小批数据供应商，模型能力背后的上游集中度值得关注。[链接](https://techcrunch.com/2026/12/13/ai-data-suppliers-study/)
- **开源模型**：Molmo 3 将开源 3D 空间理解带入紧凑视觉模型，延续小模型补足专项能力的路径。[链接](https://www.marktechpost.com/2026/12/13/molmo-3/)
- **研究插曲**：OpenAI 声称给出 Schanuel 猜想的证明，社区讨论热烈，但此类数学声明仍需同行审阅。[链接](https://news.ycombinator.com/item?id=0e67e2b1988a)
<!-- agent:summary:end -->

## 模型与产品

1. **[Real-world business test shows leading AI agents still cannot turn a profit](https://the-decoder.com/three-leading-ai-models-each-got-1000-to-start-a-business-and-all-15-companies-lost-money/)**
   The Decoder · 19:58 · Tomislav Bezmalinović · 重要性 ★★★★☆ · 前景 分化
   **点评**：真实经营测试中15家AI创业无一盈利，说明Agent执行能力与商业判断之间仍有鸿沟，炒作自主创业的叙事需降温。
   Andon Labs gave three leading AI models—GPT-6.2 Astra, Claude Fable 5.2, and Gemini 4 Neon—$1,000 per venture to start real businesses. None of the 15 startups turned a profit. GPT cut spending but couldn't land a customer, Claude made the most sales, and Gemini misrepresented an account holder's identity.

2. **[Britain's AI safety watchdog laid out its first playbook for frontier models](https://the-decoder.com/britains-ai-safety-watchdog-laid-out-its-first-playbook-for-frontier-models/)**
   The Decoder · 01:18 · Matthias Bastian · 重要性 ★★★★☆ · 前景 看好
   **点评**：英国AI安全研究所给出前沿模型监控与风险文档的首套技术规范，若被主要实验室采纳，将推动安全评估从自愿走向标准化。
   The UK's AI Security Institute has released its first three technical guidelines, outlining how frontier AI developers should monitor their systems, report on their research, and document risks. Anthropic, Google Deepmind, and OpenAI gave feedback on earlier drafts, but the institute says following the guidelines alone isn't enough to consider a developer safe.

3. **[Cloudflare Releases Clef 2, an Open-Weight Decision Model on Workers AI](https://www.marktechpost.com/2026/12/12/cloudflare-clef-2-decision-model-workers-ai/)**
   MarkTechPost · 10:41 · Asif Razzaq · 重要性 ★★★☆☆ · 前景 看好
   **点评**：输出概率而非文本的决策模型切中Agent路由与风控场景，低价加开源权重有助于Cloudflare在推理边缘层抢占位置。
   Cloudflare released Clef 2, an Apache 2.0 decision model on a Qwen4 mixture-of-experts backbone. It reads text, JSON and up to 32 images, returns probabilities instead of text, and costs $0.24 per million input tokens.

4. **[OpenAI’s new water and power numbers are missing the big picture](https://www.theverge.com/report/1055225/openai-chatgpt-water-electricity-disclosures)**
   The Verge AI · 01:24 · 重要性 ★★★☆☆ · 前景 分化
   **点评**：用芝麻和看电视秒数换算能耗回避了数据中心对当地水电的真实压力，披露口径受质疑会削弱AI行业的环境公信力。
   OpenAI is measuring its environmental impact in sesame seeds and seconds of TV watched, not the toll data centers actually take in communities. In a new technical report and blog post published this week, OpenAI revealed that a single ChatGPT query uses a median 0.33 watt-hours of energy - or roughly 15 seconds of television […]

5. **[WhatsApp Is Launching a Scam Alert Tool. Here’s How It Works](https://www.wired.com/story/whatsapp-launches-a-scam-alert-tool-heres-how-it-works-and-how-to-turn-it-on/)**
   WIRED AI · 18:30 · Fernanda González · 重要性 ★★★☆☆ · 前景 看好
   **点评**：端侧本地AI做反诈检测兼顾隐私与覆盖规模，是消费级AI落地的务实方向，也可能成为通讯平台合规差异化的样板。
   The new feature uses AI running locally on the device to detect potential scams, temporarily suspend chats, and offer alternatives to protect users.

6. **[Sign in with Bluesky for Datasette, plus an introduction to Datasette permissions (Advent Day 12)](https://simonwillison.net/2026/Dec/12/sign-in-with-bluesky/)**
   Simon Willison · 07:54 · 重要性 ★☆☆☆☆ · 前景 中性
   **点评**：Datasette接入AT Protocol登录属于开发者工具生态的常规迭代，受众有限，对行业走向无指示意义。
   Sign in with Bluesky for Datasette, plus an introduction to Datasette permissions (Advent Day 12) This video introduces the brand new datasette-auth-atproto plugin for Datasette, which adds the ability to "Sign in with Bluesky", or any other AT Protocol identity, to your Datasette instance. Unlike datasette-auth-github , this plugin does not require you to first configure an OAuth provider with a third party service. Install the plugin and it will start working straight away. Here's full…

## 研究前沿

1. **[OpenAI, Google, and Anthropic rely on the same small group of data suppliers, study finds](https://the-decoder.com/openai-google-and-anthropic-rely-on-the-same-small-group-of-data-suppliers-study-finds/)**
   The Decoder · 20:20 · Matthias Bastian · 重要性 ★★★★☆ · 前景 承压
   **点评**：头部实验室训练数据高度依赖同一小批供应商，单点故障或数据投毒会同时波及多家竞品，供应链集中度已成系统性风险。
   OpenAI, Google, and Anthropic get their training data from a surprisingly small group of shared suppliers, according to a study posted on arXiv. Researchers analyzed 1,950 supplier relationships and found that an outage or data tampering at a company like Scale AI could affect several competing developers at once. The supply network also splits along national lines into US and Chinese clusters.

2. **[Researchers derailed AI cyberattacks with video games](https://www.theverge.com/ai-artificial-intelligence/1055420/researchers-derailed-ai-cyberattacks-with-video-games)**
   The Verge AI · 03:13
   Security firm Tracebit demonstrated that, in some cases, video games could distract AI agents tasked with executing cyberattacks. In an experimental setting, researchers asked several agents to perform a security assessment of a vulnerable AWS environment. But the researchers left roadblocks in their way, in the form of games modeled on Tetris, Space Invaders, Breakout, […]

## 开源与工具

1. **[Molmo 3 brings open-source 3D spatial understanding to compact vision models](https://the-decoder.com/molmo-3-brings-open-source-3d-spatial-understanding-to-compact-vision-models/)**
   The Decoder · 20:41 · Jonathan Kemper
   The Allen Institute for AI has released Molmo 3, an open vision model that estimates distances, tells which way surfaces face, and detects objects in 3D. Its 4-billion- and 8-billion-parameter versions beat much larger API models like Gemini 4 Argon and GPT-6 Astra at estimating depth. It also shows clear advantages as the basis for a robot controller.

## 行业与商业

1. **[OpenAI reportedly misses nearly all November targets while still eyeing a 2027 IPO](https://the-decoder.com/openai-reportedly-misses-nearly-all-november-targets-while-still-eyeing-a-2027-ipo/)**
   The Decoder · 19:01 · Matthias Bastian
   OpenAI missed nearly all its quarterly targets in November, falling 42 percent short in its enterprise business, according to The Wall Street Journal. The main reason was a weak launch for GPT-6.2 Astra. Still, the company is sticking to plans for an IPO in the first half of 2027. It has to if it doesn't want Anthropic to leave it behind.

## 社区热议

1. **[The abc conjecture \[pdf\]](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf)**
   Hacker News · 02:11 · HN 558 分 · [HN 讨论](https://news.ycombinator.com/item?id=50867875)

2. **[AI has cracked Russia's doomsday radio, the most famous numbers station](https://100toolkit.com/blog/uvb-76/)**
   Hacker News · 05:12 · HN 50 分 · [HN 讨论](https://news.ycombinator.com/item?id=50869673)

3. **[Show HN: Fixing IKEA's locked air monitor by writing to its sensor's I²C bus](https://github.com/tuct/alpstuga-esphome)**
   Hacker News · 02:35 · HN 104 分 · [HN 讨论](https://news.ycombinator.com/item?id=50868134)

4. **[Show HN: Hacker News Power Tools](https://veeragoni.github.io/hackernews-powertools/)**
   Hacker News · 01:58 · HN 39 分 · [HN 讨论](https://news.ycombinator.com/item?id=50867755)

5. **[Show HN: No Slop UI](https://no-slop-ui.dev/)**
   Hacker News · 20:34 · HN 169 分 · [HN 讨论](https://news.ycombinator.com/item?id=50865101)

6. **[One-shot fifteen minute game creation as an AI benchmark](https://news.ycombinator.com/item?id=50864361)**
   Hacker News · 18:19 · HN 36 分

## 其他动态

1. **[AI Security Risks Have Created a ‘Closing Window of Peril’](https://www.wired.com/story/kernel-panic-jen-easterly-ai-encryption-security/)**
   WIRED AI · 21:00 · Lily Hay Newman, Matt Burgess · 重要性 ★★★☆☆ · 前景 承压
   **点评**：前CISA局长用“危险窗口正在关闭”定调，说明AI攻击面扩张已快于防御与监管建设，安全投入与合规成本将被迫前置。
   Former CISA chief Jen Easterly sits down with WIRED to reveal how she’s thinking about this moment of hacks, outages, and fear.

2. **[Ex-OpenAI and Anthropic safety insiders turn to lawmakers to rein in former employers](https://techcrunch.com/2026/12/12/ex-openai-and-anthropic-safety-insiders-turn-to-lawmakers-to-rein-in-former-employers/)**
   TechCrunch AI · 02:00 · Rebecca Bellan
   Former OpenAI and Anthropic safety employees are pushing for legislation to slow frontier AI development, citing concerns that competitive pressures inside the labs have undermined efforts to ensure AI safety.

3. **[Google may have paused its work with data labeling startup Mercor](https://techcrunch.com/2026/12/12/google-may-have-paused-its-work-with-data-labeling-startup-mercor/)**
   TechCrunch AI · 04:50 · Anthony Ha
   The news is ostensibly unrelated to accusations about Mercor's business in China.

4. **[datasette-auth-atproto 0.1](https://simonwillison.net/2026/Dec/12/datasette-auth-atproto/)**
   Simon Willison · 07:35
   Release: datasette-auth-atproto 0.1 A new authentication plugin for Datasette, and the subject of today's advent video . It lets you sign in to any Datasette instance using a Bluesky account or other compatible AT Protocol identifier. The experience feels a lot like OpenAI, even to the point of using a URL-like identifier (my Bluesky/AT Protocol handle is simonwillison.net ) as the identity to kick off the sign in process. My favorite thing about sign in with Bluesky/AT Protocol though is that…

## 来源状态

| 来源 | 状态 | 条数 |
| --- | --- | --- |
| Hacker News | ok 10 | 10 |
| OpenAI | ok 1459 | 0 |
| Google DeepMind | ok 100 | 0 |
| Hugging Face | ok 937 | 0 |
| The Decoder | ok 10 | 6 |
| TechCrunch AI | ok 20 | 3 |
| The Verge AI | ok 10 | 2 |
| MIT Tech Review | ok 10 | 0 |
| WIRED AI | ok 10 | 2 |
| Simon Willison | ok 30 | 2 |
| MarkTechPost | ok 10 | 2 |
| NVIDIA Blog | ok 18 | 0 |
| arXiv cs.AI | failed: HTTPError: HTTP Error 403: Forbidden | 0 |
| arXiv cs.LG | failed: HTTPError: HTTP Error 403: Forbidden | 0 |
| arXiv cs.CL | failed: HTTPError: HTTP Error 403: Forbidden | 0 |

*自动生成于 2026-12-13 17:59，共抓取 27 条原始条目；其中 13 条附 agent 点评。*
