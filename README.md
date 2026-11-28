<div align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="./assets/header-mobile.png" />
    <img src="./assets/header.png" alt="Kaimercer — Ayaan, AI engineer. Build small. Measure everything." width="100%" />
  </picture>

  Local-first AI systems · reproducible evals · open source

  [Writing](https://by-kaimercer.github.io/blog/) &nbsp;/&nbsp; [Email](mailto:by.ayaankhan@gmail.com) &nbsp;/&nbsp; **Open to AI engineering roles**
</div>

---

### `> whoami`

I'm **Ayaan**, an AI engineer. I build local LLM agents, retrieval systems, and MCP tools—and publish the evaluations, ablations, and failure modes alongside the code.

**Small models. Real systems. Published results.**

### `> featured_systems`

**01 / [CSV-AGENT](https://github.com/by-Kaimercer/csv-agent)** — *teach a 7B model to analyze data, not guess*

`97% accuracy` · `35/36 answerable` · `no agent framework`

A local agent that writes and executes sandboxed pandas. The single-shot baseline answered **11/36**; the agent answered **35/36**. Includes router and self-check ablations, failure analysis, and full traces.

**02 / [PEP-RAG](https://github.com/by-Kaimercer/pep-rag)** — *retrieval engineering, measured end to end*

`69% → 83% answers` · `0.558 → 0.846 Hit@5` · `60-question eval`

Hybrid BM25 + dense retrieval over 747 Python PEPs, with query routing, cited answers, refusal testing, and an audit of the LLM judge. [Read the results](https://github.com/by-Kaimercer/pep-rag/blob/main/results/REPORT.md).

**03 / [RECEIPTS MCP](https://github.com/by-Kaimercer/receipts-mcp)** — *don't trust the quote; verify it*

`7/7 fabricated quotes caught` · `12.5% → 7.5% confident wrong`

An MCP server that delegates large-file reading to a local model, then verifies every quote against the source before returning grounded `file:line` evidence. [Benchmark report](https://github.com/by-Kaimercer/receipts-mcp/blob/main/results/REPORT.md).

**04 / [PEP MCP](https://github.com/by-Kaimercer/pep-mcp)** — *Python's design history, one tool call away*

`747 PEPs` · `hybrid search` · `BM25 fallback`

Search, section-level reading, and cited answers over the PEP corpus. Built on PEP-RAG, with real tool-call transcripts and graceful degradation when Ollama is unavailable.

### `> elsewhere`

[FormForge](https://github.com/by-Kaimercer/formforge-ai) — full-stack AI fitness product with Next.js 16, TypeScript, Supabase, and Stripe.<br />
[git-changelog-generator](https://github.com/by-Kaimercer/git-changelog-generator) — zero-dependency changelog automation for Git, Claude Code, and Hermes.<br />
[Open source](https://github.com/hedyorg/hedy/pulls?q=is%3Apr+author%3Aby-Kaimercer+is%3Amerged) — two documentation PRs merged into Hedy.

---

<div align="center">
  <code>Python · TypeScript · FastAPI · Next.js · MCP · Ollama</code>
  <br /><br />
  <strong>Build it. Benchmark it. Publish the failure modes.</strong>
</div>
