#!/usr/bin/env python3
"""Regenerate the SVG figures in docs/figures/ (run: python3 docs/figures/make_figures.py).

Numbers are read from this repository's own files: the file list (excluding
docs/ and .git), acl_submission/*.tex, tests/test_*.py and test_*.py,
benchmarks/scotus_overruled/README.md, experiments/p1_pilot/data/* and
experiments/p1_pilot/RESULTS.md. Uses the vendored svgchart.py (standard library only).
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
import svgchart as S
from svgchart import E

BLUE, GREEN, AMBER, RED, GREY, PURPLE, CYAN, PINK = '#2563eb', '#16a34a', '#d97706', '#dc2626', '#64748b', '#7c3aed', '#0891b2', '#db2777'
EXTRA = ('<style>.pt{font-size:13px;font-weight:700}.tag{font-size:10px;fill:#6b7280}'
         '.big{font-size:26px;font-weight:800}.kl{font-size:12px}'
         '.mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:10px}'
         '@media (prefers-color-scheme: dark){.tag{fill:#9ca3af}}</style>')
ARROW = ('<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">'
         '<path d="M0,0 L6,3 L0,6 z" fill="#64748b"/></marker></defs>')


def _read(rel):
    return open(os.path.join(ROOT, rel), encoding='utf-8').read()


def _nl(rel):
    return _read(rel).count('\n')


def _files():
    out = []
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if not (base == ROOT and d in ('docs', '.git'))]
        for f in files:
            out.append(os.path.relpath(os.path.join(base, f), ROOT).replace(os.sep, '/'))
    return sorted(out)


FILES = _files()
TEX = sorted(f for f in FILES if f.startswith('acl_submission/') and f.count('/') == 1 and f.endswith('.tex'))
TEX_LINES = sum(_nl(f) for f in TEX)
TESTS = {
    'analysis': ('analysis/test_compute_review_stats.py', 143),
    'benchmarks': ('benchmarks/scotus_overruled/test_score.py', 56),
    'p1_pilot': ('experiments/p1_pilot/test_p1.py', 94),
}
TEST_COUNTS = {k: len(re.findall(r'def test_', _read(p))) for k, (p, _) in TESTS.items()}
TEST_TOTAL = sum(TEST_COUNTS.values())
DIRS = ['acl_submission', 'experiments', 'benchmarks', 'analysis', 'supplement', 'code_release', 'assets']
DIR_COUNTS = {d: len([f for f in FILES if f.startswith(d + '/')]) for d in DIRS}
ROOT_FILES = len(FILES) - sum(DIR_COUNTS.values())
SCOTUS_README = _read('benchmarks/scotus_overruled/README.md')
QUERIES = _nl('benchmarks/scotus_overruled/data/queries.jsonl')
CORPUS_LINES = _nl('benchmarks/scotus_overruled/data/corpus_ids.tsv')
PAIRS_LINES = _nl('benchmarks/scotus_overruled/data/pairs.csv')
PAIRS_EX_LINES = _nl('benchmarks/scotus_overruled/data/pairs_excluded.csv')
RESULTS = _read('experiments/p1_pilot/RESULTS.md')
DEPRECATED = '2026-10-06'


def status():
    W = 760
    o = [EXTRA]
    o.append(f'<rect x="14" y="42" width="{W-28}" height="70" rx="10" fill="#fef2f2" stroke="{RED}" stroke-width="1.5"/>'
             f'<text class="pt" x="30" y="66" style="fill:{RED}">⚠ Deprecated {DEPRECATED} — 보관용 저장소</text>'
             f'<text class="s" x="30" y="86">새 작업은 이 저장소에서 진행하지 않습니다 — ACL 원고·통계 도구·P1 파일럿·SCOTUS 테스트베드·보충자료 도구 보관.</text>'
             f'<text class="tag" x="30" y="102">원래 AAAI 투고본 alert_aisuit_7p_aaai_20260607_1800 (PDF·ZIP)도 루트에 함께 보관.</text>')
    y = 128
    kpis = [
        (str(len(FILES)), '저장소 파일', 'docs/·.git 제외 실측'),
        (f'{DIR_COUNTS["acl_submission"]} · {TEX_LINES}', 'acl_submission / tex', '.tex 15 · 노트 5 · main.pdf'),
        (str(TEST_TOTAL), '자동 테스트', f'analysis {TEST_COUNTS["analysis"]} · scotus {TEST_COUNTS["benchmarks"]} · p1 {TEST_COUNTS["p1_pilot"]}'),
        ('6', '하위 디렉터리', 'acl·analysis·bench·p1 등'),
        (f'{QUERIES:,}', 'SCOTUS 쿼리', 'queries.jsonl 줄 수 (3,327)'),
        (f'{CORPUS_LINES - 1:,}', '코퍼스 opinion', 'corpus_ids.tsv (헤더 제외)'),
        (f'{PAIRS_LINES - 1} / {PAIRS_EX_LINES - 1}', 'overruled pairs 사용 / 제외', 'pairs.csv · pairs_excl.csv'),
        ('1 / 3', 'P1 파일럿 기준 충족 호스트', 'bge-small만 충족 · 기준은 2/3'),
    ]
    colors = [BLUE, PURPLE, CYAN, GREEN, AMBER, PINK, RED, GREY]
    per, gap = 4, 10
    cw = (W - 28 - (per - 1) * gap) / per
    for i, (val, lab, tag) in enumerate(kpis):
        r, c = divmod(i, per)
        x = 14 + c * (cw + gap)
        yy = y + r * 84
        col = colors[i % len(colors)]
        o.append(f'<rect class="card" x="{x:.1f}" y="{yy}" width="{cw:.1f}" height="74" rx="10"/>'
                 f'<rect x="{x:.1f}" y="{yy}" width="4" height="74" rx="2" fill="{col}"/>'
                 f'<text class="big" x="{x+12:.1f}" y="{yy+34}" style="fill:{col}">{E(val)}</text>'
                 f'<text class="kl" x="{x+12:.1f}" y="{yy+53}">{E(lab)}</text>'
                 f'<text class="tag" x="{x+12:.1f}" y="{yy+67}">{E(tag)}</text>')
    y += 2 * 84 + 6
    # left: directory file counts
    o.append(f'<rect class="card" x="14" y="{y}" width="392" height="196" rx="10"/>'
             f'<text class="pt" x="26" y="{y+24}">디렉터리별 파일 수 (총 {len(FILES)})</text>')
    rows = [(d + '/', DIR_COUNTS[d]) for d in DIRS] + [('(root files)', ROOT_FILES)]
    mx = max(n for _, n in rows)
    for i, (name, n) in enumerate(rows):
        ry = y + 42 + i * 18
        bw = 220 * n / mx
        o.append(f'<text class="mono" x="112" y="{ry+9}" text-anchor="end">{E(name)}</text>'
                 f'<rect x="120" y="{ry}" width="{max(bw,2):.1f}" height="12" rx="3" fill="{S.PAL[i % len(S.PAL)]}"/>'
                 f'<text class="v" x="{126+bw:.1f}" y="{ry+10}">{n}</text>')
    # right: tests
    x2 = 418
    o.append(f'<rect class="card" x="{x2}" y="{y}" width="{W-14-x2}" height="196" rx="10"/>'
             f'<text class="pt" x="{x2+12}" y="{y+24}">테스트 {TEST_TOTAL}개 (unittest)</text>')
    trows = [('experiments/p1_pilot (test_p1.py)', TEST_COUNTS['p1_pilot'], PURPLE),
             ('analysis (test_compute_review_stats.py)', TEST_COUNTS['analysis'], BLUE),
             ('benchmarks (test_score.py)', TEST_COUNTS['benchmarks'], GREEN)]
    tmx = max(TEST_COUNTS.values())
    for i, (name, n, col) in enumerate(trows):
        ry = y + 44 + i * 40
        bw = 250 * n / tmx
        o.append(f'<text class="tag" x="{x2+12}" y="{ry}">{E(name)}</text>'
                 f'<rect x="{x2+12}" y="{ry+6}" width="{max(bw,2):.1f}" height="13" rx="3" fill="{col}"/>'
                 f'<text class="v" x="{x2+18+bw:.1f}" y="{ry+17}">{n}개</text>')
    o.append(f'<text class="tag" x="{x2+12}" y="{y+184}">표준 라이브러리만 · 일부 테스트는 SciPy/sklearn 등 있을 때만</text>')
    y += 196
    return S._wrap(W, y + 30, f'ALERT (deprecated {DEPRECATED}) 저장소 현황 — 파일·테스트·테스트베드 실측',
                   ''.join(o),
                   '파일 목록 · acl_submission/*.tex · tests · benchmarks/scotus_overruled/data · experiments/p1_pilot/results · README.md',
                   'alert-deprecated-20261006의 deprecated 상태, 파일 구성, 테스트 수, SCOTUS 테스트베드 규모 실측')


def structure():
    W = 760
    o = [EXTRA,
         '<text class="s" x="14" y="46">하위 디렉터리 6개의 구성과 테스트 명령 — 각 디렉터리 README 기준.</text>']
    cards = [
        ('acl_submission/ 27개', f'.tex {len(TEX)}개 {TEX_LINES:,}줄 · main.tex 129줄', '노트 md 5개 (변환·리버틀·체크리스트·수정·최종점검)', 'gen_pdf.sh 3모드 · preprint/final은 camera_ready.tex 필요', BLUE, ('bash gen_pdf.sh로 빌드 확인 (자동 테스트 없음)', '')),
        ('analysis/ 11개', 'compute_review_stats.py 500줄 · make_synthetic.py 92줄', 'templates/ CSV 7개 · 결과는 review_stats.{md,tex}로 출력', '표준 라이브러리 · SciPy 있으면 정확 Wilcoxon p-value', BLUE, ('cd analysis && python3 -m unittest', 'test_compute_review_stats.py')),
        ('benchmarks/scotus_overruled/ 13개', 'data/ 7개 (queries 3,327 · opinions 29,030 · pairs 253)', 'score.py 193줄 (TREC run 채점 · --gate · cluster bootstrap)', 'make_corpus.py 36줄 · SHA256SUMS · CC BY 4.0 / MIT', GREEN, ('cd benchmarks/scotus_overruled &&', 'python3 -m unittest test_score.py')),
        ('experiments/p1_pilot/ 24개', 'Python 스크립트 11개 · data/pairs 253줄', 'DESIGN.md · RESULTS.md · RESULTS_TABLES.md · results.json', 'numpy scipy scikit-learn torch transformers + pdftotext', PURPLE, ('cd experiments/p1_pilot &&', 'python3 -m unittest test_p1.py')),
        ('code_release/ 3개', 'requirements.txt 초안 · pin_requirements.py 124줄', '1절은 기존 고정 버전, 2~4절은 >= 자리표시자', '실험 환경에서 실행해 정확 버전으로 고정·import와 대조 검사', AMBER, ('python code_release/pin_requirements.py', '--code-dir <path>')),
        ('supplement/ 4개', 'anonymize_supplement.py 198줄 · DATASET_CARD.md', '식별자 익명 치환 · .env/이미지/PDF 제외 · 남은 식별자 스캔', '스캔 통과 전에는 zip을 쓰지 않고 거부', CYAN, ('python supplement/anonymize_supplement.py', '--src ... --zip')),
    ]
    cw = (W - 28 - 12) / 2
    ch = 156
    for i, (name, l1, l2, l3, col, cmd) in enumerate(cards):
        r, c = divmod(i, 2)
        x = 14 + c * (cw + 12)
        y = 60 + r * (ch + 10)
        o.append(f'<rect class="card" x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{ch}" rx="10"/>'
                 f'<rect x="{x:.1f}" y="{y}" width="5" height="{ch}" rx="2" fill="{col}"/>'
                 f'<text class="pt" x="{x+16:.1f}" y="{y+22}">{E(name)}</text>'
                 f'<text class="tag" x="{x+16:.1f}" y="{y+42}">{E(l1)}</text>'
                 f'<text class="tag" x="{x+16:.1f}" y="{y+60}">{E(l2)}</text>'
                 f'<text class="tag" x="{x+16:.1f}" y="{y+78}">{E(l3)}</text>'
                 f'<rect class="card" x="{x+12:.1f}" y="{y+98}" width="{cw-24:.1f}" height="42" rx="6"/>'
                 f'<text class="mono" x="{x+18:.1f}" y="{y+114}">{E(cmd[0])}</text>'
                 + (f'<text class="mono" x="{x+18:.1f}" y="{y+130}">{E(cmd[1])}</text>' if cmd[1] else ''))
    y2 = 60 + 3 * (ch + 10) + 2
    o.append(f'<rect class="card" x="14" y="{y2}" width="{W-28}" height="70" rx="10"/>'
             f'<rect x="14" y="{y2}" width="5" height="70" rx="2" fill="{GREY}"/>'
             f'<text class="pt" x="30" y="{y2+22}">루트 파일</text>'
             f'<text class="tag" x="30" y="{y2+42}">README.md · .gitignore · alert_aisuit_7p_aaai_20260607_1800.pdf(393KB) · .zip(860KB) · assets/repo-logo.svg</text>'
             f'<text class="tag" x="30" y="{y2+60}">원래 AAAI 투고본(PDF·소스 묶음)과 ACL 변환 노트가 함께 보관되어 있습니다.</text>')
    return S._wrap(W, y2 + 70 + 26, 'ALERT 2026-10-06 저장소 구조 — 6개 디렉터리와 테스트 명령',
                   ''.join(o),
                   '디렉터리 파일 목록 · 각 디렉터리 README.md · 스크립트 줄 수 실측',
                   'alert-deprecated-20261006의 하위 디렉터리 구성과 각 테스트·실행 명령')


def pilot():
    W = 760
    o = [EXTRA]
    o.append(f'<rect x="14" y="42" width="{W-28}" height="72" rx="10" fill="#fef2f2" stroke="{RED}" stroke-width="1.5"/>'
             f'<text class="pt" x="30" y="66" style="fill:{RED}">P1 파일럿 판정: 전이(transfer)를 지지하지 않음 — 1 of 3 hosts 충족 (사전 기준은 2 of 3)</text>'
             f'<text class="s" x="30" y="86">이것은 P1의 slice (b) 파일럿이며 "P1 executed"로 보고하면 안 됩니다 (RESULTS.md).</text>'
             f'<text class="tag" x="30" y="102">결과 파일: experiments/p1_pilot/results.json · RESULTS.md · RESULTS_TABLES.md · 설계 DESIGN.md</text>')
    hosts = [
        ('BM25', '28.88', '+0.09 [−0.58, +0.52]', 'p_Holm 1.00', '−8.3 pts [−10.7, −6.2]', '+0.089 [+0.035, +0.162]', 'not met (nDCG)', RED),
        ('bge-small', '8.35', '+0.13 [+0.04, +0.27]', 'p_Holm <0.0001', '−5.5 pts [−7.1, −3.9]', '+0.020 [+0.000, +0.049]', 'met — 유일하게 충족', GREEN),
        ('LegalBERT', '2.30', '+0.00 [+0.00, +0.00]', 'p_Holm 1.00', '−0.4 pts [−0.8, −0.1]', '+0.000 [+0.000, +0.000]', 'not met (nDCG)', RED),
    ]
    cw = (W - 28 - 16) / 3
    y = 128
    for i, (host, ndcg, dndcg, pval, dstale, ctrl, verdict, col) in enumerate(hosts):
        x = 14 + i * (cw + 8)
        o.append(f'<rect class="card" x="{x:.1f}" y="{y}" width="{cw:.1f}" height="218" rx="10"/>'
                 f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="4" rx="2" fill="{col}"/>'
                 f'<text class="pt" x="{x+12:.1f}" y="{y+26}">{E(host)}</text>'
                 f'<text class="tag" x="{x+12:.1f}" y="{y+44}">ungated nDCG@10</text>'
                 f'<text class="big" x="{x+12:.1f}" y="{y+74}" style="fill:{col}">{E(ndcg)}</text>'
                 f'<text class="tag" x="{x+12:.1f}" y="{y+96}">ΔnDCG@10 [95% CI], p_Holm</text>'
                 f'<text class="v" x="{x+12:.1f}" y="{y+112}">{E(dndcg)}</text>'
                 f'<text class="tag" x="{x+12:.1f}" y="{y+126}">{E(pval)}</text>'
                 f'<text class="tag" x="{x+12:.1f}" y="{y+148}">Δstale@10 (pts)</text>'
                 f'<text class="v" x="{x+12:.1f}" y="{y+164}">{E(dstale)}</text>'
                 f'<text class="tag" x="{x+12:.1f}" y="{y+184}">Control ΔnDCG@10</text>'
                 f'<text class="tag" x="{x+12:.1f}" y="{y+198}">{E(ctrl)}</text>'
                 f'<text class="v" x="{x+12:.1f}" y="{y+214}" style="fill:{col}">{E(verdict)}</text>')
    y2 = y + 218 + 14
    notes = [
        '· Post-closure queries of full overrulings: 984 in 208 pair clusters · CIs: cluster bootstrap by gold pair, 10,000 resamples',
        '· Sanity check (gate never removes A on pre-closure queries): 0 violations',
        '· 사전 기준 (DESIGN.md §7): ΔnDCG@10 > 0 및 Δstale@10 < 0 (둘 다 Holm p < 0.05) + control 비열등성(−0.5 pts) → 3개 host 중 2개 이상',
        '· 결과: bge-small만 모든 조건 충족 · BM25·LegalBERT는 nDCG 조건 미충족 · control 비열등성은 세 host 모두 충족',
        '· 수치는 RESULTS.md의 표에서 그대로 옮겼으며, 재현은 experiments/p1_pilot의 스크립트·results.json 기준입니다.',
    ]
    o.append(f'<rect class="card" x="14" y="{y2}" width="{W-28}" height="132" rx="10"/>'
             f'<text class="pt" x="30" y="{y2+24}">실험 규모와 사전 기준</text>'
             + ''.join(f'<text class="tag" x="30" y="{y2+44+i*18}">{E(n)}</text>' for i, n in enumerate(notes)))
    return S._wrap(W, y2 + 132 + 26, 'P1 파일럿 결과 — 3개 host의 ΔnDCG@10·Δstale@10과 사전 기준',
                   ''.join(o),
                   'experiments/p1_pilot/RESULTS.md · DESIGN.md · results.json',
                   'P1 파일럿의 host별 결과와 사전 기준 충족 여부, 실험 규모')


if __name__ == '__main__':
    S.save(os.path.join(HERE, 'alert-20261006-status.svg'), status())
    S.save(os.path.join(HERE, 'alert-20261006-structure.svg'), structure())
    S.save(os.path.join(HERE, 'alert-20261006-pilot.svg'), pilot())
    print('wrote 3 SVGs to', HERE)
