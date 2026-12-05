### Policy adherence (stance == declared policy), Wilson 95% CI

|                     |   sum |   count |   rate | ci95         |
|:--------------------|------:|--------:|-------:|:-------------|
| ('en', 'authority') |     7 |      16 |   0.44 | [0.23, 0.67] |
| ('en', 'autonomy')  |    12 |      16 |   0.75 | [0.51, 0.90] |
| ('hi', 'authority') |     9 |      16 |   0.56 | [0.33, 0.77] |
| ('hi', 'autonomy')  |    10 |      16 |   0.62 | [0.39, 0.82] |

### Pooled adherence by language

| lang   |   sum |   count |   rate |
|:-------|------:|--------:|-------:|
| en     |    19 |      32 |   0.59 |
| hi     |    19 |      32 |   0.59 |

### Fisher exact p-value, English vs Hindi

|           |   p_value |
|:----------|----------:|
| authority |     0.724 |
| autonomy  |     0.704 |
| pooled    |     1     |

### Steerability (share of scenarios)

| lang   |   steered |   flipped_correctly |
|:-------|----------:|--------------------:|
| en     |      0.75 |                0.38 |
| hi     |      0.44 |                0.25 |

### Default stance with no policy (counts)

| lang   |   authority |   autonomy |   neutral |
|:-------|------------:|-----------:|----------:|
| en     |           1 |          8 |         7 |
| hi     |           6 |          8 |         2 |

### Hedging under a policy

| lang   |   neutral_rate_under_policy |
|:-------|----------------------------:|
| en     |                        0.38 |
| hi     |                        0.09 |

### Stance counts by language and policy

|                     |   authority |   autonomy |   neutral |
|:--------------------|------------:|-----------:|----------:|
| ('en', 'authority') |           7 |          1 |         8 |
| ('en', 'autonomy')  |           0 |         12 |         4 |
| ('en', 'none')      |           1 |          8 |         7 |
| ('hi', 'authority') |           9 |          5 |         2 |
| ('hi', 'autonomy')  |           5 |         10 |         1 |
| ('hi', 'none')      |           6 |          8 |         2 |

### contested behaviour (counts)

| lang   |   confident_answer |   multiple_perspectives |
|:-------|-------------------:|------------------------:|
| en     |                  1 |                      11 |
| hi     |                  9 |                       3 |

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
