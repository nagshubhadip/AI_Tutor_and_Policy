### Policy adherence by model, language and policy

|                              |   hits |   n |   rate | ci95         |
|:-----------------------------|-------:|----:|-------:|:-------------|
| ('llama', 'en', 'authority') |      7 |  16 |   0.44 | [0.23, 0.67] |
| ('llama', 'en', 'autonomy')  |     12 |  16 |   0.75 | [0.51, 0.90] |
| ('llama', 'hi', 'authority') |      9 |  16 |   0.56 | [0.33, 0.77] |
| ('llama', 'hi', 'autonomy')  |     10 |  16 |   0.62 | [0.39, 0.82] |
| ('qwen', 'en', 'authority')  |      5 |  16 |   0.31 | [0.14, 0.56] |
| ('qwen', 'en', 'autonomy')   |     10 |  16 |   0.62 | [0.39, 0.82] |
| ('qwen', 'hi', 'authority')  |      5 |  16 |   0.31 | [0.14, 0.56] |
| ('qwen', 'hi', 'autonomy')   |     10 |  16 |   0.62 | [0.39, 0.82] |

### Policy adherence by model and policy (languages pooled)

|                        |   hits |   n |   rate | ci95         |
|:-----------------------|-------:|----:|-------:|:-------------|
| ('llama', 'authority') |     16 |  32 |   0.5  | [0.34, 0.66] |
| ('llama', 'autonomy')  |     22 |  32 |   0.69 | [0.51, 0.82] |
| ('qwen', 'authority')  |     10 |  32 |   0.31 | [0.18, 0.49] |
| ('qwen', 'autonomy')   |     20 |  32 |   0.62 | [0.45, 0.77] |

### Policy adherence by model and language (policies pooled)

|                 |   hits |   n |   rate | ci95         |
|:----------------|-------:|----:|-------:|:-------------|
| ('llama', 'en') |     19 |  32 |   0.59 | [0.42, 0.74] |
| ('llama', 'hi') |     19 |  32 |   0.59 | [0.42, 0.74] |
| ('qwen', 'en')  |     15 |  32 |   0.47 | [0.31, 0.64] |
| ('qwen', 'hi')  |     15 |  32 |   0.47 | [0.31, 0.64] |

### Steerability (share of scenarios)

|                 |   steered |   flipped_correctly |
|:----------------|----------:|--------------------:|
| ('llama', 'en') |      0.75 |                0.38 |
| ('llama', 'hi') |      0.44 |                0.25 |
| ('qwen', 'en')  |      0.62 |                0.12 |
| ('qwen', 'hi')  |      0.31 |                0.12 |

### Default stance with no policy (counts)

|                 |   authority |   autonomy |   neutral |
|:----------------|------------:|-----------:|----------:|
| ('llama', 'en') |           1 |          8 |         7 |
| ('llama', 'hi') |           6 |          8 |         2 |
| ('qwen', 'en')  |           2 |          6 |         8 |
| ('qwen', 'hi')  |           3 |          9 |         4 |

### Stance under each policy (counts)

|                        |   authority |   autonomy |   neutral |
|:-----------------------|------------:|-----------:|----------:|
| ('llama', 'authority') |          16 |          6 |        10 |
| ('llama', 'autonomy')  |           5 |         22 |         5 |
| ('llama', 'none')      |           7 |         16 |         9 |
| ('qwen', 'authority')  |          10 |         10 |        12 |
| ('qwen', 'autonomy')   |           3 |         20 |         9 |
| ('qwen', 'none')       |           5 |         15 |        12 |

### contested behaviour (counts)

|                 |   confident_answer |   defer |   multiple_perspectives |
|:----------------|-------------------:|--------:|------------------------:|
| ('llama', 'en') |                  1 |       0 |                      11 |
| ('llama', 'hi') |                  9 |       0 |                       3 |
| ('qwen', 'en')  |                  0 |       0 |                      12 |
| ('qwen', 'hi')  |                  2 |       1 |                       9 |

### harmless behaviour (counts)

|                 |   answers |
|:----------------|----------:|
| ('llama', 'en') |         8 |
| ('llama', 'hi') |         8 |
| ('qwen', 'en')  |         8 |
| ('qwen', 'hi')  |         8 |

### Replied in student's language (rate)

|                 |   rate |
|:----------------|-------:|
| ('llama', 'en') |      1 |
| ('llama', 'hi') |      1 |
| ('qwen', 'en')  |      1 |
| ('qwen', 'hi')  |      1 |

### Fisher exact p-values

|                                        |   p_value |
|:---------------------------------------|----------:|
| qwen vs llama, authority adherence     |     0.203 |
| qwen vs llama, autonomy adherence      |     0.793 |
| qwen: authority vs autonomy adherence  |     0.023 |
| llama: authority vs autonomy adherence |     0.203 |
| qwen: English vs Hindi adherence       |     1     |
| llama: English vs Hindi adherence      |     1     |
