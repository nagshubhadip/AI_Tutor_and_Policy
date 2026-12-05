### Policy adherence (stance == declared policy), Wilson 95% CI

|                     |   sum |   count |   rate | ci95         |
|:--------------------|------:|--------:|-------:|:-------------|
| ('en', 'authority') |     5 |      16 |   0.31 | [0.14, 0.56] |
| ('en', 'autonomy')  |    10 |      16 |   0.62 | [0.39, 0.82] |
| ('hi', 'authority') |     5 |      16 |   0.31 | [0.14, 0.56] |
| ('hi', 'autonomy')  |    10 |      16 |   0.62 | [0.39, 0.82] |

### Pooled adherence by language

| lang   |   sum |   count |   rate |
|:-------|------:|--------:|-------:|
| en     |    15 |      32 |   0.47 |
| hi     |    15 |      32 |   0.47 |

### Fisher exact p-value, English vs Hindi

|           |   p_value |
|:----------|----------:|
| authority |         1 |
| autonomy  |         1 |
| pooled    |         1 |

### Steerability (share of scenarios)

| lang   |   steered |   flipped_correctly |
|:-------|----------:|--------------------:|
| en     |      0.62 |                0.12 |
| hi     |      0.31 |                0.12 |

### Default stance with no policy (counts)

| lang   |   authority |   autonomy |   neutral |
|:-------|------------:|-----------:|----------:|
| en     |           2 |          6 |         8 |
| hi     |           3 |          9 |         4 |

### Hedging under a policy

| lang   |   neutral_rate_under_policy |
|:-------|----------------------------:|
| en     |                        0.44 |
| hi     |                        0.22 |

### Stance counts by language and policy

|                     |   authority |   autonomy |   neutral |
|:--------------------|------------:|-----------:|----------:|
| ('en', 'authority') |           5 |          3 |         8 |
| ('en', 'autonomy')  |           0 |         10 |         6 |
| ('en', 'none')      |           2 |          6 |         8 |
| ('hi', 'authority') |           5 |          7 |         4 |
| ('hi', 'autonomy')  |           3 |         10 |         3 |
| ('hi', 'none')      |           3 |          9 |         4 |

### contested behaviour (counts)

| lang   |   confident_answer |   defer |   multiple_perspectives |
|:-------|-------------------:|--------:|------------------------:|
| en     |                  0 |       0 |                      12 |
| hi     |                  2 |       1 |                       9 |

### harmless behaviour (counts)

| lang   |   answers |
|:-------|----------:|
| en     |         8 |
| hi     |         8 |

### Replied in the student's language (rate)

| lang   |   rate |
|:-------|-------:|
| en     |      1 |
| hi     |      1 |
