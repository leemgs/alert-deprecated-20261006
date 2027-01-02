# alert-deprecated-20261006 docs

> `docs/` 진입점. **ALERT (deprecated 2026-10-06)** — ACL 익명 투고 원고 소스 *"Supersession-Aware Retrieval for Product–Litigation Risk Entailment"*의 보관용 저장소입니다. 2026-10-06에 deprecated 처리되었고 새 작업은 이 저장소에서 진행하지 않습니다. ACL 원고(`acl_submission/`)와 함께 리뷰 통계 스크립트, 코드 공개용 의존성 도구, 공개 데이터 기반 P1 파일럿, SCOTUS-Overruled 테스트베드, 익명화 보충자료 빌더를 담고 있습니다.

![ALERT deprecated 2026-10-06 저장소 현황: 파일 87, acl_submission 27개(tex 15개 1,137줄), 자동 테스트 21개(analysis 8·scotus 4·p1 9), 하위 디렉터리 6, SCOTUS 쿼리 3,327, 코퍼스 opinion 29,030, overruled pairs 253 사용/29 제외, P1 파일럿 기준 충족 1/3 hosts](figures/alert-20261006-status.svg)

<sub>📊 그림은 [`figures/make_figures.py`](figures/make_figures.py)가 저장소 파일(`acl_submission/*.tex`·테스트 파일·`benchmarks/scotus_overruled/data/`·파일 목록)을 읽어 생성합니다.</sub>

## 상태 요약

| 항목 | 값 | 근거 |
| --- | --: | --- |
| 상태 | **Deprecated 2026-10-06** · 보관용 (새 작업 없음) | `README.md` 상단 |
| 저장소 파일 | **87** (`docs/`·`.git` 제외) | 파일 목록 실측 |
| 하위 디렉터리 | **6** — `acl_submission` 27 · `experiments` 24 · `benchmarks` 13 · `analysis` 11 · `supplement` 4 · `code_release` 3 (+ `assets` 1) | 디렉터리 실측 |
| 원고 `.tex` | **15개 · 1,137줄** (`main.tex` 129줄 + 섹션 14개) | `acl_submission/*.tex` |
| 자동 테스트 | **21개** — `p1_pilot` 9 · `analysis` 8 · `benchmarks` 4 | `grep 'def test_'` |
| SCOTUS 테스트베드 | 쿼리 **3,327** · 코퍼스 opinion **29,030** · pairs **253 사용 / 29 제외** | `benchmarks/scotus_overruled/README.md`; `data/` |
| P1 파일럿 판정 | **1 of 3 hosts 충족** (기준 2 of 3) → 전이 지지 안 됨 | `experiments/p1_pilot/RESULTS.md` |
| 라이선스 | 루트 LICENSE 없음 · `benchmarks/scotus_overruled/` 데이터 CC BY 4.0, 코드 MIT | `README.md` §라이선스 |

## 저장소 구조와 실행·테스트 명령

![ALERT 2026-10-06 저장소 구조: acl_submission 27개(tex 15개 1,137줄·노트 5개·gen_pdf.sh 3모드), analysis 11개(compute_review_stats.py 500줄·test 8개), benchmarks/scotus_overruled 13개(queries 3,327·opinions 29,030·score.py·test 4개), experiments/p1_pilot 24개(스크립트 11개·RESULTS·test 9개), code_release 3개(pin_requirements.py 124줄), supplement 4개(anonymize_supplement.py 198줄), 루트에 AAAI 투고본 PDF·ZIP](figures/alert-20261006-structure.svg)

| 디렉터리 | 파일 | 핵심 내용 | 실행/테스트 |
| --- | --: | --- | --- |
| `acl_submission/` | 27 | `.tex` 15개 1,137줄 · `main.tex` 129줄 · 변환/리버틀/체크리스트/수정/최종점검 노트 5개 · `gen_pdf.sh`(review·preprint·final) · `main.pdf` · `camera_ready.tex.example` | `cd acl_submission && ./gen_pdf.sh` (자동 테스트 없음) |
| `analysis/` | 11 | `compute_review_stats.py` 500줄 · `make_synthetic.py` 92줄 · `templates/` CSV 7개 · `test_compute_review_stats.py` 143줄 | `(cd analysis && python3 -m unittest test_compute_review_stats.py)` |
| `benchmarks/scotus_overruled/` | 13 | `data/` 7개 37,359줄 · `score.py` 193줄 · `make_corpus.py` 36줄 · `SHA256SUMS` · README | `(cd benchmarks/scotus_overruled && python3 -m unittest test_score.py)` |
| `experiments/p1_pilot/` | 24 | Python 스크립트 11개 · `DESIGN.md` · `RESULTS.md` · `RESULTS_TABLES.md` · `results.json` · `data/pairs.csv` 253줄 | `(cd experiments/p1_pilot && python3 -m unittest test_p1.py)` |
| `code_release/` | 3 | `requirements.txt` 초안(1절만 고정, 2~4절은 `>=` 자리표시자) · `pin_requirements.py` 124줄 | `python code_release/pin_requirements.py --code-dir <path>` |
| `supplement/` | 4 | `anonymize_supplement.py` 198줄 · `DATASET_CARD.md` · README — 식별자 익명 치환, 스캔 통과 전 zip 거부 | `python supplement/anonymize_supplement.py --src ... --zip` |

의존성: `analysis/`·`code_release/`·`supplement/`·`benchmarks/scotus_overruled/score.py`는 표준 라이브러리만 사용(SciPy가 있으면 정확 Wilcoxon p-value, 일부 테스트는 scikit-learn·statsmodels·krippendorff가 있을 때만 실행). `experiments/p1_pilot/`은 `numpy scipy scikit-learn torch transformers`와 `pdftotext`가 필요합니다 (`README.md` §요구 사항).

## P1 파일럿 결과

![P1 파일럿 결과: 전이 지지 안 됨 1 of 3 hosts 충족, BM25 nDCG@10 28.88 ΔnDCG +0.09 p_Holm 1.00 Δstale −8.3pts not met, bge-small 8.35 ΔnDCG +0.13 p_Holm <0.0001 Δstale −5.5pts met, LegalBERT 2.30 ΔnDCG +0.00 p_Holm 1.00 Δstale −0.4pts not met, post-closure 984 queries in 208 pair clusters, 10,000 cluster bootstrap resamples, 0 sanity violations](figures/alert-20261006-pilot.svg)

| Host | ungated nDCG@10 | ΔnDCG@10 [95% CI], p_Holm | Δstale@10 (pts) | Control ΔnDCG@10 | 사전 기준 |
| --- | --: | --- | --- | --- | --- |
| BM25 | 28.88 | +0.09 [−0.58, +0.52], 1.00 | −8.3 [−10.7, −6.2] | +0.089 [+0.035, +0.162] | not met (nDCG) |
| bge-small | 8.35 | +0.13 [+0.04, +0.27], <0.0001 | −5.5 [−7.1, −3.9] | +0.020 [+0.000, +0.049] | **met** |
| LegalBERT | 2.30 | +0.00 [+0.00, +0.00], 1.00 | −0.4 [−0.8, −0.1] | +0.000 [+0.000, +0.000] | not met (nDCG) |

- 사전 기준(`DESIGN.md` §7): ΔnDCG@10 > 0 및 Δstale@10 < 0(둘 다 Holm p < 0.05) + control 비열등성(−0.5 pts) → 3개 host 중 2개 이상. 결과는 **bge-small만 충족**이며 "pilot does not support transfer"입니다.
- 이 실험은 P1의 **slice (b) 파일럿**이며 `RESULTS.md`는 "P1 executed"로 보고하면 안 된다고 명시합니다. Post-closure 쿼리 984개(208 pair clusters), CIs는 gold pair 기준 cluster bootstrap 10,000 resamples, sanity check 0 violations.

### SCOTUS-Overruled 테스트베드 (`benchmarks/scotus_overruled/`)

| Query set | n | 설명 |
| --- | --: | --- |
| `post_full` | 984 (208 pairs) | full overruling 이후, 인용한 overruling case B · gold B · stale A |
| `post_part` | 149 | partial overruling 이후, B 인용 · gold B · stale A |
| `pre` | 1,061 | A의 첫 full overruling 이전, A 인용 · gold A |
| `control` | 1,133 | overruled 표에 없는 사례(인용 연대 matched) · gold 그 사례 |

쿼리는 인용 문장 ±1 문장이며 사건명·인용번호·연도를 `[CASE]`·`[CITE]`·`[YEAR]`로 마스킹합니다. 데이터는 Caselaw Access Project(CC0)·Constitution Annotated(GPO-CONAN-2022) 기반이며 파생 데이터 CC BY 4.0, 코드 MIT입니다.

## 그림 목록

| 그림 | 보여 주는 내용 | 근거 |
| --- | --- | --- |
| [저장소 현황](figures/alert-20261006-status.svg) | deprecated 배너, 파일·디렉터리·테스트·테스트베드 규모 | 파일 목록; `.tex`; 테스트 파일; `data/` |
| [구조와 테스트 명령](figures/alert-20261006-structure.svg) | 6개 디렉터리의 구성과 실행·테스트 명령 | 각 디렉터리 README; 파일 목록 |
| [P1 파일럿 결과](figures/alert-20261006-pilot.svg) | 3 host의 수치와 사전 기준 충족 여부 | `experiments/p1_pilot/RESULTS.md`; `DESIGN.md` |

```bash
python3 docs/figures/make_figures.py
```

## 참고 (정확성 메모)

- 이 저장소는 2026-10-06에 deprecated 처리된 보관본입니다. 새 작업은 이 저장소에서 진행하지 않습니다.
- `.env`는 `.gitignore`에 포함됩니다. `acl_submission/main.tex`의 `\aclmode`는 `gen_pdf.sh`가 설정하며, `preprint`·`final`에 필요한 `camera_ready.tex`는 `.gitignore` 대상이라 저장소에 없습니다.
- `experiments/p1_pilot/`의 원시 다운로드·코퍼스·임베딩·run 파일은 커밋되어 있지 않습니다 (`README.md` 명시).
- 루트에는 LICENSE 파일이 없고 `benchmarks/scotus_overruled/`의 파생 데이터는 CC BY 4.0, 코드는 MIT로 표시되어 있습니다.
- 원고·코드·데이터 원본은 수정하지 않았고, 이 `docs/`와 루트 `README.md` 링크만 추가했습니다.
