# AI-48 Test Log — Stock Price Trend Narrator

Verification date: 14 December 2026

## 1. Automated tests

Command:
`.\.venv\Scripts\python.exe -m pytest tests -q`

Latest verified result: **24 passed, 0 failed**
Execution time: 0.35 seconds

| Test area | Result |
|---|---|
| Automated project test suite | PASS |
| Total automated tests | 24 PASS |

## 2. Responsible-AI safety filter checks

Verification date: 14 December 2026

Latest verified result: **13/13 PASS**

The checks covered:
- Neutral historical explanations.
- Neutral educational discussion of buy/sell/hold terminology.
- Direct buy and sell instructions.
- Suggested holding language.
- Target and target-price language.
- Future price-rise language.
- Empty AI responses.
- Explicit buy, sell and hold recommendations.

The safety filter is a lexical screening guardrail, not a guarantee that every unsafe response will be detected.

## 3. Manual application tests

| Test | Result |
|---|---|
| Included 600-row sample dataset | PASS |
| CSV upload with valid stock data | PASS |
| Detection of two stock symbols | PASS |
| Invalid CSV missing required columns | PASS |
| Empty CSV rejection | PASS |
| ALPHA vs BETA AI comparison display | PASS |
| Moving average terminology explanation | PASS |
| Unwanted DeltaGenerator output removed | PASS |

## 4. Dataset verification

- Records: 600
- Symbols: ALPHA and BETA
- Date coverage: 02 January 2025 – 25 February 2026
- Required columns validated successfully.

## 5. AI and analytics verification

- Pandas calculates historical statistics locally.
- AI comparison displays historical differences.
- Moving average explanation displays correctly.
- AI output is checked using the safety validation module.
- Historical analysis does not constitute investment advice.

## 6. Responsible AI

- Educational-use disclaimer displayed.
- No personalized buy, sell or hold recommendations.
- No guaranteed future-price predictions.
- API keys must remain outside source control.
- AI receives compact statistics rather than the entire uploaded CSV.

## 7. Prompt improvement

One prompt improvement was previously recorded in `src/groq_client.py`.

The recorded retest returned a non-empty explanation.

Comparative improvement was not conclusively established because no formal before-and-after scoring rubric was used.

## 8. Pending verification

- All required manual acceptance scenarios.
- Groq timeout and rate-limit handling.
- Additional stock-split edge-case verification.
- Final README review.
- GitHub publication of the latest verified changes.
- Streamlit Community Cloud deployment.
- Public deployment end-to-end testing.

These items must not be marked PASS until tested.
