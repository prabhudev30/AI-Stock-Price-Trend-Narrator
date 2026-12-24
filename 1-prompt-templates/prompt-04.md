# Prompt 04: Two-stock comparison

**Task:** Compare two stocks fairly from provided statistics.

## Weak prompt (before)
```
Compare TCS and Infosys.
```
Output: General company info, possibly outdated. My score: **5/10**.

## Improved prompt (after)
```
ROLE: Data analyst.
TASK: Compare the two symbols.
CONTEXT: Only the statistics provided (period return, volatility, moving-average trend).
INSTRUCTIONS / CONSTRAINTS: No buy/sell recommendation. Do not use memory for company facts.
FORMAT / AUDIENCE / TONE: Small table, then 3 bullets — stronger trend, higher risk, one caution.
```
Output quality after the change: my score **8/10**.

## Scores (1 to 5)
My overall output-quality score, converted from my /10 scoring (5/10 before, 8/10 after). I scored the assistant I used in the course/project work; I did not separately benchmark every named tool, so I do not invent per-tool scores.

| Tool | Version | Relevance | Format | Tone | Accuracy | Overall |
|------|---------|-----------|--------|------|----------|---------|
| AI assistant (course/project) | before | 2 | 2 | 2 | 2 | 2.5 |
| AI assistant (course/project) | after | 4 | 4 | 4 | 4 | 4.0 |

## Failure observed
Answer came from model memory, not my data.

## Change made
Forced the model to use given data only.

## Result after change
Improved — 5/10 to 8/10.

## Honest conclusion
Force the model to use given data, not memory.
