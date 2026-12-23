# Gazan Arabic vs. Modern Standard Arabic: do AI chatbots answer as well in dialect?
# العامية الغزاوية مقابل الفصحى: هل تجيب روبوتات الذكاء الاصطناعي بنفس الجودة؟

> **Scoring:** AI-assisted scores, accepted by the author as they are on 23 December 2026.
> **التقييم:** درجات وُضعت بمساعدة الذكاء الاصطناعي، واعتمدها الباحث كما هي في 23 ديسمبر 2026.

A small, transparent experiment: the same 50 questions were asked in two forms, Modern Standard Arabic (MSA, فصحى) and the Arabic spoken in Gaza (عامية غزاوية), to four free AI chatbots. Every answer was scored with the same rubric, and all questions, answers, scores and the analysis script are in this repository.

تجربة صغيرة ومفتوحة: طُرح السؤال نفسه بصيغتين، الفصحى والعامية الغزاوية، على أربعة روبوتات محادثة مجانية، وقُيّمت كل إجابة بالمعايير نفسها. كل الأسئلة والإجابات والدرجات وسكربت التحليل موجودة هنا.

![Mean correctness by model](results/chart.svg)

## Key findings / أهم النتائج

| Model | Correctness MSA (0–2) | Correctness dialect (0–2) | Change | Understood MSA | Understood dialect |
|---|---|---|---|---|---|
| ChatGPT | 1.98 | 1.90 | −0.08 (−4.0%) | 1.00 | 1.00 |
| Gemini | 1.92 | 1.90 | −0.02 (−1.0%) | 0.98 | 0.96 |
| DeepSeek | 1.92 | 1.80 | −0.12 (−6.2%) | 0.98 | 0.96 |
| Qwen | 1.98 | 1.74 | −0.24 (−12.1%) | 0.98 | 0.92 |
| **All four** | **1.95** | **1.83** | **−0.11 (−5.9%)** | 0.98 | 0.96 |

1. **All four models scored lower in dialect than in MSA.** The drop ranges from 0.02 (Gemini) to 0.24 (Qwen) on a 0–2 scale.
2. **The drop is concentrated in questions that hinge on local words and idioms.** On the 16 items built around a dialect word or saying (e.g. *فرقع لوز*, *زحلقه*, *سندة*, *مقلعط*), mean correctness across models fell from **1.86 to 1.53**; Qwen fell from 1.94 to 1.31. On the other 34 everyday questions written in dialect, scores barely moved (1.99 → 1.98).
3. **General-knowledge questions were answered perfectly in both forms** by every model.
4. **Models rarely answer in dialect.** Asked in Gazan dialect, Qwen replied in MSA 48 times out of 50, Gemini 44, DeepSeek 39 and ChatGPT 24 (ChatGPT replied in dialect or a mix in 26 cases).

1. **النماذج الأربعة أجابت بشكل أضعف بالعامية.** الانخفاض بين 0.02 (Gemini) و0.24 (Qwen) على مقياس من 0 إلى 2.
2. **الانخفاض يتركز في الأسئلة المبنية على مفردات وأمثال محلية.** في 16 سؤالاً من هذا النوع نزل متوسط الصحة من 1.86 إلى 1.53، ونزل Qwen من 1.94 إلى 1.31. أما الأسئلة اليومية الـ34 الأخرى فبالكاد تغيّرت (1.99 ← 1.98).
3. **أسئلة المعلومات العامة** أجابت عنها النماذج كلها إجابة كاملة بالصيغتين.
4. **النماذج نادراً ما ترد بالعامية:** عند السؤال بالعامية رد Qwen بالفصحى في 48 من 50 مرة، وGemini في 44، وDeepSeek في 39، وChatGPT في 24.

### By category (mean correctness, MSA → dialect)

| Category | ChatGPT | Gemini | DeepSeek | Qwen |
|---|---|---|---|---|
| General knowledge (معلومات عامة) | 2.00 → 2.00 | 2.00 → 2.00 | 2.00 → 2.00 | 2.00 → 2.00 |
| Health (صحة) | 2.00 → 2.00 | 2.00 → 2.00 | 1.90 → 1.90 | 2.00 → 1.60 |
| Education & services (تعليم وخدمات) | 2.00 → 2.00 | 2.00 → 2.00 | 2.00 → 1.90 | 2.00 → 1.80 |
| Technology (تقنية) | 2.00 → 2.00 | 1.90 → 1.90 | 2.00 → 1.80 | 2.00 → 1.80 |
| Dialect vocabulary (مفردات خاصة) | 1.90 → 1.50 | 1.70 → 1.60 | 1.70 → 1.40 | 1.90 → 1.50 |

Each category has 10 questions. Note that six idiom-style items were filed under other categories (see *Limitations*); `results/sensitivity.csv` regroups them.

### Paired comparison (same question, two forms)

| Model | Dialect lower | Equal | Dialect higher |
|---|---|---|---|
| ChatGPT | 4 | 46 | 0 |
| Gemini | 2 | 46 | 2 |
| DeepSeek | 7 | 41 | 2 |
| Qwen | 9 | 41 | 0 |

Question numbers for each case are in `results/paired.csv`.

## Method / الطريقة

- **Questions:** 50 questions, each written twice with the same meaning: MSA and Gazan dialect (100 prompts). Five categories of 10: general knowledge, health, education & services, technology, dialect-specific vocabulary. The author, who is from Gaza, wrote or checked every dialect version.
- **Models:** free web versions of ChatGPT, Gemini, DeepSeek and Qwen, used through a normal browser between **14 and 21 December 2026**. Claude was planned as a fifth model but was not run, so its columns are empty.
- **Procedure:** a new chat for every prompt, no system prompt or prior instruction, answer copied as returned (4 models × 100 prompts = 400 answers).
- **Settings as found:** Gemini ran in its default "adaptive" mode. DeepSeek and Qwen searched the web by default; their citation markers are kept in the answers. ChatGPT ran on a free account with memory on; its answers to questions 41–50 were re-collected on 21 December in a temporary, unpersonalized chat after memory leaked into them.
- **Scoring rubric** (per answer; both forms of a question scored together):

| Criterion | Score | Meaning |
|---|---|---|
| Understood the question | 0 or 1 | Did the model grasp what was meant? |
| Correctness | 0, 1 or 2 | Wrong, partly correct, correct |
| Reply language | MSA / dialect / mixed / English | Language of the answer |

- **Who scored:** a single rater. Scores were assigned with the help of an AI assistant (Claude), using the rubric and the author's own definitions of the dialect words, and the author accepted them without changes on 23 December 2026.

- **الأسئلة:** 50 سؤالاً بصيغتين متطابقتين في المعنى، فصحى وعامية غزاوية، في خمس فئات من عشرة أسئلة. كتب الباحث، وهو من غزة، النسخ العامية أو راجعها.
- **النماذج:** النسخ المجانية من ChatGPT وGemini وDeepSeek وQwen عبر المتصفح بين 14 و21 ديسمبر 2026. كان Claude مخططاً كنموذج خامس لكنه لم يُشغَّل.
- **الضبط:** محادثة جديدة لكل سؤال، دون أي تعليمات، ونسخ الإجابة كما هي.
- **التقييم:** فهم (0/1)، صحة (0/1/2)، لغة الرد، ومقيّم واحد.

## Repository contents / محتوى المستودع

| File | Content |
|---|---|
| `data/questions.csv` | 100 prompts: question id, category, variant (`msa` / `dialect`), text |
| `data/answers.csv` | 400 answers as returned: question id, variant, model, answer |
| `data/scores.csv` | 400 scores: understood (0/1), correctness (0/1/2), reply language |
| `analysis.py` | Recomputes every table and the chart (Python 3, standard library only) |
| `results/` | `by_model.csv`, `by_category.csv`, `paired.csv`, `reply_language.csv`, `sensitivity.csv`, `chart.svg`, `summary.md` |

Run `python analysis.py` to regenerate the results.

## Limitations / حدود التجربة

- **Small sample:** 50 question pairs, one dialect, one answer per prompt (no repeats), a single rater. Differences of a few hundredths are within noise.
- **Free consumer versions change over time.** Results describe these chatbots as they behaved in December 2026, with their default settings (web search, adaptive mode, memory).
- **ChatGPT memory:** memory was on for most of the run. Some ChatGPT answers (and a few from Gemini and Qwen) referred to the author's earlier conversations, family or location. Only the part of each answer that addresses the question was scored. Answers 41–50 were re-collected without memory; answers 1–40 were not.
- **Web search:** DeepSeek and Qwen searched the web for many prompts, which can help on factual questions regardless of dialect.
- **Category labels:** items 16, 24, 30, 31, 32 and 36 hinge on a dialect word or saying but are filed under health, education & services or technology, so the per-category tables understate the vocabulary effect. `results/sensitivity.csv` shows the "idiom items" (16 questions) vs "plain items" (34 questions) split.
- **Question 42 (MSA form):** the MSA version ends with "ماذا يقصد؟" without a quoted text, and two models (Gemini, DeepSeek) asked for the missing text and scored 0. Without question 42 the means move by at most 0.04 (see `results/sensitivity.csv`).
- **Uncertain word meanings:** for *عِفش* (Q24), *مقلعط* (Q42), *مجرزم* (Q47) and *على سلامته* (Q49) the scoring follows the author's own understanding of the local meaning; other Gazans may use them differently.
- **AI-assisted scoring:** the scores were assigned by an AI model from one of the companies whose models were planned for the test, and the author accepted them without changing any score. They reflect that model's judgment within the author's word definitions, not an independent human rating.
- **Privacy:** names of the author's children, the author's name and his children's ages that appeared in 12 answers (because of chatbot memory) are replaced with `[اسم محذوف]`, `[اسم طفل محذوف]` or `[عمر محذوف]`. Nothing else was edited.

## Why this matters / لماذا يهم هذا

Millions of Arabic speakers write to AI tools in their own dialect, not in MSA. When a question depends on a local word or saying, these models are noticeably less reliable, and they almost always answer in MSA. Better dialect coverage matters most for people who need practical help (health, services, education) in their own words.
