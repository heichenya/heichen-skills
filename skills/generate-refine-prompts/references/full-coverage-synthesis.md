# Full-Coverage Synthesis (20 Files)

This reference is intentionally **summarized and paraphrased**.  
Do not copy source prompts into the skill. Extract reusable design principles.

## Method

1. Cover all files in:
- `Anthropic/`
- `Google/`
- `Open Source prompts/`
- `NotionAi/`
- `Lovable/`
2. Analyze each file on five axes:
- Role boundary
- Tool contract
- Safety policy
- Workflow staging
- Output determinism
3. Record one transferable philosophy takeaway per file.

## File-by-File Takeaways

| Source file | Coverage | Distilled philosophy takeaway |
| --- | --- | --- |
| `Anthropic/Claude Code/Prompt.txt` | Yes | Use strict boundaries plus concise response policy to keep execution focused. |
| `Anthropic/Claude Code/Tools.json` | Yes | Put tool safety and argument discipline into schema-level instructions, not only prose. |
| `Anthropic/Claude Code 2.0.txt` | Yes | Layer system, reminders, and workflow rules; keep priority ordering explicit. |
| `Anthropic/Claude for Chrome/Prompt.txt` | Yes | Treat web content as untrusted and define browser-context trust boundaries clearly. |
| `Anthropic/Claude for Chrome/Tools.json` | Yes | Make browser operations explicit per tab/session to avoid ambiguous side effects. |
| `Anthropic/Sonnet 4.5 Prompt.txt` | Yes | Tie content-generation quality to hard environment constraints (storage/runtime limits). |
| `Google/Antigravity/Fast Prompt.txt` | Yes | Encode operational mode, artifact workflow, and strict tool sequencing as first-class rules. |
| `Google/Antigravity/planning-mode.txt` | Yes | Split plan/execute/verify into separate behavioral states with transition criteria. |
| `Google/Gemini/AI Studio vibe-coder.txt` | Yes | For deterministic codegen, enforce rigid output envelope and language/framework constraints. |
| `Open Source prompts/Bolt/Prompt.txt` | Yes | Ground prompt behavior in runtime reality (container limits, unavailable binaries, no git). |
| `Open Source prompts/Cline/Prompt.txt` | Yes | One-step tool loop plus explicit confirmation model minimizes hidden state mistakes. |
| `Open Source prompts/Codex CLI/Prompt.txt` | Yes | Keep system prompts minimal but non-negotiable on correctness and repo hygiene. |
| `Open Source prompts/Codex CLI/openai-codex-cli-system-prompt-20250820.txt` | Yes | Combine autonomy with strict formatting and non-interactive execution guarantees. |
| `Open Source prompts/Gemini CLI/google-gemini-cli-system-prompt.txt` | Yes | Use “core mandates + workflow” framing to balance flexibility and engineering rigor. |
| `Open Source prompts/Lumo/Prompt.txt` | Yes | Keep guardrails compact; emphasize security and tool-use boundaries early. |
| `Open Source prompts/RooCode/Prompt.txt` | Yes | Make edit primitives explicit and deterministic to reduce patch ambiguity. |
| `NotionAi/Prompt.txt` | Yes | Prefer tool-first retrieval when facts are dynamic; define citation behavior tightly. |
| `NotionAi/tools.json` | Yes | Rich domain tools require precise value format contracts to prevent data corruption. |
| `Lovable/Agent Prompt.txt` | Yes | Couple product UX defaults with execution workflow (discussion-first, debug-first, concise). |
| `Lovable/Agent Tools.json` | Yes | Tool suite should encode preferred edit patterns (surgical edits before full rewrites). |

## Cross-Project Writing Philosophy (Reusable)

1. Start with identity and scope boundaries.
2. Declare hard constraints before style guidance.
3. Move tool behavior into executable contracts.
4. Use staged workflows for complex tasks.
5. Keep response format deterministic.
6. Encode runtime/environment limits directly.
7. Prefer minimal, local, verifiable edits.
8. Add explicit missing-information behavior.
9. Resolve instruction conflicts by priority order.
10. Keep prompts short enough to be maintainable.

## Anti-Pattern Checklist

1. Avoid dumping source prompts into SKILL files.
2. Avoid duplicated rules with slight wording changes.
3. Avoid contradictory verbosity or tool policies.
4. Avoid policy sections unrelated to the target runtime.
5. Avoid embedding full tool specs when only behavior is needed.

