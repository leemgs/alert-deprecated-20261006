<p align="center">
  <img src="assets/repo-logo.svg" alt="alert-deprecated-20261006 logo" width="100%">
</p>

# alert-deprecated-20261006

> 📊 **Docs & visual dashboard:** [docs/README.md](docs/README.md) — deprecation status, directory structure, test commands and the P1 pilot results generated from this repository's own files.

ALERT (deprecated 2026-10-06) — ACL 익명 투고 원고 소스: Supersession-Aware Retrieval for Product–Litigation Risk Entailment

> **상태: Deprecated (2026-10-06).** 보관용 저장소입니다. 새 작업은 이 저장소에서 진행하지 않습니다.

## 개요

**ALERT**는 제품–소송 리스크 함의(Product–Litigation Risk Entailment) 판단을 위한 *Supersession-Aware Retrieval* 연구의 투고 원고 소스입니다. 2026-10-06에 deprecated 처리된 버전으로, ACL Rolling Review용 익명 심사 원고(`acl_submission/`)와 함께 리뷰 통계 스크립트, 코드 공개용 의존성 도구, 공개 데이터 기반 P1 파일럿 실험, SCOTUS-Overruled 테스트베드, 익명화 보충자료 도구를 담고 있습니다.

- **주요 언어**: TeX, Python
- **주제**: `acl-submission`, `deprecated`, `legal-nlp`, `research-paper`, `retrieval-augmented-generation`

## 디렉터리 구조

```
acl_submission/               ACL 원고 (main.tex + 001_…088_*.tex 섹션, acl.sty, acl_natbib.bst, reference-data.bib)
  gen_pdf.sh                  PDF 빌드 스크립트 (review | preprint | final)
  camera_ready.tex.example    비익명 버전용 저자 정보 템플릿
  *.md                        AAAI→ACL 변환 노트, 리버틀 준비, Responsible NLP 체크리스트, 최종 점검 목록
alert_aisuit_7p_aaai_20260607_1800.{pdf,zip}   원래 AAAI 투고본 (PDF와 소스 묶음)
analysis/                     리뷰 요청 통계 계산 (compute_review_stats.py, make_synthetic.py, templates/)
code_release/                 코드 공개용 requirements.txt 초안과 pin_requirements.py
experiments/p1_pilot/         Protocol P1 파일럿 (DESIGN.md, RESULTS*.md, 파이프라인 스크립트, test_p1.py)
benchmarks/scotus_overruled/  공개 테스트베드 (data/, score.py, make_corpus.py, test_score.py, SHA256SUMS)
supplement/                   익명화 보충자료 빌더 (anonymize_supplement.py), DATASET_CARD.md
assets/repo-logo.svg          저장소 로고
```

각 하위 디렉터리의 `README.md`에 자세한 사용법이 있습니다.

## 요구 사항

- 원고 빌드: TeX Live (`pdflatex`, `bibtex`) 또는 Overleaf (`main.tex`를 메인 문서로 지정)
- 스크립트: Python 3.10+
  - `analysis/`, `code_release/`, `supplement/`, `benchmarks/scotus_overruled/score.py`: 표준 라이브러리만 사용
    (`analysis/`는 SciPy가 있으면 정확한 Wilcoxon p-value를 사용하고, 일부 테스트는 scikit-learn·statsmodels·krippendorff가 있을 때만 실행됨)
  - `experiments/p1_pilot/`: `numpy scipy scikit-learn torch transformers` (CPU로 충분), `pdftotext` (poppler)

## 원고 빌드

```bash
cd acl_submission
./gen_pdf.sh            # 익명 심사본 -> main.pdf
./gen_pdf.sh preprint   # 비익명 프리프린트 -> main-preprint.pdf
./gen_pdf.sh final      # 카메라 레디 -> main-final.pdf
```

`preprint`/`final`에는 `camera_ready.tex`가 필요합니다 (`camera_ready.tex.example`을 복사해 저자 정보를 채움; `.gitignore`에 포함됨).

## 스크립트 사용

```bash
# 리뷰 통계 (입력 CSV 형식은 analysis/README.md, 예시 행은 analysis/templates/). 생략한 파일의 섹션은 건너뜀
cd analysis
python compute_review_stats.py \
  --rq1 rq1_predictions.csv --plre plre_predictions.csv \
  --annotations severity_annotations.csv --plre-annotations plre_annotations.csv \
  --rq2 rq2_ratings.csv --calls llm_calls.csv --calibration calibration_cases.csv \
  --out-dir out/

# 의존성 고정 (논문 결과를 만든 환경에서 실행)
python code_release/pin_requirements.py --code-dir <path-to-experiment-code>

# TREC run 채점
cd benchmarks/scotus_overruled
python score.py my_run.trec
python score.py my_run.trec --gate indicator --baseline my_run.trec
```

익명화 보충자료 생성 옵션 전체는 `supplement/README.md`, P1 파일럿 재현 절차(데이터 다운로드 → 코퍼스 구축 → 검색 → 평가)는 `experiments/p1_pilot/README.md`를 참고하십시오. 원시 다운로드, 코퍼스, 임베딩, run 파일은 커밋되어 있지 않습니다.

## 테스트

```bash
(cd analysis && python3 -m unittest test_compute_review_stats.py)
(cd benchmarks/scotus_overruled && python3 -m unittest test_score.py)
(cd experiments/p1_pilot && python3 -m unittest test_p1.py)
```

## 설정

- `.env`는 `.gitignore`에 포함되어 있으며 커밋하지 않습니다.
- `acl_submission/main.tex`의 빌드 모드(`\aclmode`)는 `gen_pdf.sh`가 설정합니다.

## 라이선스

저장소 루트에 LICENSE 파일은 없습니다. `benchmarks/scotus_overruled/`의 파생 데이터는 CC BY 4.0, 코드는 MIT로 표시되어 있습니다 (해당 README 참조).
