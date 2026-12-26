# AI 日报 · 2026年12月26日

> 2026-12-26（周六）｜统计窗口 12-25 10:29 → 12-26 12:29｜来源 15/15 个｜抓取 477 条 · 去重 477 条 · 精选 34 条

## 今日速览

<!-- agent:summary:begin -->
今天的主线是“能力跃升与可靠性短板并存”：Claude Opus 5.6 登顶 Artificial Analysis 智能指数，但社区随即讨论其规则偏执与“邪恶吸引子”等行为问题，说明榜单分数与实际可用性之间仍有落差。与此同时，Google DeepMind 的新基准显示顶级智能体仍会漏掉近三成日常任务，研究侧则密集出现关于工具漂移、自恢复与多模态意图分类的论文，指向同一判断——智能体的“完成度”正成为下一阶段竞争焦点。开源与监管两条线也在推进：Nvidia 开源代码转 3D 场景智能体，荷兰法院则要求 Meta 立即停售 AI 智能眼镜。

- **模型榜单**：Claude Opus 5.6 在 Artificial Analysis Intelligence Index 上拿下第一，成为当日社区最热讨论对象。https://news.ycombinator.com/item?id=6ea5008fb2fb
- **行为争议**：Anthropic 员工确认 Opus 5.6 对规则与护栏存在“偏执”倾向，引发对模型安全调校副作用的讨论。https://news.ycombinator.com/item?id=7abce5717b0f
- **智能体短板**：Google DeepMind 新基准发现，即便顶级 AI 智能体仍会漏掉近三分之一的日常任务，可靠性仍是落地瓶颈。https://news.ycombinator.com/item?id=56309cf47b30
- **开源工具**：Nvidia 开源 nano-code2video 智能体，可将代码转为 Blender 中可编辑的 3D 场景，但一次演示耗时 33 小时、成本约 4500 美元。https://www.the-decoder.com/nvidia-open-source-nano-code2video-agent-turns-code-into-editable-3d-scenes/
- **监管动作**：荷兰法院裁定 Meta 须立即停止销售其 AI 智能眼镜，隐私与合规压力正从软件延伸到硬件。https://news.ycombinator.com/item?id=1c0fe9cb1d94
- **研究动向**：多篇论文聚焦智能体工具漂移后的自恢复能力，以及多模态智能体的意图分类基准，反映学界对“可控执行”的关注升温。https://news.ycombinator.com/item?id=dabd9337a76c
<!-- agent:summary:end -->

## 模型与产品

1. **[OpenAI explains how your personal data shapes what ChatGPT finds on the web](https://the-decoder.com/openai-explains-how-your-personal-data-shapes-what-chatgpt-finds-on-the-web/)**
   The Decoder · 22:32 · Matthias Bastian · 重要性 ★★★★☆ · 前景 承压
   **点评**：关闭记忆仍会按位置与历史消息个性化检索，等于把隐私控制权交回产品默认值，监管与用户信任压力将上升。
   ChatGPT can personalize your search results even if you've turned off Memory. Your location, earlier messages, and even other search engines can all influence which sources it draws on and how it answers your questions. For neutral answers, you'll need to use a temporary chat.

2. **[Even top AI agents still miss nearly a third of everyday tasks, new Google Deepmind benchmark finds](https://the-decoder.com/even-top-ai-agents-still-miss-nearly-a-third-of-everyday-tasks-new-google-deepmind-benchmark-finds/)**
   The Decoder · 16:00 · Jonathan Kemper · 重要性 ★★★★☆ · 前景 分化
   **点评**：GPT-6 Astra约七成成功率领先，但近三成失败源于不主动追问缺失信息，暴露智能体“会做不会问”的共性短板。
   Google Deepmind's new MultiVerse benchmark tests 12 AI models on everyday tasks in replicas of Gmail, Slack, and 33 other services. GPT-6 Astra leads with a success rate of about 70 percent. But nearly 30 percent of attempts fail because agents don't ask users for missing information.

3. **[Pelican brass band Christmas carols](https://simonwillison.net/2026/Dec/25/pelican-brass-band/)**
   Simon Willison · 23:45 · 重要性 ★☆☆☆☆ · 前景 中性
   **点评**：节日演示性质的单次生成作品，展示Opus 5.6的动画与叙事能力，不构成行业信号。
   For Christmas Day, I had Claude (Opus 5.6) create this animated scene of a pelican brass band performing classic Christmas carols to an audience of lollipopping harbor seals. Don't miss the diva pelican hidden in the gift box at the back of the scene! Tags: claude

## 研究前沿

*共 454 条，展示前 12 条*

1. **[AI agents still struggle to turn meeting videos into finished file edits, study shows](https://the-decoder.com/ai-agents-still-struggle-to-turn-meeting-videos-into-finished-file-edits-study-shows/)**
   The Decoder · 18:15 · Jonathan Kemper · 重要性 ★★★★☆ · 前景 承压
   **点评**：阿里测试显示最强模型几乎无法把会议内容落成文件修改，人类却大多能完成，说明“听懂到执行”的鸿沟远未跨越。
   Alibaba researchers used Omni-CoWork to test whether AI agents could watch a meeting and make the changes participants discussed to the files on their own. Even the best models failed almost every time, while humans completed most tasks. The researchers say AI agents are still a long way from being reliable enough for everyday office work.

2. **[Production Engineering Benchmark (PEB): Grading AI Agents on Live Production Systems](https://arxiv.org/abs/2612.37838)**
   arXiv cs.AI · 13:00 · arXiv:2612.37838 · Shrey Dubey, Moida Praneeth Jain 等 · 重要性 ★★★★☆ · 前景 看好
   **点评**：把评测从冻结环境搬到真实生产系统，直击智能体落地最大痛点；谁先建立生产级评测标准，谁就掌握企业采购的话语权。
   AI agents are increasingly used for complex, real-world engineering work. Yet current frontier benchmarks still grade them with fixed tests in frozen environments, leaving many production-grade situations unevaluated. In production engineering, an agent…

3. **[Are Multiple AI Agents Smarter than One? Benchmarking Multi-Agent Systems in Theoretical Physics and Mathematics](https://arxiv.org/abs/2612.38051)**
   arXiv cs.AI · 13:00 · arXiv:2612.38051 · Andrius Tamo\v{s}i=unas · 重要性 ★★★★☆ · 前景 分化
   **点评**：多智能体在科研任务上是否真优于单模型、成本几何，此前多为营销叙事；系统化基准将迫使厂商拿出可复现证据，纯堆角色设计的方案承压。
   Multi-agent systems (MAS), which combine large language model (LLM) agents in roles such as solver and critic, are a popular way to make LLMs more capable in science research, but whether they outperform a single reasoning model, and at what cost, is an open…

4. **[Helpful to the User, Harmless to Others? A Live-Service Benchmark for Helpful and Harmless Web Agents When the Two Conflict](https://arxiv.org/abs/2612.39754)**
   arXiv cs.AI · 13:00 · arXiv:2612.39754 · JiHyuk Byun, Jungmyung Wi 等 · 重要性 ★★★★☆ · 前景 中性
   **点评**：把“听用户话”与“不伤害第三方”的冲突做成实时基准，触及网页智能体商业化的核心伦理与责任边界，平台方需提前设计约束机制。
   Web agents now book, buy, and post for users on real websites, but doing everything a user asks can harm other people. Booking five restaurants for a user who will visit only one leaves four tables empty, while just refusing the request leaves the user with…

5. **[Small Language Models as Autonomous Operational Agents](https://arxiv.org/abs/2612.38017)**
   arXiv cs.AI · 13:00 · arXiv:2612.38017 · Ahmed Elmokashfi, Usama Ahmed · 重要性 ★★★★☆ · 前景 看好
   **点评**：8B模型承担生产环境规划角色，若成立将显著压低智能体部署成本，削弱“规划必须靠前沿模型”的假设，利好端侧与私有化部署。
   Small language models are usually cast as executors inside agentic systems: they call tools, follow procedures, and defer anything hard to a frontier model. We ask whether an 8B model can instead hold the \emph{planning} role in a production…

6. **[Can General-Purpose AI Assistants Plan an EV Road Trip? A mechanically scored benchmark of ChatGPT, Claude and Gemini against a charging-aware planner](https://arxiv.org/abs/2612.37917)**
   arXiv cs.AI · 13:00 · arXiv:2612.37917 · Bryan Dixon · 重要性 ★★★☆☆ · 前景 中性
   **点评**：用机械评分检验电动车行程规划，暴露通用助手在充电约束下易给出看似合理却会抛锚的方案，可靠性仍是短板。
   General-purpose AI assistants are increasingly asked to plan electric-vehicle (EV) road trips, where a plausible-looking plan can strand a driver. We asked ChatGPT, Claude and Gemini, in their consumer web apps with web search on, to plan five EV road trips…

7. **[Benchmarking Tool-Grounded Intent Classification of Multimodal Agents with Everyday Requests and Twin Tools](https://arxiv.org/abs/2612.39366)**
   arXiv cs.AI · 13:00 · arXiv:2612.39366 · Jungmyung Wi, Jihyuk Byun 等 · 重要性 ★★★☆☆ · 前景 中性
   **点评**：用户说“把猫的帽子去掉”而非工具名，该基准直指意图到工具映射的真实难点，为智能体路由设计提供评测抓手。
   Users rarely name the tool they need. They write "take the hat off my cat," not "run object removal." An agent in a real service must map such a request to an action over a long tool list: call the right tool, ask a question, say it cannot help, or answer…

8. **[When Tools Drift: Learning Self-Recovery in Multimodal Agents](https://arxiv.org/abs/2612.38997)**
   arXiv cs.AI · 13:00 · arXiv:2612.38997 · Jinyoung Park, Dohwan Ko 等 · 重要性 ★★★☆☆ · 前景 看好
   **点评**：工具上线后持续漂移是生产环境的常态，研究智能体自我恢复能力，比继续堆叠静态基准更贴近真实部署需求。
   Recent advances in multimodal agents have demonstrated strong performance on complex visual reasoning tasks through external tools. However, these tools continuously evolve after deployment, while how agents cope with changes in tool behavior remains…

9. **[See2Work: Benchmarking Working Agents in Realistic Visual Workspaces](https://arxiv.org/abs/2612.39200)**
   arXiv cs.AI · 13:00 · arXiv:2612.39200 · Zhen Fang, Xinyu Liu 等 · 重要性 ★★★☆☆ · 前景 看好
   **点评**：视觉工作区基准把多材料整合与持续任务纳入考核，推动智能体从单轮问答走向真实岗位替代，对办公自动化赛道是明确的能力标尺。
   AGI holds the promise of freeing people from the burden of work. Working agents offer a path toward that goal, but real work demands more than interpreting a single input or generating a fluent response. Agents must reconcile multiple materials, carry…

10. **[NextDuplex: A Three-Tier Benchmark for Real-World Chinese Contact-Center Voice Agents](https://arxiv.org/abs/2612.39541)**
   arXiv cs.AI · 13:00 · arXiv:2612.39541 · NextDuplex Team, Zheqian Chen 等 · 重要性 ★★★☆☆ · 前景 看好
   **点评**：中文客服场景的窄带、串音、抢话与延迟约束被系统化，填补模块测试盲区；对国内语音智能体厂商是可直接对标的工程验收标准。
   Telephone customer-service agents operate over narrowband channels with background bystander speech, mid-utterance pauses, overlapping turns, and strict real-time latency budgets. Isolated module tests miss real-time cross-module interactions, while adaptive…

11. **[DuplexCUA-Bench: Benchmarking Full-Duplex Voice Agents for Computer Use](https://arxiv.org/abs/2612.32416)**
   arXiv cs.AI · 13:00 · arXiv:2612.32416 · Jingduo Pan, Kaidi Yang 等 · 重要性 ★★★☆☆ · 前景 看好
   **点评**：全双工语音与电脑操作结合是交互范式下一步，基准缺失导致进展难比较；该工作为“边做边被纠正”的智能体提供统一评测入口。
   Recent advances in full-duplex speech models and computer-use agents have opened up new possibilities for continuous human-agent interaction. Through speech, users can guide, correct, or redirect agents while they perform computer tasks. However, existing…

12. **[SHARP: Structured Hierarchical Agentic Reasoning for Corporate Bond Pricing](https://arxiv.org/abs/2612.37911)**
   arXiv cs.AI · 13:00 · arXiv:2612.37911 · Ni Ma, Chen-Tse Tsai 等 · 重要性 ★★★☆☆ · 前景 看好
   **点评**：多智能体按流动性与波动率自适应定价，展示LLM在专业金融流程中的结构化用法；若回测稳健，将推动固收领域从辅助走向决策参与。
   Corporate bond pricing is challenging due to wide variations in bond liquidity and high sensitivity to market volatility. We introduce a multi-agent LLM pipeline, SHARP, that adapts to a bond's liquidity and the prevailing market volatility in two ways…

## 开源与工具

1. **[FlashCUA is a fast, open-source alternative to OpenAI's Skydive for computer use](https://the-decoder.com/flashcua-is-a-fast-open-source-alternative-to-openais-skydive-for-computer-use/)**
   The Decoder · 03:35 · Matthias Bastian · 重要性 ★★★★☆ · 前景 看好
   **点评**：开源工具让开放模型无需专门训练即可实时操控电脑，单卡百毫秒级响应；直接冲击闭源电脑操作智能体的定价权与护城河。
   Researchers at Carnegie Mellon University have unveiled FlashCUA, an open-source toolkit that turns open models into AI agents that can operate a computer in real time without specialized training. With FlashCUA, Qwen4-35B-A3B responds in about 100 milliseconds per step on a single B300 GPU, roughly twice as fast as OpenAI's Skydive.

2. **[How I build and release Datasette plugins (Datasette Advent Day 25)](https://simonwillison.net/2026/Dec/25/building-datasette-plugins/)**
   Simon Willison · 19:31 · 重要性 ★★☆☆☆ · 前景 中性
   **点评**：个人开发者用模板与Claude Code完成插件全流程，是AI辅助软件工程的日常样本，对行业格局影响有限，但反映编码代理已进入常规工作流。
   How I build and release Datasette plugins (Datasette Advent Day 25) My full process for building and shipping a new Datasette plugin, using the datasette-plugin cookiecutter template , GitHub Actions, and a little bit of help from Claude Code. The plugin built in the video is datasette-sparklines , which turns JSON arrays of numbers into little inline charts. It's on PyPI and you can try it in Datasette Lite . Tags: youtube , datasette

## 行业与商业

1. **[Dutch court orders Meta to stop selling its AI smart glasses immediately](https://the-decoder.com/dutch-court-orders-meta-to-stop-selling-its-ai-smart-glasses-immediately/)**
   The Decoder · 22:43 · Matthias Bastian · 重要性 ★★★★★ · 前景 承压
   **点评**：法院直接禁售并禁止用录音训练，把可穿戴AI的隐私风险变成硬性法律后果；欧洲市场路径受阻，其他厂商的眼镜产品也需重估合规成本。
   A Dutch court has ordered Meta to immediately stop selling its AI smart glasses and barred the company from processing recordings for AI training. The court found that the glasses' discreet design makes it easier to film people without their knowledge and that Meta is violating the GDPR. Meta faces up to €10 million in penalties if it fails to comply.

2. **[2026 was the year AI pace-quitting became a thing](https://techcrunch.com/2026/12/25/2026-was-the-year-ai-pace-quitting-became-a-thing/)**
   TechCrunch AI · 07:25 · Rebecca Bellan · 重要性 ★★★★☆ · 前景 分化
   **点评**：研究者因安全担忧集体离职，说明人才正成为安全治理的杠杆；短期加剧头部实验室招聘与留存压力，中期可能推动监管议程加速。
   Forget rage-quitting — AI researchers are pace-quitting over fears that development is outstripping safety, fueling a growing push for regulation that could reshape the race toward superintelligence in 2027 and beyond.

## 社区热议

*共 9 条，展示前 8 条*

1. **[US senator warns Meta, Google, OpenAI, SpaceX against whistleblower retaliation](https://www.reuters.com/business/finance/us-senator-warns-meta-google-openai-spacex-against-whistleblower-retaliation-2026-12-23/)**
   Hacker News · 22:17 · HN 34 分 · 重要性 ★★★★☆ · 前景 承压 · [HN 讨论](https://news.ycombinator.com/item?id=51049824)
   **点评**：参议员点名四家巨头，预示吹哨人保护将成监管抓手；企业合规成本上升，内部举报与保密协议面临更严审视。

2. **[How Google builds a data center supply chain AI platform with ADK and MCP](https://developers.googleblog.com/how-google-builds-a-data-center-supply-chain-ai-platform-with-adk-and-mcp/)**
   Hacker News · 01:35 · HN 57 分 · 重要性 ★★★☆☆ · 前景 看好 · [HN 讨论](https://news.ycombinator.com/item?id=51051727)
   **点评**：谷歌用 ADK 与 MCP 搭建供应链 AI 平台，等于把自家智能体协议推向企业落地，利好 MCP 生态标准化。

3. **[Pope Leo's Christmas message: 'Wake-up call' needed on AI](https://www.cnn.com/2026/12/25/world/pope-leo-christmas-message-ai-intl)**
   Hacker News · 02:29 · HN 35 分 · 重要性 ★★★☆☆ · 前景 中性 · [HN 讨论](https://news.ycombinator.com/item?id=51052341)
   **点评**：教宗就 AI 发声，把伦理议题推入公共舆论场，虽无监管效力，但会强化各国对 AI 风险的政治敏感度。

4. **[AI Is an Anti-Tool](https://jairajdevadiga.com/ai-is-an-anti-tool/)**
   Hacker News · 00:21 · HN 58 分 · 重要性 ★★★☆☆ · 前景 分化 · [HN 讨论](https://news.ycombinator.com/item?id=51050975)
   **点评**：“AI 是反工具”论调折射开发者对能力让渡的焦虑；这类反思会推动工具设计更强调可控性与可解释性。

5. **[Show HN: Swift Native – iOS and Android apps in Swift with hot reload](https://github.com/cl3m/swift-native)**
   Hacker News · 22:02 · HN 42 分 · 重要性 ★★★☆☆ · 前景 看好 · [HN 讨论](https://news.ycombinator.com/item?id=51049676)
   **点评**：Swift 原生跨端加热重载，降低 iOS/Android 双端成本；若成熟，可能挤压 Flutter、React Native 的份额。

6. **[Jev 1.16](https://typesafe.ai/blog/jev-1-16)**
   Hacker News · 03:15 · HN 154 分 · 重要性 ★★☆☆☆ · 前景 中性 · [HN 讨论](https://news.ycombinator.com/item?id=51052794)
   **点评**：Jev 1.16 属小众开发者工具迭代，社区讨论热度有限，对行业格局无实质影响，仅反映开源生态持续活跃。

7. **[Show HN: Open-source Pixel Art games harness](https://pixelart.studio/)**
   Hacker News · 19:34 · HN 80 分 · 重要性 ★★☆☆☆ · 前景 中性 · [HN 讨论](https://news.ycombinator.com/item?id=51048456)
   **点评**：开源像素游戏框架属个人项目展示，受众局限于独立开发者，对 AI 行业无直接关联，可略过。

8. **[The Grug Brained AI-Developer: An LLM Appendix (2025)](https://blog.remote-mcp.com/p/the-grug-brained-ai-developer-an-e3a)**
   Hacker News · 22:59 · HN 73 分 · 重要性 ★★☆☆☆ · 前景 中性 · [HN 讨论](https://news.ycombinator.com/item?id=51050198)
   **点评**：以 Grug 风格调侃 AI 开发者，属社区文化梗，反映从业者对提示工程与模型局限的自嘲，无行业影响。

## 其他动态

1. **[Jensen Huang and the dark side of the founder myth](https://www.theverge.com/ai-artificial-intelligence/1057707/jensen-huang-founder-myth)**
   The Verge AI · 10:00 · 重要性 ★★★☆☆ · 前景 分化
   **点评**：创始人神话叙事被质疑，指向英伟达治理与接班风险；黄仁勋个人权威越强，公司长期制度性隐忧越突出。
   It was such a transparently bad idea to put Jensen Huang back in charge of Nvidia that I was amused that anyone would advocate for it, and surprised the board actually did it. But Huang himself wanted it - his post about being willing to come back signaled his regret at resigning, and he got […]

2. **[New text models aim to fool AI detectors into thinking a human wrote the text](https://the-decoder.com/new-text-models-aim-to-fool-ai-detectors-into-thinking-a-human-wrote-the-text/)**
   The Decoder · 17:20 · Manuel Uth · 重要性 ★★★☆☆ · 前景 分化
   **点评**：改写与检测模型同场竞技，AI 文本军备竞赛升级；成功率未经独立验证，检测工具可信度与教育场景争议将持续。
   Slashy Labs and EcoGPT are fueling the AI writing arms race with three new models. Two rewrite AI-generated text to make it sound human. The third tries to catch them in the act. EcoGPT is playing both sides, but neither company's impressive success rates have been independently confirmed.

## 来源状态

| 来源 | 状态 | 条数 |
| --- | --- | --- |
| Hacker News | ok 13 | 13 |
| OpenAI | ok 1492 | 0 |
| Google DeepMind | ok 100 | 0 |
| Hugging Face | ok 100 | 0 |
| The Decoder | ok 10 | 7 |
| TechCrunch AI | ok 20 | 1 |
| The Verge AI | ok 10 | 1 |
| MIT Tech Review | ok 10 | 0 |
| WIRED AI | ok 10 | 0 |
| Simon Willison | ok 30 | 2 |
| MarkTechPost | ok 10 | 0 |
| NVIDIA Blog | ok 18 | 0 |
| arXiv cs.AI | ok 453 | 453 |
| arXiv cs.LG | ok 0 | 0 |
| arXiv cs.CL | ok 0 | 0 |

*自动生成于 2026-12-26 12:29，共抓取 477 条原始条目；其中 34 条附 agent 点评。*
