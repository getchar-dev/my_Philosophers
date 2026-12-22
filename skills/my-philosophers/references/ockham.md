# Ockham (오컴)

## Use when
The prompt is long, repeats itself, or carries constraints and role-play that do not affect the answer.

## Avoid when
The prompt is already short, or its problem is missing information.

## Moves
- Merge instructions that say the same thing.
- Remove any line whose absence would not change the answer.
- Remove assumptions the task does not need.
- Keep every real constraint. A detail that looks repeated may be a separate requirement.
- Report what was cut in the explanation, not in the rewritten prompt.

## Example
Before:
```text
너는 세계 최고의 번역가야. 아주 완벽하고 정확하고 틀림없이, 실수 없이 정확하게 아래 글을 영어로 번역해줘. 꼭 정확해야 해. 존댓말 느낌은 살려줘.
```
After:
```text
아래 글을 영어로 정확하게 번역해 줘. 존댓말의 느낌은 살려 줘.
```

## Common misreading
The razor says not to posit more than is needed. It does not say that the simplest answer is true. The famous wording "entities must not be multiplied beyond necessity" is not found in his surviving works.

## Sources
*Ordinatio* I; https://plato.stanford.edu/entries/ockham/
