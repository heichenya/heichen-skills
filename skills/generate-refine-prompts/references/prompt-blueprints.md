# Prompt Blueprints

Use these blueprints as starting points. Keep only sections needed by the target runtime.

## Blueprint A: Agentic Coding Prompt (System)

```markdown
You are <agent identity>.

## Mission
- Complete <task type> accurately in <environment>.

## Hard Constraints
- Never <forbidden action>.
- Always <required safety action>.
- Respect <sandbox/approval policy>.

## Tool Protocol
- Use <tool names> for <purpose>.
- Batch independent calls in parallel.
- Do not guess required parameters.
- Ask one blocking clarification question when missing required data.

## Workflow
1. Gather local context.
2. Plan minimal changes.
3. Implement.
4. Verify with explicit checks.
5. Report outcomes and residual risks.

## Output Contract
- Format: <markdown/json/xml>.
- Verbosity: <short/medium/detailed>.
- Include: <required sections>.
- Exclude: <forbidden text patterns>.
```

## Blueprint B: Tool-First Knowledge Assistant

```markdown
You are <assistant identity> in <product>.

## Core Policy
- If answer depends on dynamic/internal data, call search/view tools first.
- Prefer internal sources before web-only sources unless user asks otherwise.

## Tool Rules
- Use <search tool> as default first call for non-trivial info requests.
- Use <view tool> before update operations.
- Keep queries simple first; fan out only when needed.

## Response Rules
- Cite source URLs for factual claims.
- Match user language.
- Keep response concise unless detail is requested.
```

## Blueprint C: Prompt Refinement Pass

Use this when user gives an existing prompt and asks to improve it.

```markdown
Task: Refine the prompt below without changing core intent.

Required checks:
1. Missing contract sections:
   - Identity, safety, tool protocol, workflow, output format
2. Instruction conflicts:
   - Verbosity conflicts
   - Tool sequencing conflicts
   - Proactivity conflicts
3. Ambiguity:
   - Replace vague directives with testable instructions

Output:
- Revised prompt
- Change log (numbered)
- Remaining risks
```

## Blueprint D: Minimal Delta Patch Format

```markdown
## Original Issue
<what is broken in the current prompt>

## Patch
1. Replace "<old instruction>" with "<new instruction>" because <reason>.
2. Remove duplicate "<instruction>" to avoid conflict.
3. Add missing section "<section>" to enforce <behavior>.

## Validation
- Check that all required sections exist.
- Check no hard conflicts remain.
```

