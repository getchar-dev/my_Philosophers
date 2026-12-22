# my_Philosophers

[한국어](README.md)

An Agent Skill that rewrites your prompts using philosophers' **methods**. It does not imitate their voices or add quotations. It changes what the prompt asks for.

## Usage

| Mode | Say something like |
|---|---|
| Auto | `Make this prompt more philosophical: ...` |
| Named | `Revise this with Kant: ...` |
| Debate | `Have the philosophers debate this prompt: ...` |

Prompts that are already clear are left alone. Missing facts become `[placeholders]` and are never invented.

## Philosophers

Socrates, Aristotle, Descartes, Hume, Kant, Nietzsche, Wittgenstein, Popper, Rawls, Confucius, Zhuangzi, Ockham and Peirce. [SKILL.md](skills/my-philosophers/SKILL.md) lists the weakness each one addresses.

## Install

Download this repository and copy `skills/my-philosophers` into your agent's skills folder. For Claude Code:

```bash
git clone https://github.com/getchar-dev/my_Philosophers.git
cd my_Philosophers
mkdir -p ~/.claude/skills && cp -R skills/my-philosophers ~/.claude/skills/
```

## Add a philosopher

1. Add a file to `skills/my-philosophers/references/` with the same sections as the others.
2. Add a row to the table in `SKILL.md` and the name to its `description`.
3. Run `python3 scripts/validate.py`.

## License

[MIT](LICENSE)
