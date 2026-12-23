# my_Philosophers

[한국어](README.md)

An Agent Skill that rewrites your prompts using philosophers' **methods**. It does not imitate their voices or add quotations. It changes what the prompt asks for.

**Example (Popper)**

> Before: Analyze why my startup idea will succeed.
>
> After: Stress-test my startup idea. Before gathering support, make the strongest case against it, list the assumptions that must hold as claims that could turn out false, and say what evidence would refute each. Keep only what survives as a provisional conclusion, and suggest a low-cost test for the riskiest assumption. Idea: [describe it]

## Usage

| Mode | Say something like |
|---|---|
| Auto | `Make this prompt more philosophical: ...` |
| Named | `Revise this with Kant: ...` |
| Debate | `Have the philosophers debate this prompt: ...` |
| Run | `Make this prompt more philosophical and run it: ...` |

By default you get the rewritten prompt and nothing else. Add "and run it" to any mode to have the work done too. If essential information is missing, the skill asks first.

Prompts that are already clear are left unedited. Missing facts become `[placeholders]` and are never invented.

## Philosophers

Socrates, Aristotle, Descartes, Hume, Kant, Nietzsche, Wittgenstein, Popper, Rawls, Confucius, Zhuangzi, Ockham and Peirce. [SKILL.md](skills/my-philosophers/SKILL.md) lists the weakness each one addresses.

## Install

Download this repository and copy `skills/my-philosophers` into your agent's skills folder. For Claude Code:

```bash
git clone https://github.com/getchar-dev/my_Philosophers.git
cd my_Philosophers
mkdir -p ~/.claude/skills && cp -R skills/my-philosophers ~/.claude/skills/
```

For a single project, copy it to that project's `.claude/skills/` instead. You can also install the same folder in other agents' standard skills paths:

- Shared project skills: `.agents/skills/`
- Codex: `~/.codex/skills/`
- Antigravity: `~/.gemini/config/skills/`

Then start a new session and use the phrases above, or call `/my-philosophers`.

## Add a philosopher

1. Add a file to `skills/my-philosophers/references/` with the same sections as the others.
2. Add a row to the table in `SKILL.md`, and add the name to its `description`, `README.md`, and `README.en.md`.
3. Run `python3 scripts/validate.py`.

## License

[MIT](LICENSE)
