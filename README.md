<div align="center">

# Hi, I'm Ayaan Khann

**I build AI systems that can be inspected, measured, and run locally.**

Python · TypeScript · LLM agents · RAG · MCP

[Read my blog](https://by-kaimercer.github.io/blog/) · Open to AI engineering roles

</div>

## What I build

I'm an AI builder in India working on local LLM agents, retrieval systems, and MCP tools. I care about the parts demos leave out: reproducible evaluations, verifiable evidence, and documented failure modes. I also build full-stack products with Next.js and TypeScript.

## Selected work

### [csv-agent](https://github.com/by-Kaimercer/csv-agent)

A local 7B data-analysis agent that writes and executes sandboxed pandas, with no agent framework. On the committed benchmark, it answered **35/36 answerable questions correctly (97%)**, versus **11/36 (31%)** for a single-shot baseline. The README includes the router and self-check ablations, failure analysis, and full traces.

[Benchmark results](https://github.com/by-Kaimercer/csv-agent/blob/main/results/eval.json) · [What the numbers say](https://github.com/by-Kaimercer/csv-agent#what-the-numbers-say)

### [PEP-RAG](https://github.com/by-Kaimercer/pep-rag)

Grounded question answering over 747 Python Enhancement Proposals using hybrid BM25 + dense retrieval and PEP-number routing. Across the same 60-question evaluation, answer accuracy improved from **69.2% to 82.7%**, while retrieval Hit@5 improved from **0.558 to 0.846**. Includes ablations, refusal testing, and an audit of the LLM judge.

[Evaluation report](https://github.com/by-Kaimercer/pep-rag/blob/main/results/REPORT.md) · [Retrieval and generation results](https://github.com/by-Kaimercer/pep-rag/tree/main/results)

### [Receipts MCP](https://github.com/by-Kaimercer/receipts-mcp)

An MCP server that delegates large-file reading to a local model, then verifies every returned quote against the source before giving Claude a grounded answer with `file:line` evidence. In its 40-question benchmark, **confident wrong answers fell from 12.5% to 7.5%**, and **all 7 fabricated quotes were rejected**.

[Benchmark report](https://github.com/by-Kaimercer/receipts-mcp/blob/main/results/REPORT.md) · [How verification works](https://github.com/by-Kaimercer/receipts-mcp#how-verification-works)

### [PEP MCP](https://github.com/by-Kaimercer/pep-mcp)

An MCP interface to PEP-RAG with search, section-level reading, and cited answers over all 747 PEPs. Hybrid retrieval degrades to BM25 when Ollama is unavailable, and the README includes real tool-call transcripts and known limitations.

[Example tool calls](https://github.com/by-Kaimercer/pep-mcp#example-transcript) · [Test output](https://github.com/by-Kaimercer/pep-mcp/blob/main/test_output.txt)

## Also building

- **[FormForge](https://github.com/by-Kaimercer/formforge-ai)** — full-stack AI fitness product built with Next.js 16, TypeScript, Supabase, and Stripe; includes a no-key demo mode.
- **[git-changelog-generator](https://github.com/by-Kaimercer/git-changelog-generator)** — zero-dependency Bash script and agent skill for categorized changelogs. [Sample output](https://github.com/by-Kaimercer/git-changelog-generator/blob/main/SAMPLE-CHANGELOG.md).
- **[Blog](https://by-kaimercer.github.io/blog/)** — notes on AI, engineering, and building, deployed with GitHub Pages.

## Open source

Two documentation PRs merged into [Hedy](https://github.com/hedyorg/hedy), a gradual programming language for teaching children to code: [#6649](https://github.com/hedyorg/hedy/pull/6649) and [#6651](https://github.com/hedyorg/hedy/pull/6651).

## Tools I use

`Python` `TypeScript` `pandas` `NumPy` `FastAPI` `Next.js` `React` `MCP` `Ollama` `Supabase` `Git` `Docker`

I prefer small inspectable systems, reproducible benchmarks, and READMEs that document limitations as well as results.
