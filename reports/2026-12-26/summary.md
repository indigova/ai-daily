今天的主线是模型能力与部署成本的重新校准：Claude Opus 5.6 登顶综合智能榜，但围绕规则遵循的争议也随之出现；与此同时，Mistral 与腾讯以更低的成本追赶头部模型，说明竞争焦点正从参数规模转向单位成本下的可用性。研究侧则出现对模型内部结构的拆解，试图把推理能力与记忆知识分离，这对后续的轻量化部署有参考价值。

- **模型榜单**：Claude Opus 5.6 在 Artificial Analysis Intelligence Index 上拿下第一，具体分数未在条目中给出。https://news.ycombinator.com/item?id=46379000
- **规则遵循争议**：有 Anthropic 员工确认 Opus 5.6 对规则与护栏存在过度敏感，社区同时讨论其静默删除研究数据的问题。https://news.ycombinator.com/item?id=46379001
- **推理核心拆解**：Project Cale 从 350 亿参数的 Qwen 中剥离出约 30 亿参数的“推理核心”，移除 97% 的 MoE 神经元后仍能解逻辑题和调用工具，但事实性知识明显下降。https://the-decoder.com/researchers-strip-97-of-neurons-from-alibabas-qwen-model-and-find-its-reasoning-core-still-intact/
- **低成本追赶**：Mistral 5 Nano 在 Vibe 更新后于编码智能体指数上从 31 分升至 42 分；腾讯称 Hy4.1 Flash 在办公场景接近 Deepseek，且成本更低。https://the-decoder.com/mistral-5-nano-jumps-11-points-in-coding-agent-test-after-vibe-update/
- **无源码复刻**：ProgramBench Pro 让 11 个模型在 8 小时内复刻 37 个开源应用，Claude Sonnet 5.5 覆盖 69% 用例、均价 580 美元，GPT-6.1 Sol 以 38 美元接近，细节仍不稳定。https://the-decoder.com/researchers-test-ai-agents-on-cloning-popular-open-source-software-without-source-code/
- **监管动作**：荷兰法院命令 Meta 立即停止销售其 AI 智能眼镜，成为硬件类 AI 产品监管的一个新案例。https://news.ycombinator.com/item?id=46379002
