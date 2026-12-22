<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/header-dark.svg" />
  <img src=".github/assets/header-light.svg" alt="Daniel Vieira — AI Full Stack Engineer" width="880" />
</picture>

Construindo agentes de LLM que aguentam produção, e a stack inteira em volta deles.

[English](README.md) · Português

---

## O que eu faço

Eu construo sistemas de IA que passam da demo:

- agentes com harness fechado — policies, hooks, guardrails, evals
- RAG e recuperação que mantêm o custo por consulta sustentável
- a aplicação em volta do agente, do fluxo ao deploy

Meu trabalho fica onde **agentes, produto e confiabilidade em produção** se encontram.

---

## Foco atual

→ harness de agente  
→ MCP e uso de ferramentas  
→ custo e latência por consulta  
→ desenvolvimento assistido por IA que segue a arquitetura do time  

---

## Projetos

- [three-way-match](https://github.com/dv-dev1/three-way-match) — agente que confere nota fiscal, pedido de compra e recebimento. O modelo lê, regras em código decidem, uma pessoa resolve a divergência. LangGraph, FastAPI, Postgres, Next.js · [demo](https://three-way-match-three.vercel.app)
- [norma-rag](https://github.com/dv-dev1/norma-rag) — RAG sobre normas brasileiras de proteção de dados que cita o trecho exato, com quatro versões da busca comparadas em qualidade, custo e latência. pgvector, FastAPI, Next.js · [demo](https://norma-rag.vercel.app)
- [mcp-guard](https://github.com/dv-dev1/mcp-guard) — proxy para servidores MCP contra prompt injection: depois que o agente lê texto de terceiros, ação com efeito colateral precisa da aprovação de uma pessoa. Python, MCP

As demos usam documentos fictícios e leis públicas.

---

## Trajetória

- Engenheiro de IA Conversacional e Desenvolvedor Full Stack na Smartspace
- Atuei no time que levou o agendamento de exames de um hospital de grande porte de n8n para agente em código — as marcações concluídas passaram de ~120 para ~230 nos primeiros meses após a migração
- Reduzi em 99,3% o custo por consulta de um agente, de US$ 6,00 para US$ 0,04, com recuperação vetorial no lugar de um prompt de 600 mil tokens — [n8n-rag-catalog-optimizer](https://github.com/dv-dev1/n8n-rag-catalog-optimizer)
- Construí um pipeline design-to-bot que reduziu em 80% o ciclo de engenharia de um bot, do protótipo em Figma ao bot em produção
- Análise e Desenvolvimento de Sistemas (CST) no Unipê - Centro Universitário de João Pessoa

---

## Stack

Python · FastAPI · TypeScript · Node.js · React · Next.js  
LangChain · LangGraph · RAG · Pinecone · MCP · evals · Botpress · n8n  
PostgreSQL · MongoDB · Supabase · AWS · Docker  

---

## Filosofia

Um agente que demonstra bem e um agente que opera estão separados por uma coisa: o harness.
Eu prefiro entregar o segundo.

---

## Contato

- LinkedIn: https://www.linkedin.com/in/dv-dev/
- E-mail: danielvmacedog1@gmail.com
