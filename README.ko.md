# 텐코닉 메모리 평가

**[English](README.md)** | 한국어

11,107문항 기준으로 모든 평가 항목의 결과가 있는 12개 시스템 중 두 방식 모두 **2위**였습니다. 문항 수로 가중하면 **63.1416점**, 5개 벤치마크에 같은 비중을 두면 **72.5138점**입니다.

`v9-20261230`은 6개 패널의 **점수 합계와 문항 수**, 공개된 타 시스템의 패널 점수만 제공합니다. [순위표](LEADERBOARD.ko.md), [방법](METHODOLOGY.ko.md), [이용 조건](LICENSE.md), [제3자 출처](THIRD_PARTY_NOTICES.md)를 함께 확인할 수 있습니다. [웹 요약](https://tenconic-ai.github.io/benchmark-results/memory-evaluation/)도 있습니다.

[오프라인 ZIP](https://github.com/tenconic-ai/tenconic-memory-evaluation/releases/download/v9-20261230/tenconic-memory-evaluation-aggregate-v9-20261230.zip)을 내려받아 압축을 풀고 해당 폴더에서 Python 3.10 이상으로 실행합니다.

```text
python -B verify.py
python -B verify.py --json
python -B -m unittest discover -s tests -v
```

검산기는 표준 라이브러리만 사용하며 오프라인에서 실행됩니다. 6개 패널 점수, 문항 수 가중 평균, 5개 벤치마크 동일 가중 평균과 8개 순위표를 재계산하고 `results/published-standings.json`의 표시 점수·순위와 대조합니다. 타 시스템 집계와 출처는 `data/aggregates.json`에 있습니다.

## 검산 범위

질문, 범주 배열, 개별 점수·판정, 루브릭 세부항목, 사건 위치, 모델 답변, 프롬프트, 검색 기록, 제품 구현은 포함하지 않습니다. 공개본으로 집계와 순위의 산술 계산은 확인할 수 있으나, 개별 판정의 타당성이나 평가 실행을 독립 재현할 수는 없습니다. 타 시스템 수치는 별도 공개 평가의 반올림 점수이며 동시 통제 재실행이 아닙니다. 기존 구성 선택이 있었으므로 블라인드 홀드아웃 성능을 주장하지 않습니다.
