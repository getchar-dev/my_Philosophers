# Peirce (퍼스)

## Use when
The prompt asks about an abstraction, or which of two things is better, and it is unclear what anyone would do with the answer.

## Avoid when
The user wants understanding for its own sake.

## Moves
- State the decision or action the answer should inform.
- Ask what would be observably different if the answer were A and not B.
- Drop distinctions that make no practical difference.
- For puzzling facts, ask for the best explanatory hypothesis and how to test it.

## Example
Before:
```text
마이크로서비스와 모놀리스 중 뭐가 더 좋은 아키텍처야?
```
After:
```text
마이크로서비스와 모놀리스 중 무엇을 쓸지 정하려고 해. 우리 상황은 [팀 규모, 배포 방식]이야. 각각을 골랐을 때 실제 개발과 운영에서 눈에 띄게 달라지는 점만 비교하고, 우리 상황에서 차이가 없는 항목은 빼. 마지막에 선택과 그 선택을 바꿔야 할 신호를 알려 줘.
```

## Common misreading
The pragmatic maxim clarifies meaning through conceivable practical effects. It does not say that whatever is useful is true.

## Sources
"How to Make Our Ideas Clear" (1878); https://plato.stanford.edu/entries/peirce/
