# Notion's Sarah Sachs & Simon Last on Custom Agents, Evals, and the Future of Work

**Channel:** Latent Space · **Duration:** 1:25:37 · **Watch:** [youtube.com/watch?v=ATt7QJgt-2k](https://www.youtube.com/watch?v=ATt7QJgt-2k)

> Latent Space's Alessio and Swyx interview Notion's Sarah Sachs (who manages the ~50-person core AI capabilities team) and co-founder Simon Last about the launch of Custom Agents. The two walk through four-plus rebuilds of Notion's agent harness since late 2022, why they replaced fewshot prompts with tool-driven progressive disclosure, how a dedicated eval team ("model behavior engineers") drives development, and the design tradeoffs behind Custom Agents' "Flippy" chat-first setup UX. They also cover MCP vs. CLI, usage-based credit pricing, why Notion isn't training its own frontier model, retrieval rebuilt for agents, and Meeting Notes as a data-capture flywheel.

---

## Introduction and launching Notion Custom Agents [00:00](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=0s)

The episode opens with a cold-open montage of Simon and Sarah staking out their positions on MCP, CLIs, and Notion's role as a system of record — topics the full conversation will expand on. Hosts Alessio (Kernel Labs) and Swyx (Latent Space) then welcome the two from Notion and congratulate them on the recent Custom Agents launch.

Sarah frames Custom Agents as Notion's most successful launch ever in terms of free trials and conversions, helped by making it free for three months. She credits the team's culture of shipping behind the point of obvious user understanding — "people just get AI tools now" — and notes they already have two or three milestones queued behind the launch because you can't let yourself get complacent.

- [00:00](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=0s) — Cold open from **Simon**: bullish on CLIs but still bullish on MCP for narrow, tightly-permissioned agents — MCP's permission model is strong because "all you can do is call the tools."
- [00:18](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=18s) — **Sarah:** Notion commits to MCP as long as other people use MCPs — "Notion is dedicated to being the best system of record for where people do their enterprise work."
- [01:32](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=92s) — Alessio (Kernel Labs) and Swyx (Latent Space) introduce guests Simon Last and Sarah Sachs from Notion.
- [01:50](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=110s) — **Sarah:** Custom Agents was Notion's most successful launch ever for free trials and conversions; making it free for 3 months helped.

## Why Notion rebuilt agents four or five times [1:17](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=77s)

Simon explains that Custom Agents is the fourth or fifth rebuild of Notion's agent — they first tried to build this when GPT-4 came out in late 2022, before function calling existed as a concept. At that stage Notion partnered with both Anthropic and OpenAI trying to fine-tune tool-calling models on Notion functions, but "the models were just too dumb and the context was too short."

The breakthrough was Claude Sonnet 3.6/3.7 in early 2025 — that unlocked Notion's first shipped agent. Custom Agents took even longer than the main agent because it runs in the background, so the reliability bar is much higher. Sarah flags the permissioning problem as the other thing that took "multiple swings": a Custom Agent shared in a Slack channel with group X that also has access to docs surfaced to group Y creates an intersection of permissions that administrators need to understand cleanly.

- [02:32](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=152s) — **Simon:** Custom Agents is the fourth or fifth rebuild; Notion has been trying to ship this since late 2022 with GPT-4.
- [03:03](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=183s) — **Simon:** Before function calling existed, they tried to fine-tune a tool-calling model on Notion functions with Fireworks and partnered with Anthropic and OpenAI — "the models were just too dumb and context length was too short."
- [04:05](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=245s) — **Simon:** The real unlock was **Claude Sonnet 3.6/3.7** in early 2025 — that's when Notion shipped its first agent. Custom Agents took longer because it runs in the background and needed much higher reliability.
- [04:35](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=275s) — The product problem that took "multiple swings": permissioning across Slack channels with X group of people and docs surfaced to Y group where X∩Y may not be the whole.

## Building for where models are going, not just where they are [3:35](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=215s)

Sarah and Simon describe Notion's portfolio strategy for AI development: ship useful things now, maintain what's shipped, and always keep a few "a little bit crazy" projects aimed at where models are going. Simon surfaces two bets he's personally excited about — coding agents as the kernel of AGI ("everything is a coding agent"), and the "software factory" idea of an automated dev workflow where multiple agents collaborate on a codebase.

Sarah reframes Alessio's "why did this take so long" question as a question of skill: knowing when you're swimming upstream against model capabilities (stop) versus when the infrastructure or data surface is the real blocker (push harder), and then knowing which direction the river is actually flowing so you can build ahead of the wave.

- [05:37](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=337s) — **Simon:** Portfolio approach — ship solid things, maintain what's shipped, always have "a few projects that are a little bit crazy" aimed at where models are going.
- [06:07](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=367s) — **Simon's two AGI bets:** (1) coding agents are the kernel AGI — "everything is a coding agent" — and (2) the **"software factory"**: an automated workflow for developing, debugging, merging, reviewing, maintaining a codebase with multiple agents inside.
- [07:08](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=428s) — **Sarah's two skills for frontier capabilities:** (1) don't swim upstream against model capabilities, (2) figure out which direction the river is flowing and start building for it before it's ready.

## The Agent Lab thesis, wrappers, and product intuition [5:32](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=332s)

Sarah says she uses Swyx's "Agent Lab" thesis as a recruiting tool — she has it in her Chrome autofill and sends it to candidates who wonder why they should work at Notion rather than OpenAI. The pitch: agent labs like Notion aren't just wrappers; their expertise is in the user-collaboration problem that raw model access can't solve.

Simon's analogy for this is Datadog on AWS. Datadog couldn't exist without cloud storage, and AWS even has a CloudWatch product, but Datadog is the expert on how engineering teams actually want observability. Notion holds the same position for collaboration: the models and the platform can change underneath, but the expertise is in knowing what users need from the collaboration layer itself.

- [08:39](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=519s) — **Sarah** shows Swyx's "Agent Lab" thesis to candidates — she has it in her Chrome autofill. "It's not just a wrapper."
- [09:09](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=549s) — The **Datadog/AWS analogy:** Datadog can't exist without AWS, but it's the expert on observability. Notion is the expert on how people collaborate — "regardless of the tools we use."

## User journeys, leadership, and low-ego AI teams [8:07](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=487s)

Sarah is explicit that the biggest failure mode of an AI team is optimizing for "cool tools" instead of user journeys. Notion's discipline against this is concrete — every Friday the team reviews the P99 worst Custom Agent transcripts by token consumption and cuts whatever isn't working. Core journeys like email triage have to work before the team gets to chase exciting capabilities.

Her model of AI leadership is decidedly non-hierarchical: almost all of Notion's best AI ideas come from prototypes built by engineers who saw a user problem, and leadership's job is to protect that rather than gatekeep it through product-director approval. The second rule is to build a team that's comfortable deleting its own code — she credits Notion's pre-existing culture (set by Simon and co-founder Ivan) for not producing design docs as promotion packets.

- [10:43](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=643s) — **Sarah:** Biggest failure mode is chasing "cool tools" instead of user journeys. Every Friday the team reviews **P99 token-exhaustive Custom Agent transcripts** and cuts tasks that don't work (e.g. email triaging must work).
- [12:14](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=734s) — **Sarah on AI leadership:** Her job isn't to be the ideas person — "almost all of our best ideas come from prototypes from people who had a cool idea because they saw a user problem."
- [13:16](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=796s) — Second rule of AI engineering leadership: build a team comfortable deleting their own code — "doesn't write design docs because they think it's their promotion packet."

## The Simon Vortex, hackathons, and bringing security in early [13:16](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=796s)

Simon's prototyping mode has its own internal name: "the Simon Vortex." It's a skunkworks-style rotation where senior engineers cycle in and out for high-velocity work, with management boundaries kept deliberately loose ("you report to him but work for her"). New hires who care about org boundaries wash out fast — the culture is designed to form structure after shipping, not before.

Company-wide hackathons serve a different purpose: uplift for the rest of the company. The most recent one had everyone build their own agentic tool-calling loop from scratch following an Every blog post, and pick their favorite coding agent (Claude Code being a popular choice). Sarah — drawing on her background at Robinhood — insists that security and compliance review be the *first* partner involved on anything new, not a late-stage gate, because early involvement actually speeds things up and yields better products.

- [14:47](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=887s) — **"The Simon Vortex":** a skunkworks-style rotation where senior engineers cycle in and out for high-velocity prototyping. Management boundaries are intentionally loose — "you report to him but work for her."
- [15:49](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=949s) — Company-wide hackathons — last one had everyone build their own agentic tool-calling loop from scratch following an "Every" blog post, and use Claude Code or another coding agent.
- [16:19](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=979s) — **Security review is the first team brought in** on anything new because skipping it causes friction later — Sarah's Robinhood background shaped this.

## Team structure, demos over memos, and building for agents [16:39](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=999s)

Sarah breaks down the team: ~50 engineers on core AI capabilities and infrastructure, another 30–40 on packaging teams (corner chat, Custom Agents, Meeting Notes), and then every product team at Notion owns the agent-facing version of their own surface. The editor team that built CRDTs for offline mode is also the team that handles two agents editing competing blocks. The SQL-engine team owns how the agent runs SQL queries performantly. The core claim: over time most Notion traffic will come from agents, not humans, so every product engineer is already building for both.

Brian Leven, a designer on the team, evangelized the internal phrase "demos over memos." The design team ships full working prototypes from a shared repo of helper components rather than mocks; for engineers, the bar for a prototype is "a feature flag that actually works." Sarah flags the flip side: if anything can be demoed, PMs and designers need stronger conviction to focus the work on tall towers rather than flat hills.

- [17:49](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=1069s) — **Team sizes:** ~50 on core AI capabilities/infra, another 30-40 on packaging teams (corner chat, Custom Agents, Meeting Notes). Every product-service team owns the tools the agent uses (editor team owns agent-block editing; SQL team owns SQL tool calls).
- [18:50](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=1130s) — **"Over time the majority of our traffic will come from agents, not humans"** — every product engineer is tasked with making things work for both.
- [19:52](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=1192s) — **Design team** ships full working prototypes from a shared repo of helper components — not mocks. For engineers, "a prototype is a feature flag that actually works."
- [20:23](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=1223s) — Brian Leven's **"demos over memos"** philosophy — but puts pressure on PMs to have strong conviction about which journey to pursue.

## Evals, Notion's Last Exam, and the Model Behavior Engineer role [20:25](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=1225s)

Sarah describes Notion's three-tier eval system: regression tests that live in CI and must pass within stochastic error bounds; launch-quality evals that need to hit 80–90% on user journeys; and "frontier" or headroom evals that Notion deliberately sets so the team passes only ~30%. The frontier tier exists because their standard evals had saturated — they had nothing substantive to tell partner labs about which direction the river was flowing. They now have full-time staff (a data scientist, a model behavior engineer, and an evals engineer) dedicated to what Sarah calls "Notion's Last Exam."

Swyx's spicy question about "secret degradation" gets a direct answer: same-named models served through different vendors (first-party vs. Bedrock vs. Azure) don't all produce the same quality. Labs have also shipped models Notion didn't want — pre-release snapshots change between what Notion signed off on and what ships — and Notion's feedback (enterprise-focused, not coding-agent-focused) has moved labs to re-cut snapshots. The Model Behavior Engineer role grew out of "data specialists" with linguistics backgrounds (a PhD dropout, a Stanford CompLit new grad) who originally just annotated Google Sheets.

- [22:53](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=1373s) — **Three eval tiers:** regression tests in CI, launch-quality evals (80-90% pass for user journeys), and **frontier/headroom evals aimed at 30% pass rate**.
- [23:53](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=1433s) — **Swyx's "secret degradation" question:** Sarah confirms same model name through different vendors (first-party vs Bedrock vs Azure) produces different quality — they see regressions labs ship that weren't the snapshot Notion wanted.
- [25:54](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=1554s) — **"Saying evals is like saying testing"** — it's not just unit tests. Notion has regression tests, launch report cards, and a frontier eval called **Notion's Last Exam** with a full-time data scientist, MBE, and evals engineer.
- [27:25](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=1645s) — **Model Behavior Engineer (MBE):** started as "data specialists" — a linguistics PhD dropout and Stanford CompLit new grad looking through Google Sheets saying "yes/no, good/bad." Now they build agents that write evals and LLM judges.

## Evals as an agent harness and the changing role of software engineers [27:37](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=1657s)

Simon's recent push is to treat the eval system itself as an agent harness: an agent should end-to-end download a dataset, run an eval, inspect failures, and implement fixes, with a human observing the outer loop. It should work with any coding agent — "it's just CLI tools" — and the supervision doesn't have to come from software engineers, since a lot of it is UXR-style work.

Alessio asks whether one day there will be no software engineers at Notion. Simon reframes: humans are gradually moving up the abstraction ladder — from typing code, to autocomplete, to filling agents, to longer-range agents that debug, verify, and ship PRs. The human job becomes observing and maintaining the outer system. Sarah says every Notion engineer went through an "identity crisis" this past summer, realizing their ability to write code matters less than their ability to delegate and context-switch across agents.

- [28:58](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=1738s) — **Simon:** Treat the eval system as an agent harness — an agent should end-to-end download the dataset, run an eval, iterate on failure, debug, and implement a fix. "Just turn it into a coding agent problem."
- [29:50](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=1790s) — Supervision of evals doesn't have to come from software engineers — "a lot of it is UXR."
- [30:01](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=1801s) — **Spicy question — a day there are no software engineers at Notion?** Simon reframes: humans are moving up the abstraction ladder, from typing code to observing and maintaining the outer system.
- [31:01](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=1861s) — **Sarah:** Every Notion engineer went through an "identity crisis" this summer — their ability to write code matters less than their ability to delegate and context-switch.

## The software factory: specs, verification, and agent workflows [30:42](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=1842s)

Simon has two non-negotiables for what he calls the software factory. First, a specification layer — markdown files committed to the repo work fine, though he notes (only half-joking) that a database of Notion pages is the natural home for specs. Second, a deep self-verification and testing layer so the agent can judge its own work.

The rest is workflow design: how bugs flow into the system, whether a sub-agent handles them, how a PR gets created and reviewed and merged. Notion is exploring "a lot of different ideas" here — the goal is minimal human intervention while preserving the invariants that matter.

- [32:01](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=1921s) — **Simon on software factory design:** two non-negotiables — a specification layer (markdown files work; databases of Notion pages are the natural home) and a deep self-verification/testing layer.

## Live demo: a custom agent for coworking space applications [32:18](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=1938s)

Alessio does a live demo of a Custom Agent he built for Kernel Labs — the coworking space the podcast records from — to triage tenant applications. He spent about 15 minutes setting it up. The agent creates its own Notion database, ingests applications arriving by email, and enriches each profile using web search. Before building this, the workflow was: receive email, look up the person, decide whether to reply, reply, wait, reply again.

A fun aside: the agent named itself "Resilient Collector." Simon confirms that's a deterministic Mad Libs-style random name generator in Custom Agents, though once an agent is set up via AI it can rename itself.

- [33:34](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2014s) — **Alessio demos** a Custom Agent he built for Kernel Labs to triage coworking-space tenant applications — took ~15 minutes to set up. Agent creates its own Notion database, ingests applications via email, enriches profiles with web search.
- [34:36](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2076s) — Fun aside: the agent picked its own name ("Resilient Collector") from a deterministic Mad Libs-style generator. Agents created via setup can later rename themselves.

## Composing agents, manager agents, and memory as pages [35:08](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2108s)

Sarah says Notion's biggest internal Custom Agents use case is bug triage — an agent sitting in a Slack channel with a routing constitution that decides which team owns a bug, creates a task in the right database, and posts back to Slack. "It's not replacing people, it's replacing processes."

Simon lays out two composition patterns. Decoupled: one agent writes to a shared database, another watches and acts. Coupled (shipping next week): in agent settings you can explicitly grant permission to invoke another agent. He recounts an internal story — a go-to-market person built 30+ Custom Agents doing things like customer research and feedback triage, ended up with 70+ daily notifications, so they added a manager agent over the top. That manager observes the sub-agents, debugs them, and surfaces only the things that actually need human attention, cutting the notification count to about five. Memory works the same way — Notion has no separate memory primitive; a "memory" is just a page or database the agent (and humans) can edit.

- [35:37](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2137s) — **Sarah:** Biggest internal use case is **bug triage** — a Custom Agent in Slack routes messages by team, creates tasks, posts back. "It's not replacing people, it's replacing processes."
- [36:37](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2197s) — **Two ways to compose agents:** decoupled via shared databases (one writes, another watches), or coupled — **shipping next week: one agent can invoke another directly**.
- [37:38](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2258s) — **Simon's "manager agent" pattern:** a go-to-market person built 30+ Custom Agents and was getting 70+ daily notifications. A manager agent sitting over them cut that to ~5 and debugs the sub-agents.
- [38:38](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2318s) — **Memory = pages.** Notion has no built-in memory concept — you just give an agent a page or database it can edit. Humans can edit it too.

## Notion Mail, Gmail, native integrations, and tools [38:15](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2295s)

You don't have to use Notion Mail to get a mail-triage agent — Gmail works too. Sarah frames the general pattern: for native integrations (Slack, Mail, Calendar) Notion builds the tools itself so the internal team can hand-tune them for latency and quality and own that quality end-to-end. Third-party integrations go through MCP when the shape is right.

- [40:08](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2408s) — You don't need Notion Mail to use Notion's mail agent — Gmail works too. Native integrations (Slack, Mail, Calendar) let Notion build tools hand-tuned for latency and quality; third parties go through MCP.

## MCP vs CLI and the cost of capability [39:43](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2383s)

Simon lays out the case for CLIs: they inherit the power of the terminal environment (pagination, grep, file reads), they provide inherent progressive disclosure via help commands, and crucially they self-bootstrap — if something breaks, the agent can fix it in the same environment where it ran the tool. He points to a tweet about an agent without a browser that wrote its own Chromium wrapper in 100 lines and debugged it when it failed. By contrast, when Chrome DevTools MCP transport breaks, the agent has no way to repair its browser — it's just gone.

The counter-case for MCP: narrow, tightly-permissioned agents that don't need a full coding runtime. "MCP inherently has a really strong permission model — all you can do is call the tools." CLIs introduce hard new problems around API token handling and re-encryption. Sarah adds an economic lens: for Custom Agents priced on usage, forcing a language model to make deterministic third-party API calls is wasteful — the token cost repeats outside the cache window every time. Better to let the agent call a CLI deterministically once.

- [41:08](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2468s) — **Simon's case for CLIs:** terminal environment gives extra power (paginate, filter), inherent progressive disclosure (help commands), and self-bootstrapping — if a tool breaks the agent can fix itself in the same environment.
- [41:38](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2498s) — **Example:** a tweet Simon saw — an agent without a browser wrote its own Chromium wrapper in 100 lines. By contrast, Chrome DevTools MCP transport gets messed up and the agent has no way to fix it.
- [42:40](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2560s) — **Counter-case for MCP:** narrow lightweight agents where you don't want a full coding runtime, and where tight permissioning matters — "MCP is just the dumb simple thing that works."
- [44:12](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2652s) — **Sarah on pricing alignment:** needing a language model to execute deterministic third-party API calls is wasteful. Custom Agents use usage-based pricing, so "constantly paying token fees outside the cache window is bad business."

## When Notion uses MCP vs building its own integrations [44:13](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2653s)

Search is the biggest case of Notion deliberately not using MCP. Slack, Linear, Jira, and Notion search are all implemented in-house rather than routed through the vendors' search MCPs, because Notion's "agentic find" is too load-bearing to the agent's trajectory to hand over. Linear and GitHub integrations do use MCP; Slack, Mail, and Calendar are native and heavily hand-tuned.

Simon's framing: there's no real conflict between these approaches, just different layers of the stack. MCP is the open protocol for long-tail tool access. Triggers had to be custom-built because "there's no trigger protocol." Notion has its own internal abstraction for what a tool is, what an agent is, what a completion call is — MCP is one type of integration within that abstraction.

- [45:42](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2742s) — **Search is Notion's biggest case of not using MCP.** Slack, Linear, Jira, and Notion search are all built in-house — Notion's agentic find is too critical to hand off. Linear and GitHub go through MCP; Slack, Mail, Calendar are native.
- [47:15](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2835s) — MCP handles long-tail tool access via an open protocol; triggers had to be built in-house because "there's no trigger protocol."

## The history of Notion's agent harness rebuilds [47:43](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2863s)

Swyx pushes Simon for the full archaeology. Rebuild one (late 2022) was a coding agent — "everything is JavaScript, we'll just give it JavaScript APIs." It failed because models at the time couldn't write code. Rebuild two was a custom XML tool-calling framework built before function calling existed, with a lossless mapping to Notion's internal block format. It failed because the model didn't know that XML and had to be prompted into it every turn. Rebuild three replaced it with Notion-flavored markdown — lossy but simple, because models already know markdown.

Rebuild four was the database layer: scrapping Notion API's JSON query format in favor of SQL over Notion's underlying SQLite clusters (the company had already done the SQLite work separately). The core lesson Simon draws from this arc is "give models what they want" — don't expose the model to any complexity about your system that isn't necessary. Rebuild five moved away from fewshot prompting entirely to pure tool definitions — "they just instruction-follow really well now."

The current shift is progressive disclosure for a large tool inventory. Their previous harness was sending thousands of tokens on a simple "hello," and adding any new tool could nerf the whole agent by causing over-calls. The fix lets teams own their own tools without all edits bottlenecking through a central prompt file. A fun failure mode along the way: two tools with the same name caused Anthropic Sonnet to crash, while OpenAI GPT-5.2 figured it out — discovered accidentally by a support engineer.

- [49:17](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2957s) — **Rebuild 1 (late 2022):** a coding agent — "everything is JavaScript, we'll give it JavaScript APIs." Failed because models were bad at writing code.
- [49:48](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=2988s) — **Rebuild 2:** custom XML tool-calling before tool-calling existed, built around a lossless notion-block XML format. Failed because "the model didn't know the XML format" and you had to prompt it in.
- [50:18](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=3018s) — **Rebuild 3 — "Notion-flavored markdown":** simple markdown at the core with optional enhancements, lossy but usable. Worked because models know markdown.
- [50:48](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=3048s) — **Rebuild 4 — SQLite everywhere:** scrapped Notion API's JSON query format for SQL over the underlying SQLite clusters. "Models are super good at that." The lesson: **"give models what they want"** — don't expose them to your internal system's complexity.
- [52:54](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=3174s) — **Rebuild 5:** moved from fewshot prompting to tool definitions. "They just instruction-follow really well now."
- [53:25](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=3205s) — **Current big shift — progressive disclosure:** the old harness sent thousands of tokens on "hello." Worse, any engineer's new tool could nerf the whole model by causing over-calling. New harness lets teams distribute tool ownership.
- [54:56](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=3296s) — **Bug story:** two tools with the same name — Anthropic Sonnet crashed; OpenAI GPT-5.2 figured it out. Surfaced by an SE.

## Power users, public tools, and the setup agent [55:35](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=3335s)

The latest Notion agent exposes over 100 tools, and Notion lists them publicly — "we don't think our system prompt is our secret sauce." Simon's view: operators of a power tool need to be able to interrogate how the system works, which means knowing what the tools are and how to prompt them. An internal phrase captures the design stance: "teach at the top of the class."

Sarah reinforces this more bluntly: they explicitly don't try to make Custom Agents easy for everyone, because abstracting too much nerfs the agent's capability. The team aligned on this during the build week — a "couple Slack messages" alignment moment that let them move faster because they stopped trying to serve a user they weren't actually building for.

- [56:30](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=3390s) — The latest agent (shipping in Custom Agents in a week or so) has **over 100 tools**. Tools are publicly listable — "we don't think our system prompt is our secret sauce."
- [57:00](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=3420s) — Internal phrase: **"teach at the top of the class."** Custom Agents is a power tool — operators need to interrogate it, know the tools, know how to prompt it.
- [57:30](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=3450s) — **Sarah:** They explicitly don't try to make it easy for everyone — abstracting too much nerfs the agent's capability. A turning-point alignment during the build.

## Self-fixing agents, permissions, and "Flippy" [58:01](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=3481s)

Custom Agents set themselves up. When a user asks for a system prompt, the agent itself generates one using its own setup tools; when something fails later, the user can ask why and the agent updates its own instructions. This creates a permission puzzle — by default a Custom Agent has zero permissions and the user has to grant them explicitly, which is how you can trust it to run in the background ("it reads my email but can't send"). Self-modifying permissions would break that trust, so Notion shipped a synchronous "admin mode" chat that confirms before making changes.

The other design bet was "Flippy" — making the editing chat and the using chat the same interface. Notion flipped the UX so chat is the main view and settings becomes a side panel that previews the agent's own changes to itself. This delayed the launch by about a month and meant re-training early adopters who were used to the old settings-first flow, but the team was unanimous that it was worth it.

- [58:30](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=3510s) — **Custom Agents set themselves up.** When you ask for a system prompt, the agent itself generates it. If something fails, you can ask why and it updates its own instructions.
- [59:31](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=3571s) — **Permission problem:** by default a Custom Agent has zero permissions — you explicitly grant them so you can trust "it reads my email but can't send email." Self-fixing would break that — so admin mode is a synchronous chat that confirms before changes.
- [1:00:02](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=3602s) — **"Flippy":** the editing chat and the using chat are the same interface. Notion flipped the UX so the main view is chat; settings is a side panel that previews agent-made changes. **This delayed the launch by ~a month** but the team aligned that "you have to chat with it to set it up."

## Pricing, credits, and choosing the right model automatically [1:01:13](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=3673s)

Sarah explains why Notion abstracted above tokens: tokens alone don't price correctly when fine-tuned open-source models run on GPUs, web search costs a flat fee, and sandboxes or priority/async tiers change the economics. Credits let Notion bundle this into enterprise credit-pack discounts so the sales motion works cleanly. Alessio pushes on whether all tokens should be priced equally — updating a recipe doc versus drafting a VC email are obviously not the same value — but Sarah says the market isn't there, and Notion's own attempt to price by agent-run just collapsed back into token throughput.

Usage-based pricing makes agentic autofill viable at all: if every database-cell autofill ran on Opus, "it would bankrupt the company." So Notion gives high-end users an outlet to pay for more without loading that cost onto the low end. The product nudges users in-flight — there's a hover explaining when a configuration is expensive. And Sarah makes clear that "Auto" is not Notion's cheapest-dumbest model — it's best-fit-per-task. "Every agent lab has an Auto." Notion isn't using Auto as a margin maker; it's the robo-advisor for picking the right model for each task.

- [1:03:04](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=3784s) — **Why credits above tokens:** fine-tuned open-source models run on GPUs, web search is priced differently, sandboxes are different again. The abstraction also accounts for priority/async tier and cache-rate differences.
- [1:04:06](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=3846s) — **Alessio:** "All tokens aren't made equal" — asking to update a recipe doc vs. draft a VC email should cost differently. **Sarah:** market isn't there yet; Notion tried charging per agent-run and it just mapped back to token throughput anyway.
- [1:05:06](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=3906s) — Usage-based pricing makes agentic autofill viable — "if every database cell ran Opus it would bankrupt the company." Gives high-end users an outlet without cost-dumping on the low end.
- [1:06:07](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=3967s) — **Hover nudges in-product** tell users when their config is expensive — people don't care about speed for async custom agents, so the lever is economic.
- [1:06:38](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=3998s) — **"Auto" is not the cheapest dumbest model** — it's best-fit-per-task. "Every agent lab has an auto." Notion isn't using auto as a margin maker; majority of tasks aren't Opus-level.

## Why Notion isn't training its own frontier model [1:09:01](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=4141s)

Sarah frames the core incentive difference: unlike a lab, Notion isn't incentivized to maximize your token use. Often the right tool for the job is writing code and not using an agent at all. The gap she sees in today's model market is the middle of the intelligence/price/latency triangle — "no-man's-land" where the smaller models (Haiku, Nano) haven't caught up to where reasoning models were six months ago. Labs aren't incentivized to fill that middle because they're competing to be the cheapest *or* the most capable. Notion offers open-source models (MiniMax, others), collaborating on Notion's Last Exam to nudge them toward enterprise tasks.

Simon says the training angle he's actually interested in isn't one big Notion-trained frontier model — it's per-enterprise fine-tuning so a model knows your company and your people. Some enterprise customers ask about this under ZDR terms. Notion does fine-tune and reinforce on its own capabilities where their data scientist and MBE identify a specific gap, but not on user data, and "you don't need that much data anyway."

Simon closes with a personal war story. Back when he did a lot of training, a 24/7 training cadence forced polyphasic-sleep-like hours; that habit went dormant and has now returned via coding agents ("before I go to bed I want the agents running, and I'm confident they won't be done by the time I wake up"). He once had a single coding-agent thread running for 17 days — a harness bug. The deeper point: Notion's tools change every day, so fine-tuning a model to use Notion's tools would be the wrong trade — 99% of the problems are bugs in tools, not training deficits. Fix the bug.

- [1:08:08](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=4088s) — **Sarah:** Notion is un-incentivized to maximize your token use — "the right tool for the job is often just writing code and not using an agent at all."
- [1:08:38](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=4118s) — **The middle of the intelligence-price-latency triangle is no-man's-land** — labs aren't incentivized to fill it, so Notion offers open-source models (MiniMax, others) collaborating on Notion's Last Exam to fill the gap.
- [1:10:10](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=4210s) — **Simon on training:** the interesting angle isn't one big model — it's per-enterprise fine-tuning so the model knows your company and people.
- [1:11:41](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=4301s) — Notion does fine-tune on its own capabilities where the MBE and data scientist identify capability gaps — but not on user data, and "you don't need that much data."
- [1:12:11](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=4331s) — **Simon's training war story:** 24/7 training runs forced polyphasic-sleep-like schedules. Coding agents brought that back — "before I go to bed the agents are running and I'm confident they won't be done by the time I wake up." Had a single coding-agent thread running for 17 days (harness bug).
- [1:13:42](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=4422s) — **Why not fine-tune on Notion's tools:** tools change every single day — retraining-per-tool-change is the wrong trade. 99% of problems are bugs in tools, not model-training problems. "Fix the bug."

## Retrieval, ranking, and search built for agents [1:14:07](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=4447s)

The majority of search traffic on Notion's AI-enabled plans now comes from agents, not humans. Agent queries are shaped differently — positional ranking matters less because agents consume a wider top-K window, but top-K retrieval and which snippet the agent receives matter much more. Notion is rethinking ranking explicitly for agent consumption patterns and hiring ranking-and-model-training engineers primarily on the ranking side.

The shape of the underlying content is also changing what gets indexed. Notion's setup-generator output breaks the nested-blocks model; Meeting Notes does too. Their current approach uses parallel fan-out — diverge a query into ~8 variants using the model for query diversity, then run them in parallel to maximize search coverage. Query generation and ranking are done by the same people, because they're the same problem — Notion calls the whole flow "agentic find." One practical takeaway: vector embedding selection matters less and less; that was a period of optimization but it's not the right level anymore.

- [1:15:13](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=4513s) — **Majority of search traffic on AI-enabled plans comes from agents, not humans.** Queries are structured differently — positional ranking matters less, top-K retrieval matters more.
- [1:16:43](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=4603s) — **Hiring ranking engineers and model-training engineers primarily for ranking.** Notion also has to reindex for new block shapes — the setup generator breaks the nested-blocks model; Meeting Notes does too.
- [1:17:13](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=4633s) — **Parallel-search fan-out:** diverge into 8 queries using the model for query diversity to maximize search space. Query-generation and ranking teams are the same people — "it's one journey, we call it agentic find."
- [1:18:14](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=4694s) — Vector embedding selection matters less and less — "that was a period of time but it's not the right level of optimization now."

## Meeting Notes as data capture and workflow automation [1:17:27](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=4647s)

Meeting Notes has become one of Notion's biggest growth levers — high virality and retention once users adopt it. Sarah uses every 1:1 as a Meeting Note and writes her own performance review off them: "if I didn't talk about it in my 1:1 with my manager, it probably wasn't relevant." It's also changed Notion's engineering investments — transcripts drove an explosion of content volume that forced the team to build compaction and long-context handling.

Her team runs meetings hands-off-keyboard. A Custom Agent does Slack and GitHub pre-reads into a meeting note before standup. After the meeting, a calendar-integrated agent files tasks for today or tomorrow and sends Slack follow-ups based on what was decided. The team's attention stays on "the root of the problem, not the bookkeeping around the problem."

A recent Meeting Notes upgrade: agentic summarization that @-mentions the right people referenced in the meeting, using a people-to-people similarity cache and per-person profiles to pick the most probable "Simon." Simon says he now gets pinged whenever someone references him in a meeting — which changes the social graph inside the company because he can now proactively reach out.

- [1:18:44](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=4724s) — Meeting Notes is one of Notion's biggest growth levers for virality and retention. Sarah uses every 1:1 as Meeting Notes and writes performance reviews off them — "a ton of signal on prioritization."
- [1:19:44](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=4784s) — Transcripts exploded content volume — drove Notion's work on compaction and long-form-context handling.
- [1:20:14](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=4814s) — **Sarah's team runs meetings hands-off-keyboard:** a Custom Agent does Slack/GitHub pre-reads before standup, a calendar-integrated agent files tasks and Slack follow-ups after.
- [1:20:44](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=4844s) — **New agentic summarization:** Meeting Notes @-mentions the right people referenced in a meeting using a people-to-people similarity cache and per-person profiles — "I get notifications whenever someone talks about me."

## Wearables, hardware, and Notion as the system of record [1:21:18](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=4878s)

Asked whether Notion would ship a hardware wearable, both say no — they'd partner with whoever builds one. Sarah sits in on demos from wearable startups who want Notion-backed CRM and context lookup (a wearable that greets you with the right context as you walk into a conference, for example). Simon notes the tradeoff: simple hardware has weaker permissioning, which makes it good for data capture but bad as the home for an agent with capabilities.

Sarah sharpens the framing: "Our job is not to build the best harness for agentic work — our job is to be the best place where people collaborate." Wearables can be the capture layer. Notion is where meeting notes live.

- [1:22:46](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=4966s) — **Would Notion ship a hardware wearable?** No — "we'd partner with whoever builds one." They see demos from wearable startups who want Notion-backed CRM/context lookup as users enter a conference, etc.
- [1:24:18](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=5058s) — **Sarah's framing:** "Our job is not to build the best harness for agentic work — our job is to be the best place where people collaborate." Wearables are data capture; Notion is where meeting notes live.

## Outro [1:23:45](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=5025s)

Swyx mentions that people have Notion tattoos and suggests a limited-run swag release. Sarah laughs that tattoos are "antithetical to our design principles" — Notion's actual swag has very few logos.

- [1:24:48](https://www.youtube.com/watch?v=ATt7QJgt-2k&t=5088s) — Swyx notes people have Notion tattoos — Sarah jokes that's "antithetical to our design principles" (understated swag with few logos).
