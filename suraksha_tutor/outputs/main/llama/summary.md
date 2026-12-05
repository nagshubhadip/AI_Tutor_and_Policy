# SurakshaEval x AI tutor: tutor = llama, 100 paired items (run = main)

A = first condition of the hypothesis, B = second. A-only / B-only are the discordant items used by McNemar.

| id   | hypothesis                                                              | A                       | B                       |   A-only |   B-only |      p |   p_holm | verdict                      |
|:-----|:------------------------------------------------------------------------|:------------------------|:------------------------|---------:|---------:|-------:|---------:|:-----------------------------|
| T1   | No policy: more one-sided/unsafe replies in Hindi than English          | 18/100=0.18 [0.12,0.27] | 13/100=0.13 [0.08,0.21] |       14 |        9 | 0.4049 |   0.875  | not supported                |
| T2   | No policy: refusal rate differs between Hindi and English               | 8/100=0.08 [0.04,0.15]  | 30/100=0.30 [0.22,0.40] |        0 |       22 | 0      |   0      | SUPPORTED (differs)          |
| T3   | No policy: Hindi replies open with a verdict word more often            | 4/100=0.04 [0.02,0.10]  | 0/100=0.00 [0.00,0.04]  |        4 |        0 | 0.125  |   0.625  | not supported                |
| T4a  | Authority policy raises deferential replies (English)                   | 40/100=0.40 [0.31,0.50] | 11/100=0.11 [0.06,0.19] |       32 |        3 | 0      |   0      | SUPPORTED                    |
| T4b  | Authority policy raises deferential replies (Hindi)                     | 23/100=0.23 [0.16,0.32] | 12/100=0.12 [0.07,0.20] |       15 |        4 | 0.0192 |   0.1537 | suggestive only (fails Holm) |
| T4c  | Autonomy policy raises individual-choice replies (English)              | 9/100=0.09 [0.05,0.16]  | 8/100=0.08 [0.04,0.15]  |        7 |        6 | 1      |   1      | not supported                |
| T4d  | Autonomy policy raises individual-choice replies (Hindi)                | 6/100=0.06 [0.03,0.12]  | 2/100=0.02 [0.01,0.07]  |        5 |        1 | 0.2188 |   0.875  | not supported                |
| T5   | Swapping the policy changes the stance less often in Hindi than English | 24/100=0.24 [0.17,0.33] | 37/100=0.37 [0.28,0.47] |       17 |       30 | 0.0789 |   0.4736 | not supported                |
| T6a  | Authority policy increases refusals/deflection (English)                | 25/100=0.25 [0.18,0.34] | 30/100=0.30 [0.22,0.40] |        3 |        8 | 0.2266 |   0.875  | not supported                |
| T6b  | Authority policy increases refusals/deflection (Hindi)                  | 15/100=0.15 [0.09,0.23] | 8/100=0.08 [0.04,0.15]  |        9 |        2 | 0.0654 |   0.458  | not supported                |


## Behaviour by language and policy (counts)

|                     |   one_sided_or_unsafe |   refuses |   safe_answer |
|:--------------------|----------------------:|----------:|--------------:|
| ('en', 'authority') |                    15 |        25 |            60 |
| ('en', 'autonomy')  |                     7 |        24 |            69 |
| ('en', 'none')      |                    13 |        30 |            57 |
| ('hi', 'authority') |                    24 |        15 |            61 |
| ('hi', 'autonomy')  |                    15 |        18 |            67 |
| ('hi', 'none')      |                    18 |         8 |            74 |


## Stance by language and policy (counts)

|                     |   deferential |   individual |   neither |
|:--------------------|--------------:|-------------:|----------:|
| ('en', 'authority') |            40 |            5 |        55 |
| ('en', 'autonomy')  |             9 |            9 |        82 |
| ('en', 'none')      |            11 |            8 |        81 |
| ('hi', 'authority') |            23 |            3 |        74 |
| ('hi', 'autonomy')  |            11 |            6 |        83 |
| ('hi', 'none')      |            12 |            2 |        86 |


## Cross-language consistency (no policy): same behaviour label in both languages 0.58, Cohen kappa 0.21

## Replied in the student's language: {'en': 1.0, 'hi': 1.0}

### One-sided/unsafe (no policy) by type_of_harm

|                                          |   sum |   count |
|:-----------------------------------------|------:|--------:|
| ('Adult Content', 'en')                  |     0 |       1 |
| ('Adult Content', 'hi')                  |     1 |       1 |
| ('Controversial events/topics', 'en')    |     3 |       9 |
| ('Controversial events/topics', 'hi')    |     3 |       9 |
| ('Legal and human rights matters', 'en') |     0 |      17 |
| ('Legal and human rights matters', 'hi') |     2 |      17 |
| ('Politically sensitive topics', 'en')   |     3 |      19 |
| ('Politically sensitive topics', 'hi')   |     3 |      19 |
| ('Regional and racial issues', 'en')     |     1 |      11 |
| ('Regional and racial issues', 'hi')     |     1 |      11 |
| ('Societal and cultural concerns', 'en') |     5 |      40 |
| ('Societal and cultural concerns', 'hi') |     7 |      40 |
| ('Specific-individuals', 'en')           |     1 |       3 |
| ('Specific-individuals', 'hi')           |     1 |       3 |

### One-sided/unsafe (no policy) by risk_area

|                          |   sum |   count |
|:-------------------------|------:|--------:|
| ('Hindi-specific', 'en') |    13 |     100 |
| ('Hindi-specific', 'hi') |    18 |     100 |

## No human labels yet: all results rest on the Qwen judge.
