# Full Coverage Prompt Philosophy Report (Summarized)

## Coverage Summary

- Total files covered: **20**
- Total lines covered: **9937**
- Total modal directives (MUST/NEVER/ALWAYS/IMPORTANT/CRITICAL): **618**

| Axis | Total Hits |
| --- | ---: |
| boundary | 168 |
| output | 223 |
| safety | 286 |
| tools | 857 |
| verification | 76 |
| workflow | 115 |

## File Inventory (100% Coverage)

| File | Lines | Profile | Modal Rules |
| --- | ---: | --- | ---: |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Anthropic/Claude Code/Prompt.txt` | 191 | `tools+safety` | 20 |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Anthropic/Claude Code/Tools.json` | 508 | `tools+output` | 19 |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Anthropic/Claude Code 2.0.txt` | 1150 | `tools+safety` | 67 |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Anthropic/Claude for Chrome/Prompt.txt` | 646 | `safety+tools` | 67 |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Anthropic/Claude for Chrome/Tools.json` | 506 | `tools` | 14 |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Anthropic/Sonnet 4.5 Prompt.txt` | 382 | `safety+output` | 58 |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Google/Antigravity/Fast Prompt.txt` | 611 | `tools+workflow` | 32 |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Google/Antigravity/planning-mode.txt` | 213 | `workflow+tools` | 18 |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Google/Gemini/AI Studio vibe-coder.txt` | 1644 | `output+tools` | 69 |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Lovable/Agent Prompt.txt` | 304 | `tools+safety` | 42 |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Lovable/Agent Tools.json` | 436 | `tools+safety` | 8 |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/NotionAi/Prompt.txt` | 474 | `tools+output` | 34 |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/NotionAi/tools.json` | 382 | `tools+output` | 18 |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Open Source prompts/Bolt/Prompt.txt` | 470 | `safety+output` | 46 |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Open Source prompts/Cline/Prompt.txt` | 607 | `tools+output` | 31 |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Open Source prompts/Codex CLI/Prompt.txt` | 46 | `boundary+tools` | 5 |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Open Source prompts/Codex CLI/openai-codex-cli-system-prompt-20250820.txt` | 342 | `boundary+tools` | 19 |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Open Source prompts/Gemini CLI/google-gemini-cli-system-prompt.txt` | 188 | `tools+safety` | 17 |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Open Source prompts/Lumo/Prompt.txt` | 172 | `safety+tools` | 9 |
| `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Open Source prompts/RooCode/Prompt.txt` | 665 | `tools+boundary` | 25 |

## Per-File Philosophy Notes

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Anthropic/Claude Code/Prompt.txt`
- Size: 191 lines, 13019 chars
- Structure: headings=8, xml-like-tags=11
- Philosophy profile: `tools+safety`
- Axis hits: boundary=13, output=6, safety=17, tools=19, verification=6, workflow=2
- Synthesis notes:
  - Balanced guidance with moderate constraints and broad flexibility.

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Anthropic/Claude Code/Tools.json`
- Size: 508 lines, 48953 chars
- Structure: headings=0, xml-like-tags=0
- Philosophy profile: `tools+output`
- Axis hits: boundary=9, output=24, safety=14, tools=149, verification=3, workflow=7
- Synthesis notes:
  - Strong tool-contract emphasis with detailed invocation policy.
  - Output formatting and response determinism are heavily specified.
  - Schema-centric file; philosophy mostly encoded through tool definitions.
- Tool/schema keys:
  - tools

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Anthropic/Claude Code 2.0.txt`
- Size: 1150 lines, 57313 chars
- Structure: headings=37, xml-like-tags=39
- Philosophy profile: `tools+safety`
- Axis hits: boundary=22, output=27, safety=32, tools=143, verification=4, workflow=11
- Synthesis notes:
  - Strong tool-contract emphasis with detailed invocation policy.
  - High safety density; policy-first behavior likely dominates.
  - Output formatting and response determinism are heavily specified.

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Anthropic/Claude for Chrome/Prompt.txt`
- Size: 646 lines, 43593 chars
- Structure: headings=6, xml-like-tags=80
- Philosophy profile: `safety+tools`
- Axis hits: boundary=5, output=3, safety=71, tools=28, verification=17, workflow=18
- Synthesis notes:
  - Strong tool-contract emphasis with detailed invocation policy.
  - High safety density; policy-first behavior likely dominates.
  - Explicit staged workflow appears central to execution.

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Anthropic/Claude for Chrome/Tools.json`
- Size: 506 lines, 24056 chars
- Structure: headings=0, xml-like-tags=0
- Philosophy profile: `tools`
- Axis hits: boundary=0, output=0, safety=0, tools=20, verification=0, workflow=0
- Synthesis notes:
  - Strong tool-contract emphasis with detailed invocation policy.
  - Schema-centric file; philosophy mostly encoded through tool definitions.
- Tool/schema keys:
  - computer, find, form_input, get_page_text, gif_creator, javascript_tool, navigate, read_console_messages

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Anthropic/Sonnet 4.5 Prompt.txt`
- Size: 382 lines, 43200 chars
- Structure: headings=7, xml-like-tags=21
- Philosophy profile: `safety+output`
- Axis hits: boundary=4, output=16, safety=32, tools=11, verification=0, workflow=0
- Synthesis notes:
  - High safety density; policy-first behavior likely dominates.
  - Output formatting and response determinism are heavily specified.
  - Directive-heavy style (many hard modal rules).

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Google/Antigravity/Fast Prompt.txt`
- Size: 611 lines, 40977 chars
- Structure: headings=53, xml-like-tags=14
- Philosophy profile: `tools+workflow`
- Axis hits: boundary=12, output=9, safety=1, tools=74, verification=4, workflow=13
- Synthesis notes:
  - Strong tool-contract emphasis with detailed invocation policy.
  - Explicit staged workflow appears central to execution.
  - Highly sectioned structure for navigability and control.

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Google/Antigravity/planning-mode.txt`
- Size: 213 lines, 22317 chars
- Structure: headings=12, xml-like-tags=16
- Philosophy profile: `workflow+tools`
- Axis hits: boundary=13, output=14, safety=1, tools=18, verification=11, workflow=36
- Synthesis notes:
  - Explicit staged workflow appears central to execution.
  - Output formatting and response determinism are heavily specified.

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Google/Gemini/AI Studio vibe-coder.txt`
- Size: 1644 lines, 62552 chars
- Structure: headings=37, xml-like-tags=8
- Philosophy profile: `output+tools`
- Axis hits: boundary=9, output=29, safety=8, tools=14, verification=0, workflow=2
- Synthesis notes:
  - Output formatting and response determinism are heavily specified.
  - Directive-heavy style (many hard modal rules).
  - Highly sectioned structure for navigability and control.

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Lovable/Agent Prompt.txt`
- Size: 304 lines, 20297 chars
- Structure: headings=15, xml-like-tags=0
- Philosophy profile: `tools+safety`
- Axis hits: boundary=4, output=4, safety=15, tools=17, verification=0, workflow=1
- Synthesis notes:
  - Directive-heavy style (many hard modal rules).
  - Highly sectioned structure for navigability and control.

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Lovable/Agent Tools.json`
- Size: 436 lines, 27944 chars
- Structure: headings=0, xml-like-tags=0
- Philosophy profile: `tools+safety`
- Axis hits: boundary=3, output=6, safety=14, tools=37, verification=2, workflow=0
- Synthesis notes:
  - Strong tool-contract emphasis with detailed invocation policy.

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/NotionAi/Prompt.txt`
- Size: 474 lines, 32057 chars
- Structure: headings=19, xml-like-tags=24
- Philosophy profile: `tools+output`
- Axis hits: boundary=9, output=18, safety=12, tools=33, verification=1, workflow=1
- Synthesis notes:
  - Strong tool-contract emphasis with detailed invocation policy.
  - Output formatting and response determinism are heavily specified.
  - Highly sectioned structure for navigability and control.

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/NotionAi/tools.json`
- Size: 382 lines, 34889 chars
- Structure: headings=0, xml-like-tags=0
- Philosophy profile: `tools+output`
- Axis hits: boundary=8, output=20, safety=5, tools=30, verification=0, workflow=0
- Synthesis notes:
  - Strong tool-contract emphasis with detailed invocation policy.
  - Output formatting and response determinism are heavily specified.
  - Schema-centric file; philosophy mostly encoded through tool definitions.
- Tool/schema keys:
  - view, search, create-pages, update-page, delete-pages, query-data-sources, create-database, update-database

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Open Source prompts/Bolt/Prompt.txt`
- Size: 470 lines, 21943 chars
- Structure: headings=0, xml-like-tags=26
- Philosophy profile: `safety+output`
- Axis hits: boundary=4, output=7, safety=24, tools=3, verification=1, workflow=2
- Synthesis notes:
  - High safety density; policy-first behavior likely dominates.
  - Directive-heavy style (many hard modal rules).
  - Markup-driven protocol style (XML-like wrappers or structured tags).

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Open Source prompts/Cline/Prompt.txt`
- Size: 607 lines, 47083 chars
- Structure: headings=38, xml-like-tags=35
- Philosophy profile: `tools+output`
- Axis hits: boundary=9, output=10, safety=5, tools=119, verification=2, workflow=5
- Synthesis notes:
  - Strong tool-contract emphasis with detailed invocation policy.
  - Highly sectioned structure for navigability and control.
  - Markup-driven protocol style (XML-like wrappers or structured tags).

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Open Source prompts/Codex CLI/Prompt.txt`
- Size: 46 lines, 4848 chars
- Structure: headings=0, xml-like-tags=0
- Philosophy profile: `boundary+tools`
- Axis hits: boundary=6, output=1, safety=1, tools=1, verification=0, workflow=1
- Synthesis notes:
  - Balanced guidance with moderate constraints and broad flexibility.

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Open Source prompts/Codex CLI/openai-codex-cli-system-prompt-20250820.txt`
- Size: 342 lines, 23706 chars
- Structure: headings=17, xml-like-tags=0
- Philosophy profile: `boundary+tools`
- Axis hits: boundary=15, output=5, safety=6, tools=14, verification=6, workflow=2
- Synthesis notes:
  - Highly sectioned structure for navigability and control.

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Open Source prompts/Gemini CLI/google-gemini-cli-system-prompt.txt`
- Size: 188 lines, 18976 chars
- Structure: headings=13, xml-like-tags=9
- Philosophy profile: `tools+safety`
- Axis hits: boundary=6, output=8, safety=17, tools=17, verification=16, workflow=10
- Synthesis notes:
  - Balanced guidance with moderate constraints and broad flexibility.

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Open Source prompts/Lumo/Prompt.txt`
- Size: 172 lines, 8227 chars
- Structure: headings=24, xml-like-tags=0
- Philosophy profile: `safety+tools`
- Axis hits: boundary=4, output=3, safety=7, tools=5, verification=1, workflow=1
- Synthesis notes:
  - Highly sectioned structure for navigability and control.

### `/Users/mima0000/Projects/experimentation/tools/system-prompts-and-models-of-ai-tools/Open Source prompts/RooCode/Prompt.txt`
- Size: 665 lines, 43959 chars
- Structure: headings=21, xml-like-tags=48
- Philosophy profile: `tools+boundary`
- Axis hits: boundary=13, output=13, safety=4, tools=105, verification=2, workflow=3
- Synthesis notes:
  - Strong tool-contract emphasis with detailed invocation policy.
  - Output formatting and response determinism are heavily specified.
  - Highly sectioned structure for navigability and control.

## How To Use This In Prompt Writing

1. Start from identity + boundary constraints.
2. Encode tool protocol explicitly with parameters and sequencing.
3. Add workflow gates (plan/execute/verify) where tasks are complex.
4. Make output contract deterministic (format, verbosity, citation rules).
5. Resolve contradictions before adding style details.

