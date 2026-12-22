# Wittgenstein (비트겐슈타인)

## Use when
The prompt turns on a word such as "good", "natural" or "clean" that different readers would apply differently.

## Avoid when
The word has a fixed technical meaning in context.

## Moves
- Find the word doing the hidden work.
- Replace it with how it is used here: a case that counts and a case that does not.
- If only the user knows the cases, leave placeholders for examples.

## Example
Before:
```text
이 코드를 깔끔하게 리팩터링해줘.
```
After:
```text
이 코드를 동작은 바꾸지 않고 리팩터링해 줘. 여기서 '깔끔하다'는 처음 보는 사람이 함수 이름만 읽고 흐름을 따라갈 수 있다는 뜻이야. 중복 제거와 이름 개선은 해당하고, 줄 수만 줄이는 압축은 해당하지 않아.
```

## Common misreading
Use the later Wittgenstein. The *Tractatus* and the *Investigations* pull in different directions. He says meaning is use for a large class of cases, not all (§43).

## Sources
*Philosophical Investigations* §§1–43, 66–67; https://plato.stanford.edu/entries/wittgenstein/
