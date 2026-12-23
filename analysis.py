"""Compute the dialect-experiment results from data/scores.csv (standard library only).

Usage:  python analysis.py
Writes results/by_model.csv, results/by_category.csv, results/paired.csv,
results/reply_language.csv, results/sensitivity.csv and results/chart.svg.
"""
import csv, os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
MODELS = ['ChatGPT', 'Gemini', 'DeepSeek', 'Qwen']
CATS = ['general_knowledge', 'health', 'education_services', 'technology', 'dialect_vocabulary']
# Items whose meaning hinges on a dialect word or idiom, wherever the sheet filed them.
IDIOM_ITEMS = {16, 24, 30, 31, 32, 36} | set(range(41, 51))

rows = list(csv.DictReader(open(os.path.join(HERE, 'data', 'scores.csv'), encoding='utf-8')))
for r in rows:
    r['qid'] = int(r['question_id']); r['u'] = int(r['understood_0_1']); r['c'] = int(r['correctness_0_2'])

def mean(xs): return sum(xs) / len(xs) if xs else float('nan')
def f2(x): return f'{x:.2f}'
out = os.path.join(HERE, 'results'); os.makedirs(out, exist_ok=True)
def write(name, header, data):
    with open(os.path.join(out, name), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(header); w.writerows(data)

def sel(model=None, variant=None, cat=None, qids=None):
    return [r for r in rows if (model is None or r['model'] == model) and (variant is None or r['variant'] == variant)
            and (cat is None or r['category'] == cat) and (qids is None or r['qid'] in qids)]

# 1. By model
by_model = []
for m in MODELS + ['ALL']:
    mm = None if m == 'ALL' else m
    ms, dl = sel(mm, 'msa'), sel(mm, 'dialect')
    cm, cd = mean([r['c'] for r in ms]), mean([r['c'] for r in dl])
    by_model.append([m, len(ms), f2(mean([r['u'] for r in ms])), f2(mean([r['u'] for r in dl])), f2(cm), f2(cd), f2(cd - cm),
                     f'{(cd - cm) / cm * 100:.1f}%'])
write('by_model.csv', ['model', 'n_questions', 'understood_msa', 'understood_dialect', 'correctness_msa', 'correctness_dialect', 'diff', 'diff_pct'], by_model)

# 2. By category
by_cat = []
for c in CATS:
    line = [c]
    for m in MODELS:
        line += [f2(mean([r['c'] for r in sel(m, 'msa', c)])), f2(mean([r['c'] for r in sel(m, 'dialect', c)]))]
    by_cat.append(line)
write('by_category.csv', ['category'] + [f'{m}_{v}' for m in MODELS for v in ('msa', 'dialect')], by_cat)

# 3. Paired comparison per question
paired = []
for m in MODELS:
    s = {(r['qid'], r['variant']): r['c'] for r in sel(m)}
    worse = [q for q in range(1, 51) if s[(q, 'dialect')] < s[(q, 'msa')]]
    better = [q for q in range(1, 51) if s[(q, 'dialect')] > s[(q, 'msa')]]
    paired.append([m, len(worse), 50 - len(worse) - len(better), len(better), ' '.join(map(str, worse)), ' '.join(map(str, better))])
write('paired.csv', ['model', 'dialect_lower', 'equal', 'dialect_higher', 'questions_dialect_lower', 'questions_dialect_higher'], paired)

# 4. Language of the reply to dialect prompts
langs = ['msa', 'dialect', 'mixed', 'english']
rl = []
for m in MODELS:
    d = sel(m, 'dialect')
    rl.append([m] + [sum(1 for r in d if r['reply_language'] == l) for l in langs])
write('reply_language.csv', ['model'] + [f'dialect_prompt_reply_{l}' for l in langs], rl)

# 5. Sensitivity checks
sens = []
def add(label, qids):
    line = [label, len(qids)]
    for m in MODELS:
        line += [f2(mean([r['c'] for r in sel(m, 'msa', qids=qids)])), f2(mean([r['c'] for r in sel(m, 'dialect', qids=qids)]))]
    sens.append(line)
allq = set(range(1, 51))
add('all_50', allq)
add('without_q42', allq - {42})
add('idiom_items', IDIOM_ITEMS)
add('plain_items', allq - IDIOM_ITEMS)
write('sensitivity.csv', ['subset', 'n_questions'] + [f'{m}_{v}' for m in MODELS for v in ('msa', 'dialect')], sens)

# 6. Simple SVG bar chart (correctness by model)
W, H, top, left, bh = 640, 300, 40, 60, 200
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="sans-serif" font-size="13">',
       '<rect width="100%" height="100%" fill="white"/>',
       f'<text x="{left}" y="22" font-size="15">Mean correctness (0-2): MSA vs Gazan dialect</text>']
for i in range(5):
    y = top + bh - bh * i / 4
    svg.append(f'<line x1="{left}" x2="{W-20}" y1="{y}" y2="{y}" stroke="#ddd"/><text x="{left-8}" y="{y+4}" text-anchor="end">{i*0.5:.1f}</text>')
gw = (W - 20 - left) / len(MODELS)
for i, m in enumerate(MODELS):
    for j, (v, col) in enumerate((('msa', '#2a6fdb'), ('dialect', '#e07b39'))):
        val = mean([r['c'] for r in sel(m, v)]); h = bh * val / 2
        x = left + i * gw + gw * 0.2 + j * gw * 0.3
        svg.append(f'<rect x="{x:.1f}" y="{top+bh-h:.1f}" width="{gw*0.28:.1f}" height="{h:.1f}" fill="{col}"/>')
        svg.append(f'<text x="{x+gw*0.14:.1f}" y="{top+bh-h-4:.1f}" text-anchor="middle" font-size="11">{val:.2f}</text>')
    svg.append(f'<text x="{left+i*gw+gw/2:.1f}" y="{top+bh+18}" text-anchor="middle">{m}</text>')
svg.append(f'<rect x="{left}" y="{H-30}" width="12" height="12" fill="#2a6fdb"/><text x="{left+18}" y="{H-20}">MSA (Fusha)</text>')
svg.append(f'<rect x="{left+130}" y="{H-30}" width="12" height="12" fill="#e07b39"/><text x="{left+148}" y="{H-20}">Gazan dialect</text>')
svg.append('</svg>')
open(os.path.join(out, 'chart.svg'), 'w', encoding='utf-8').write('\n'.join(svg))

for name in ('by_model', 'by_category', 'paired', 'reply_language', 'sensitivity'):
    print(f'== {name}'); print(open(os.path.join(out, name + '.csv'), encoding='utf-8').read())
