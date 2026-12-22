<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/header-dark.svg" />
  <img src=".github/assets/header-light.svg" alt="Daniel Vieira — AI Full Stack Engineer" width="880" />
</picture>

<img src=".github/assets/terminal.svg" alt="Terminal: cost per query cut 99.3%, focus on agent harnesses and MCP, stack Python, FastAPI, LangGraph, Pinecone, Next.js, AWS" width="880" />

Building LLM agents that survive production, and the full stack around them.

---

## What I do

I build AI systems that go past the demo:

- agents with a closed harness — policies, hooks, guardrails, evals
- RAG and retrieval that keeps the cost per query survivable
- the application around the agent, from the flow to the deploy

My work sits where **agents, product and production reliability** meet.

---

## Current focus

→ agent harnesses  
→ MCP and tool use  
→ cost and latency per query  
→ AI-assisted development that follows the team's architecture  

---

## Projects

- [three-way-match](https://github.com/dv-dev1/three-way-match) — agent that checks an invoice against the purchase order and the goods receipt. The model reads, rules in code decide, a person settles the mismatch. LangGraph, FastAPI, Postgres, Next.js · [demo](https://three-way-match-three.vercel.app)
- [norma-rag](https://github.com/dv-dev1/norma-rag) — RAG over Brazilian data protection rules that cites the exact passage, with four versions of the search compared on quality, cost and latency. pgvector, FastAPI, Next.js · [demo](https://norma-rag.vercel.app)
- [mcp-guard](https://github.com/dv-dev1/mcp-guard) — proxy for MCP servers against prompt injection: after the agent reads text from a stranger, an action with a side effect needs a person's approval. Python, MCP

The demos use fictional documents and public laws.

---

## Background

- Conversational AI Engineer and Full Stack Developer at Smartspace
- Worked on the team that moved a large hospital's exam scheduling from n8n to an agent in code — completed bookings went from ~120 to ~230 in the first months after the migration
- Cut an agent's cost per query by 99.3%, from US$ 6.00 to US$ 0.04, with retrieval over Pinecone in place of a 600k-token prompt — [n8n-rag-catalog-optimizer](https://github.com/dv-dev1/n8n-rag-catalog-optimizer)
- Built a design-to-bot pipeline that cut a bot's engineering cycle by 80%, from Figma prototype to production bot
- Systems Analysis and Development (CST) at Unipê - Centro Universitário de João Pessoa

---

## Stack

Python · FastAPI · TypeScript · Node.js · React · Next.js  
LangChain · LangGraph · RAG · Pinecone · MCP · evals · Botpress · n8n  
PostgreSQL · MongoDB · Supabase · AWS · Docker  

---

## Philosophy

An agent that demos well and an agent that operates are separated by one thing: the harness.
I would rather ship the second one.

---

## Contact

- LinkedIn: https://www.linkedin.com/in/dv-dev/
- Email: danielvmacedog1@gmail.com
