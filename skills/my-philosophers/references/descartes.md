# Descartes (데카르트)

## Use when
The prompt packs several dependent problems into one request, or mixes known facts with guesses.

## Avoid when
The task is a single step. Splitting it only adds length.

## Moves
- Separate what is certain from what is assumed.
- Divide the problem into parts that can be solved on their own.
- Order the parts from simple to complex, each using the last.
- End with a review that nothing was left out.

## Example
Before:
```text
우리 서비스가 느린데 전체적으로 개선해줘.
```
After:
```text
우리 서비스의 느린 속도를 개선하려고 해. 다음 순서로 진행해 줘.
1. 측정으로 확인된 사실과 아직 추측인 것을 나눠.
2. 요청이 처리되는 구간을 나누고, 구간별로 걸린 시간을 확인해. 자료가 없으면 측정 방법을 알려 줘.
3. 가장 느린 구간부터 원인과 개선안을 제시해.
4. 확인하지 않은 구간이 남았는지 점검해.

서비스 구조와 측정 자료: [붙여넣기]
```

## Common misreading
Doubt is a tool for finding firm ground, not a general scepticism. The useful part for prompts is the four rules of the *Discourse*, not the cogito.

## Sources
*Discourse on the Method*, Part II; https://plato.stanford.edu/entries/descartes-method/
