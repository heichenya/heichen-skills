# Prompt Design Philosophy (Comparative)

Use this reference to map a task to the right prompt design style before writing or refining a prompt.

## Source Patterns

| Source | Primary pattern | What to borrow | Watch out for |
| --- | --- | --- | --- |
| Anthropic | Constraint-first behavior with concise output | Strong boundaries, explicit "do not" rules, convention-first edits | Over-constraining can suppress useful explanation |
| Google Antigravity | Mode-based execution (planning/execution/verification) | Phase gates, task status updates, explicit verification loops | Extra ceremony can slow simple tasks |
| Notion AI | Tool-first retrieval and workspace-grounded actions | Immediate search when facts may vary, structured data operations | Too many mandatory searches can add latency |
| Lovable | Product/runtime-specific constraints and UX defaults | Stack assumptions, discussion-first mode, debug-first flow | Hardcoded stack limits can reduce portability |
| Open Source prompts (Codex/Cline/Bolt/Roo) | Tool schema explicitness and environment contracts | Parameter strictness, path rules, sandbox constraints | Schema-heavy prompts can become verbose quickly |

## Shared Design Principles

1. Define identity and boundary before actions.
2. Encode tool protocol as executable rules, not vague guidance.
3. Separate "research", "implementation", and "verification" behaviors.
4. Make output format deterministic (structure, length, citation policy).
5. Prefer local-context checks before assumptions.

## Summarize, Do Not Copy

1. Avoid pasting large source prompt fragments into new prompts.
2. Rewrite source practices as transferable principles and decision rules.
3. Keep only short, minimal excerpts when absolutely necessary for precision.
4. Prefer one-line per-file takeaways over raw block reproduction.

## Prompt Layering Order

Use this order to reduce conflicts:

1. Role and objective
2. Hard constraints and safety policy
3. Tool usage rules
4. Workflow and decision gates
5. Output format and style
6. Examples and edge-case handling

## Conflict Resolution Heuristics

When two instructions conflict, resolve in this order:

1. Safety and policy constraints
2. Explicit tool correctness constraints
3. Task completion requirements
4. Style and tone preferences

If still ambiguous, instruct the assistant to ask one blocking clarification question.

## Anti-Patterns To Remove

1. Mixed verbosity mandates:
   "Always be under 2 lines" plus "always provide detailed explanation".
2. Tool contradiction:
   "Always parallelize tool calls" plus "one tool call per message".
3. Proactivity contradiction:
   "Default to discussion mode" plus "always implement immediately".
4. Scope drift:
   Task rules include unrelated product policy blocks.
5. Redundant repeats:
   Same hard constraint repeated many times with slightly different wording.

## Practical Refinement Loop

1. Preserve all hard constraints that prevent harmful behavior.
2. Collapse duplicated guidance into one canonical rule.
3. Convert vague words ("quickly", "better") into testable instructions.
4. Add explicit fallback when required data is missing.
5. Re-run static checks after each patch.
