# Prompt 01: Historical trend narration (used in AI-48)

**Task:** Explain a historical stock trend in simple words without predicting the future.

## Weak prompt (before)
```
Explain this stock chart.
```
Output: Generic answer, sometimes predicted future price. My score: **4/10**.

## Improved prompt (after)
```
ROLE: Financial education assistant.
TASK: Explain what happened in the given historical period in simple words.
CONTEXT: Only the historical data given (symbol, period, start/end price, moving averages, volatility).
INSTRUCTIONS / CONSTRAINTS: Do not predict future prices. Do not give investment advice. End with: 'Historical data does not predict future performance.'
FORMAT / AUDIENCE / TONE: Short simple explanation for a beginner.
```
Output quality after the change: my score **9/10**.

## Scores (1 to 5)
My overall output-quality score, converted from my /10 scoring (4/10 before, 9/10 after). I scored the assistant I used in the course/project work; I did not separately benchmark every named tool, so I do not invent per-tool scores.

| Tool | Version | Relevance | Format | Tone | Accuracy | Overall |
|------|---------|-----------|--------|------|----------|---------|
| AI assistant (course/project) | before | 2 | 2 | 2 | 2 | 2.0 |
| AI assistant (course/project) | after | 4 | 4 | 4 | 4 | 4.5 |

## Failure observed
The AI spoke beyond the data and tried to predict.

## Change made
Added role, data boundary and forbidden actions.

## Result after change
Improved — 4/10 to 9/10.

## Honest conclusion
Give role, data boundary, and forbidden actions.
