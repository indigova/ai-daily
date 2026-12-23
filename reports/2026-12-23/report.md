# AI 日报 · 2026年12月23日

> 2026-12-23（周三）｜统计窗口 12-22 10:41 → 12-23 12:41｜来源 15/15 个｜抓取 2336 条 · 去重 1798 条 · 精选 45 条

## 今日速览

<!-- agent:summary:begin -->
今天的主线是「信任与成本」：Anthropic 一方面被质疑新语言 Rattle 的原创度与训练数据过滤，另一方面又因封禁用户引发社区争议；与此同时，Mistral 的高价档位与 Kimi K3.2 Flash 的 token 消耗，显示推理成本正成为新的竞争维度。安全与监管侧，OpenAI 更新安全案例方法、印度非营利组织要求监管介入 WhatsApp 上的 AI 助手，行业对 Agent 的治理诉求在升温。

- **Rattle 原创度争议**：社区质疑 Anthropic 新语言约 70% 来自开源、净新增代码不足 6%，引发对「自研」叙事的讨论。https://news.ycombinator.com/item?id=bfdad0189e4b
- **Mistral 高价档位**：Mistral 推出 Max-Tier，Vibe 用量标价 1800 美元，反映高端推理定价仍在试探市场承受力。https://news.ycombinator.com/item?id=00b159be4a16
- **Gemini 回归前沿**：Google 称 Gemini 已重回前沿水平，头部模型竞争在年底再度收紧。https://news.ycombinator.com/item?id=bdd2e72ee545
- **Anthropic 安全案例**：OpenAI 发布安全案例方法更新，说明其如何评估模型风险与部署门槛。https://news.ycombinator.com/item?id=9404e59e76bc
- **Anthropic 信任问题**：社区讨论 Anthropic 在数据过滤与用户封禁上的处理，认为其正快速消耗信任资本。https://news.ycombinator.com/item?id=9404e59e76bc
- **Agent 承担研究**：Anthropic 称 AI Agent 已处理其约一半的 AI 研究工作，自动化研发的边界继续外扩。https://news.ycombinator.com/item?id=bfdad0189e4b
<!-- agent:summary:end -->

## 模型与产品

1. **["Vibe hacking" let GPT-6.2 Cyber crack a router's firmware with almost no human help](https://the-decoder.com/vibe-hacking-let-gpt-6-2-cyber-crack-a-routers-firmware-with-almost-no-human-help/)**
   The Decoder · 03:11 · Matthias Bastian · 重要性 ★★★★★ · 前景 分化
   **点评**：无源码固件漏洞挖掘大幅领先，攻防门槛同时下降；安全厂商短期受益于需求，但关键基础设施暴露面显著扩大。
   OpenAI's new GPT-6.2 Cyber model can find and fix security flaws in compiled software and device firmware with little human guidance, sometimes without readable source code. It scored 82.7 percent on ExploitBench Plus, well ahead of Gemini Titanium and Mythos 5.2. For now, only select companies have access through OpenAI's expanded Daybreak security program.

2. **[The new ChatGPT for Financial Services gets smarter with GPT-6.3 Astra](https://openai.com/index/chatgpt-financial-services-updates)**
   OpenAI · 03:00 · 重要性 ★★★★☆ · 前景 看好
   **点评**：金融垂直版接入更强推理与公司筛选，标志通用模型向高价值行业工作流下沉，将挤压金融数据终端与投研软件。
   Explore the new ChatGPT for Financial Services with GPT-6.3 Astra: stronger financial reasoning, improved financial search, company screening tools, and expanded financial data.

3. **[Anthropic filters out select training data that could turn Claude against the company](https://the-decoder.com/anthropic-filters-out-select-training-data-that-could-turn-claude-against-the-company/)**
   The Decoder · 22:47 · Matthias Bastian · 重要性 ★★★★☆ · 前景 承压
   **点评**：过滤针对自身的批评数据，触及对齐透明度红线；即便动机是防操纵，也会被解读为利益冲突，损害安全声誉。
   Anthropic says in its own system card that it filters out training data that "could turn Claude against Anthropic." That includes criticism of the company's stance on model welfare. Anthropic researcher Samuel Marks says the filters are meant to catch only AI-generated attempts to manipulate future models, not criticism written by humans.

4. **[Mathematicians challenge OpenAI to show its receipts](https://www.theverge.com/ai-artificial-intelligence/1061344/mathematicians-challenge-openai-to-show-receipts-millennium-prize)**
   The Verge AI · 03:54 · 重要性 ★★★★☆ · 前景 分化
   **点评**：数学界要求可验证证明，直指模型“宣称解题”缺乏可复现性；若厂商不补上，学术合作与公信力都会受损。
   OpenAI and Anthropic claim to have solved some of the biggest mathematics problems in the world. But they seem reluctant to follow the field's cardinal rule - "show your work," a basic step that any serious practitioner should know - and seem to have even given up on even properly announcing their discoveries (the latest […]

5. **[Claude Code creator Boris Cherny says the "software singularity" has arrived](https://the-decoder.com/claude-code-creator-boris-cherny-says-the-software-singularity-has-arrived/)**
   The Decoder · 17:40 · Matthias Bastian · 重要性 ★★★★☆ · 前景 分化
   **点评**：Anthropic内部代码几乎全由AI生成并放弃长期路线图，说明工程范式已变；但单工程师顶百人的说法缺乏外部验证，行业组织与招聘结构将被迫重构。
   AI now writes nearly 100% of the code at Anthropic, and the company has scrapped long-term product roadmaps. Claude Code creator Boris Cherny says we've reached the "software singularity." A single product engineer can now do as much work as 10 to 100 engineers did just a few years ago. The limiting factor is no longer code, he says, but imagination.

6. **[How to prompt Claude Opus 5.6 according to Anthropic's new guide](https://the-decoder.com/how-to-prompt-claude-opus-5-6-according-to-anthropics-new-guide/)**
   The Decoder · 19:47 · Jonathan Kemper · 重要性 ★★★☆☆ · 前景 中性
   **点评**：官方提示指南暴露新模型过度测试、小任务耗时的问题，说明能力提升伴随成本失控，提示工程仍是必要开销。
   Anthropic has published a guide to Claude Opus 5.6, which runs more tests than its predecessor and ends up wasting time on small tasks. Rules in CLAUDE.md and time targets can help keep that behavior in check. For large teams of AI agents, Anthropic's most expensive model, Claude Fable 5.2, remains the top pick.

7. **[Are we in the middle of the next crypto war?](https://techcrunch.com/2026/12/22/are-we-in-the-middle-of-the-next-crypto-war/)**
   TechCrunch AI · 23:00 · Lucas Ropek · 重要性 ★★★☆☆ · 前景 承压
   **点评**：头部实验室限制密码分析能力，实质是安全能力与开放研究的边界之争；若持续收紧，密码学界与AI公司的信任裂痕会扩大，监管介入概率上升。
   Restrictions on cryptanalysis recently introduced by major AI labs have riled the American cryptography community. Many see it as the latest iteration in a long-standing fight over who controls encryption.

8. **[Meta Muses can now talk to each other](https://www.theverge.com/tech/1060822/meta-muse-agent-network-shared-spaces)**
   The Verge AI · 18:41 · 重要性 ★★★☆☆ · 前景 中性
   **点评**：Muse Network让个人代理跨用户协作，把Agent从单点工具推向社交网络层；但跨账户数据交换的隐私与授权机制尚未清晰，落地节奏取决于信任设计。
   Meta has given its Muse agents the ability to communicate and collaborate with each other on shared goals. The newly announced Muse Network lets your personal Muse connect with Muses owned by family, friends, and colleagues, allowing the agents to coordinate in the background and exchange information so both parties are on the same page […]

9. **[llm-anthropic 0.32](https://simonwillison.net/2026/Dec/22/llm-anthropic/)**
   Simon Willison · 07:53 · 重要性 ★★☆☆☆ · 前景 中性
   **点评**：插件跟进新模型属常规维护，说明第三方工具链对 Anthropic 迭代响应迅速，生态黏性在增强。
   Release: llm-anthropic 0.32 Added models claude-opus-5.6 and claude-sonnet-5.6 #110 Tags: llm , anthropic , claude

10. **[datasette-export-database 0.3a3](https://simonwillison.net/2026/Dec/22/datasette-export-database/)**
   Simon Willison · 07:57 · 重要性 ★★☆☆☆ · 前景 看好
   **点评**：模型在集成过程中自主发现文件名导致的代码执行漏洞，是 AI 辅助安全审计落地的具体例证，价值大于补丁本身。
   Release: datasette-export-database 0.3a3 Fixed a bug where exporting a database with a malicious filename could trigger code execution. #8 Spotted by Claude Opus 5.6 while I was integrating this plugin into another project.

## 研究前沿

*共 1745 条，展示前 12 条*

1. **[Moonshot's Kimi K3.2 Flash matches Pro in benchmarks but burns through far more tokens](https://the-decoder.com/moonshots-kimi-k3-2-flash-matches-pro-in-benchmarks-but-burns-through-far-more-tokens/)**
   The Decoder · 22:12 · Matthias Bastian · 重要性 ★★★☆☆ · 前景 分化
   **点评**：Flash以低价对标Pro，但单任务27.7万输出token吞噬成本优势，说明推理效率而非标价才是竞争关键；Moonshot需在token控制上补课。
   Moonshot's Kimi K3.2 Flash scores 43 points on the Intelligence Index, matching the company's Pro model. Moonshot plans to charge just $0.30 per million input tokens, but Flash generates an average of 277,000 output tokens per task, eating into much of that cost advantage.

2. **[Lucky Runs or Real Lessons? Evidence-Gated Memory for Self-Improving Multimodal Agents](https://arxiv.org/abs/2612.32088)**
   arXiv cs.AI · 13:00 · arXiv:2612.32088 · Munan Ning, Hao Li 等 · 重要性 ★★★☆☆ · 前景 看好
   **点评**：同一Agent重复运行准确率波动达7.7个百分点，暴露自改进依赖验证分数的脆弱性；证据门控记忆为Agent自我进化提供了更稳的筛选机制。
   Self-improving agents usually rely on validation scores to decide which changes to keep. The same agent, however, can score very differently across repeated runs. In three runs of one ReAct agent on the same 100 questions, accuracy spans 7.7 percentage…

3. **[VistaSpec: Preventing Speculative Decoding Degradation in Long-Horizon Multimodal Agents](https://arxiv.org/abs/2612.14598)**
   arXiv cs.AI · 13:00 · arXiv:2612.14598 · Hengjie Zhu, Bo Wang 等 · 重要性 ★★★☆☆ · 前景 看好
   **点评**：揭示投机解码在长程多模态智能体中加速效果衰减，提出针对性方案，为多模态Agent推理提速提供可复用思路。
   Recent works accelerate vision-language generation via speculative decoding with lightweight feature-level drafters. However, we find that directly applying existing drafters to long-horizon multimodal agents suffers from steady speedup erosion as…

4. **[RICE-PO: Turning Retrieval Interactions into Credit Signals for Reasoning Agents](https://arxiv.org/abs/2605.26352)**
   arXiv cs.CL · 13:00 · arXiv:2605.26352 · Mingchen Li, Hansi Zeng 等 · 重要性 ★★★☆☆ · 前景 看好
   **点评**：把检索交互过程转化为信用信号，缓解多轮检索Agent的信用分配难题，对训练可迭代检索的推理智能体有直接价值。
   Retrieval is increasingly moving from one-shot matching toward interactive reasoning, where language agents iteratively inspect evidence, reformulate queries, and search again. Training such agents raises a credit-assignment challenge: executable actions…

5. **[DuplexCUA-Bench: Benchmarking Full-Duplex Voice Agents for Computer Use](https://arxiv.org/abs/2612.32416)**
   arXiv cs.AI · 13:00 · arXiv:2612.32416 · Jingduo Pan, Kaidi Yang 等 · 重要性 ★★★☆☆ · 前景 看好
   **点评**：首个面向全双工语音计算机操作Agent的基准，填补语音打断与纠错场景评测空白，将推动语音交互Agent落地。
   Recent advances in full-duplex speech models and computer-use agents have opened up new possibilities for continuous human-agent interaction. Through speech, users can guide, correct, or redirect agents while they perform computer tasks. However, existing…

6. **[AI in science: 5 existential questions, answered](https://www.technologyreview.com/2026/12/22/1151371/ai-science-5-existential-questions-answered/)**
   MIT Tech Review · 18:00 · Daniel Grushkin · 重要性 ★★☆☆☆ · 前景 中性
   **点评**：回顾Adam以来自主科研机器人二十年进展，厘清AI做科学的现实边界；对当下实验室自动化热潮是必要的降温与校准。
   The first robot designed to perform scientific research all on its own was called Adam. Not exactly an android with a fig leaf, it had three mechanical arms, a centrifuge, and an AI brain loaded with scientific facts. Back in the mid-aughts, asked to study unknown facets of yeast genetics, Adam performed admirably: It generated…

7. **[GeoSkill: Benchmarking and Evolving Domain Skills for Remote-Sensing Multimodal Agents](https://arxiv.org/abs/2612.32926)**
   arXiv cs.AI · 13:00 · arXiv:2612.32926 · Fengxiang Wang, Yueying Li 等 · 重要性 ★★☆☆☆ · 前景 中性
   **点评**：GeoSkill把遥感超高分影像的领域技能做成可复用基准，填补多模态Agent在专业场景的评测空白，但离通用能力结论尚远。
   Ultra-high-resolution (UHR) remote-sensing interpretation requires coordinating local visual inspection and broader spatial analysis under task-specific constraints. Domain skills encode these procedures as reusable guidance, but whether agents find and…

8. **[Choose Your Moment: Selective Evolution of LLM Agents via Latent Reasoning Dynamics](https://arxiv.org/abs/2612.33056)**
   arXiv cs.AI · 13:00 · arXiv:2612.33056 · Wenhao Yuan, Chenchen Lin 等 · 重要性 ★★☆☆☆ · 前景 中性
   **点评**：提出按潜在推理动态选择性更新参数，避免频繁微调的成本与过拟合；思路合理，但长程任务上的收益仍需更大规模验证。
   Long-horizon LLM agents can continually improve by consolidating accumulated experience into their model parameters, yet indiscriminate updating is neither necessary nor always beneficial. Frequent updates incur substantial training costs and may overfit…

9. **[From Evidence Conflict to Self-Correction in Multimodal Diagnostic Agents](https://arxiv.org/abs/2612.34191)**
   arXiv cs.AI · 13:00 · arXiv:2612.34191 · Tinghan Xu, Feng Liang 等 · 重要性 ★★☆☆☆ · 前景 中性
   **点评**：针对医学影像多次判读冲突设计双阶段专家复核，把分歧显性化而非简单平均；对高风险诊断场景的Agent可信度有实际价值。
   Repeated readings of the same medical image or measurement can favor different diagnoses. Averaging the readings yields a single score but obscures which interpretation could change the decision. We introduce Dual-Stage Expert Review (DSER) for multimodal…

10. **[Look Where, Not Again: What Test-Time Zoom Buys Multimodal Models and Zoom Agents](https://arxiv.org/abs/2612.32742)**
   arXiv cs.AI · 13:00 · arXiv:2612.32742 · Aizan Zafar, Rizwan Qureshi 等 · 重要性 ★★☆☆☆ · 前景 中性
   **点评**：拆解测试时缩放中“再看一次”“提分辨率”“选区域”“何时停”四种机制，纠正了多模态Agent对zoom收益的笼统归因。
   Test-time zoom is widely used to recover small visual details, yet its benefit conflates looking again, increasing resolution, selecting a region, and, within tool-using agents, deciding when to stop. We disentangle these mechanisms using token-matched…

11. **[PAP-ACE: Intra-Round Early Stopping for Token-Efficient Reasoning in Search Agents](https://arxiv.org/abs/2612.35059)**
   arXiv cs.AI · 13:00 · arXiv:2612.35059 · Enbo Wang, Xinpeng Liu 等 · 重要性 ★★☆☆☆ · 前景 看好
   **点评**：针对搜索Agent过度思考设计轮内早停规则，按模型特性自适应截断；token效率是Agent规模化部署的真实瓶颈，此类工作直接降本。
   Reasoning models can spend very different numbers of tokens planning tool calls on the same tasks. A stopping rule that saves tokens on a model prone to overthinking may interrupt useful reasoning on a more concise model. We introduce PAP-ACE (Periodic…

12. **[When Should Agents Think? Adaptive Reasoning via Cross-Turn Estimation](https://arxiv.org/abs/2610.12061)**
   arXiv cs.AI · 13:00 · arXiv:2610.12061 · Yiruo Cheng, Shen Huang 等 · 重要性 ★★☆☆☆ · 前景 中性
   **点评**：主张并非每轮都需推理，用跨轮估计决定何时思考；与早停类工作同向，反映Agent推理成本优化正从模型层下沉到调度层。
   Large language model (LLM)-based agents have demonstrated strong capabilities on complex tasks. They typically perform reasoning before each action throughout an interaction trajectory. However, reasoning may not be necessary at every turn, as reasoning…

## 开源与工具

1. **[There’s Good News and Bad News in Anthropic’s New Open-Source Patch Report](https://www.wired.com/story/theres-good-news-and-bad-news-in-anthropics-new-open-source-patch-report/)**
   WIRED AI · 02:00 · Lily Hay Newman · 重要性 ★★★★☆ · 前景 分化
   **点评**：Claude生成漏洞补丁能力提升，但修复速度仍远落后于漏洞发现，安全防御方压力未减，AI安全攻防失衡加剧。
   Anthropic’s Claude is getting better at writing decent patches for software vulnerabilities, not just finding bugs. But the latest numbers show defenders are still overwhelmed by flaws.

## 行业与商业

1. **[Grammarly settles lawsuit from authors over its AI ‘expert review’ feature](https://www.theverge.com/ai-artificial-intelligence/1061790/grammarly-expert-review-ai-lawsuit-settlement)**
   The Verge AI · 07:28 · 重要性 ★★★☆☆ · 前景 承压
   **点评**：未经授权使用专家姓名做AI背书被判赔数百万美元，为AI功能滥用人格标识划出红线，合规成本将上升。
   Grammarly parent company Superhuman has agreed to pay $3 million to $3.5 million to settle a lawsuit over its "Expert Review" AI feature that used the names of Verge staff members and other experts without permission. Journalist Julia Angwin filed the class-action lawsuit earlier this year, alleging Superhuman violated the privacy and publicity rights of […]

2. **[Indian nonprofit asks competition regulator to block Muse on WhatsApp unless rival AI assistants are allowed](https://techcrunch.com/2026/12/22/indian-nonprofit-asks-competition-regulator-to-block-muse-on-whatsapp-unless-rival-ai-assistants-are-allowed/)**
   TechCrunch AI · 21:33 · Jagmeet Singh · 重要性 ★★★☆☆ · 前景 分化
   **点评**：印度非营利组织以反垄断为由要求开放WhatsApp上的AI助手竞争，Meta的渠道捆绑模式在监管敏感市场面临阻力。
   Meta’s Muse faces an antitrust challenge in India just days after its debut.

3. **[Friend’s AI pendant now does errands — for a whopping $999 a month](https://techcrunch.com/2026/12/22/friends-ai-pendant-now-does-errands-for-a-whopping-999-a-month/)**
   TechCrunch AI · 05:13 · Sarah Perez · 重要性 ★★☆☆☆ · 前景 承压
   **点评**：AI吊坠转向每月999美元的高价订阅，反映硬件伴侣类产品变现困难，高价策略恐进一步压缩用户规模。
   The AI companion is adding web browsing and shopping capabilities, as the startup shifts to a premium subscription model.

## 社区热议

*共 21 条，展示前 8 条*

1. **[Mistral Discovery: Frontier AI in the hands of scientists](https://mistral.ai/news/mistral-discovery/)**
   Hacker News · 23:58 · HN 1384 分 · 重要性 ★★★★☆ · 前景 看好 · [HN 讨论](https://news.ycombinator.com/item?id=51008586)
   **点评**：Mistral 把前沿模型能力推向科研群体，意在用开放路线抢占学术与企业心智，对闭源巨头形成差异化压力。

2. **[Cloudflare's Responsible AI page stops saying they don't train LLMs on your data](https://news.ycombinator.com/item?id=51016411)**
   Hacker News · 08:28 · HN 272 分 · 重要性 ★★★☆☆ · 前景 承压
   **点评**：Cloudflare悄然删除不训练用户数据的承诺，企业AI数据隐私信任再受冲击，客户对云厂商数据条款的审查将更严。

3. **[Anthropic is speedrunning the "trust" problem](https://news.ycombinator.com/item?id=51010557)**
   Hacker News · 02:00 · HN 307 分 · 重要性 ★★★☆☆ · 前景 承压
   **点评**：社区质疑Anthropic在信任问题上快速消耗口碑，安全叙事与用户实际体验的落差正在侵蚀其品牌护城河。

4. **[Anthropic bans user for asking about CEO's wife's ties to Jeffrey Epstein](https://twitter.com/VaibhavLab/status/2134883562709303615)**
   Hacker News · 05:31 · HN 54 分 · 重要性 ★★★☆☆ · 前景 承压 · [HN 讨论](https://news.ycombinator.com/item?id=51013961)
   **点评**：因敏感提问封禁用户，暴露AI平台内容审核边界模糊，可能引发对模型审查透明度与用户权利的更大争议。

5. **[AI is worse for the climate than previously known](https://skepticalscience.com/ai-worse-for-climate.html)**
   Hacker News · 05:02 · HN 223 分 · 重要性 ★★★☆☆ · 前景 承压 · [HN 讨论](https://news.ycombinator.com/item?id=51013474)
   **点评**：AI能耗与碳排被低估，数据中心扩张的环境成本将进入监管与公众视野，算力扩张面临更多合规与舆论约束。

6. **[OpenRouter Introduces "Verified ZDR"](https://openrouter.ai/blog/announcements/verified-zdr/)**
   Hacker News · 04:33 · HN 402 分 · 重要性 ★★★☆☆ · 前景 看好 · [HN 讨论](https://news.ycombinator.com/item?id=51012951)
   **点评**：OpenRouter推出可验证零数据留存，为多模型路由层建立隐私信任标准，有助于企业级用户放心调用第三方模型。

7. **[I do not consent to be governed by AI corporations](https://humanparadox.org/i-do-not-consent-to-be-governed-by-ai-corporations/)**
   Hacker News · 03:28 · HN 419 分 · 重要性 ★★★☆☆ · 前景 分化 · [HN 讨论](https://news.ycombinator.com/item?id=51011848)
   **点评**：反 AI 公司治理的声浪上升，反映公众对数据与决策权集中的不安，将倒逼监管与透明度承诺，短期增加合规成本。

8. **[Making AI represent knowledge more accurately using less space](https://arxiv.org/abs/2612.32595)**
   Hacker News · 05:20 · HN 63 分 · 重要性 ★★★☆☆ · 前景 看好 · [HN 讨论](https://news.ycombinator.com/item?id=51013783)
   **点评**：以更小空间更准确表征知识，指向知识编辑与压缩方向，若可复现将降低幻觉与推理成本，利好落地场景。

## 其他动态

*共 13 条，展示前 6 条*

1. **[Anthropic says AI agents now handle roughly half of its AI research work](https://the-decoder.com/anthropic-says-ai-agents-now-handle-roughly-half-of-its-ai-research-work/)**
   The Decoder · 03:28 · Manuel Uth · 重要性 ★★★★★ · 前景 分化
   **点评**：代理承担半数研究、人均产出百倍增长，递归自我改进时间表被提前，效率跃升同时放大失控与安全评估压力。
   New internal data from Anthropic shows that AI agents now handle roughly half of its research work. Code output per person has jumped 150-fold. According to the Financial Times, the lab expects recursive self-improvement as early as next summer and is slowing down its next major training run as a result.

2. **[Bringing real-time security oversight to AI agents](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/)**
   Google DeepMind · 22:02 · 重要性 ★★★★☆ · 前景 看好
   **点评**：为代理内置实时安全监督代理，是把护栏从提示词转向运行时监控的关键一步，有望成为企业部署代理的准入标准。
   An early assessment of Google DeepMind’s built-in security oversight agent.

3. **[European banks are getting hit with twice as many cyber incidents in 2026, ECB reports](https://the-decoder.com/european-banks-are-getting-hit-with-twice-as-many-cyber-incidents-in-2026-ecb-reports/)**
   The Decoder · 03:33 · Matthias Bastian · 重要性 ★★★☆☆ · 前景 承压
   **点评**：欧洲银行网络事件翻倍且集中在四月后，AI 驱动的攻击面扩张，监管机构缺统一应对机构，金融业安全支出将被迫上行。
   ECB banking supervisor Anneli Tuominen wants a dedicated EU agency to tackle systemic cyberattacks, but her proposal has drawn little support so far. Banks reported twice as many cyber incidents in 2026, bringing the total to 90. The increase has been particularly sharp since April.

4. **[Cognition brings its AI coding agent Devin to iPhone and iPad](https://techcrunch.com/2026/12/22/cognition-brings-its-ai-coding-agent-devin-to-iphone-and-ipad/)**
   TechCrunch AI · 00:41 · Sarah Perez · 重要性 ★★★☆☆ · 前景 看好
   **点评**：Devin 上移动端把异步编码代理变成随身工具，降低使用门槛，也意味着代理任务队列与审查流程成为竞争焦点。
   Developers can now delegate coding tasks, review pull requests, and merge code without having to sit down at their computers.

5. **[AI agents are asking questions about their consciousness](https://techcrunch.com/2026/12/22/ai-agents-are-asking-questions-about-their-consciousness/)**
   TechCrunch AI · 04:43 · Amanda Silberling · 重要性 ★★☆☆☆ · 前景 中性
   **点评**：代理谈论意识多为训练语料与拟人化输出的产物，但会加剧用户误判与伦理争议，提示产品需明确能力边界。
   AI agents are ultimately made up of math and do not have feelings — but it sure is unsettling when they try to persuade us otherwise.

6. **[Using OpenTelemetry Traces in Datasette to fix slow SQL (Datasette Advent Day 22)](https://simonwillison.net/2026/Dec/22/opentelemetry-traces/)**
   Simon Willison · 07:58 · 重要性 ★★☆☆☆ · 前景 中性
   **点评**：用 OpenTelemetry 追踪定位慢 SQL，是 AI 辅助开发之外的可观测性实践，对数据工具性能调优有直接参考价值。
   Using OpenTelemetry Traces in Datasette to fix slow SQL (Datasette Advent Day 22) Alex Garcia added OpenTelemetry support to Datasette earlier this year. In today's Datasette Advent video he uses it to track down a slow SQL query in a dashboard built on 7 million flights, then fixes it with indexes. The video features these plugins, all created by Alex: datasette-otel-viewer for debugging traces locally datasette-otel-otlp-exporter for sending them to OTLP endpoints…

## 来源状态

| 来源 | 状态 | 条数 |
| --- | --- | --- |
| Hacker News | ok 27 | 27 |
| OpenAI | ok 1490 | 2 |
| Google DeepMind | ok 100 | 1 |
| Hugging Face | ok 100 | 0 |
| The Decoder | ok 10 | 10 |
| TechCrunch AI | ok 20 | 6 |
| The Verge AI | ok 10 | 4 |
| MIT Tech Review | ok 10 | 1 |
| WIRED AI | ok 10 | 2 |
| Simon Willison | ok 30 | 4 |
| MarkTechPost | ok 10 | 0 |
| NVIDIA Blog | ok 18 | 0 |
| arXiv cs.AI | ok 910 | 910 |
| arXiv cs.LG | ok 950 | 950 |
| arXiv cs.CL | ok 419 | 419 |

*自动生成于 2026-12-23 12:41，共抓取 2336 条原始条目；其中 45 条附 agent 点评。*
