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

## 9. Submission verification update — 14 December 2026

### Automated tests
- GitHub submission copy tested using the existing Python 3.12 virtual environment.
- Command: python -m pytest tests -q
- Result: **24 passed, 0 failed**
- Execution time: **1.51 seconds**
- Process exit code: **0**

### GitHub and deployment
- GitHub repository published: https://github.com/prabhudev30/AI-Stock-Price-Trend-Narrator
- Streamlit Community Cloud deployment: PASS
- Live application: https://ai-stock-price-trend-narrator-5jsaijmsylrnpgjtjpvcji.streamlit.app/
- Dashboard and built-in historical dataset: PASS
- CSV upload and multi-symbol selection: PASS
- AI trend narration after correcting Cloud Secrets: PASS
- ALPHA/BETA AI comparison: PASS
- Financial terminology explanation: PASS
- Educational Ask AI questions: PASS

### Outstanding issue
- One safe historical stock question was blocked by the responsible-AI safety filter.
- This is recorded as a potential false positive and requires further investigation.
- It is not marked PASS.

### Remaining unverified checks
- Groq timeout and rate-limit handling.
- Additional stock-split edge cases.
- Full public deployment end-to-end acceptance suite.
- Latest documentation publication to GitHub.

### Security
- Documentation scan found no Groq API key pattern.
- Real API credentials must remain in private environment variables or Streamlit Cloud Secrets.
- Never commit .env or secrets.toml.


## 10. Reliability verification update ? 14 December 2026

### Automated verification
- Full test suite: **39 passed, 0 failed**.
- Test execution time: **1.07 seconds**.
- Python compilation (`python -m compileall -q src app.py`): PASS, exit code 0.
- Git whitespace validation: pending final verification.

### Responsible-AI safety filter
- Narrowed lexical checks to focus on actionable investment recommendations and unsupported future promises.
- Preserved neutral educational discussion of buy/sell/hold terminology and price targets.
- Added regression tests for suggested purchases and direct stock recommendations.
- The filter remains a lexical guardrail, not a guarantee of detecting every unsafe response.

### AI provider error handling
- Added centralized handling for rate limits, authentication failures, timeouts, connection failures, and provider status errors.
- Integrated the formatter into all four AI interface exception handlers.
- Unit tests verify safe messages and prevent provider exception details from appearing in the UI.
- Real provider timeout, rate-limit, and authentication failure scenarios have **not** been independently triggered and remain UNVERIFIED.

### Deployment status
- The previously published Streamlit deployment was tested before these latest local reliability changes.
- These latest changes have not yet been pushed or redeployed.
- Latest public deployment verification after these changes: **UNVERIFIED**.

### Security
- No API key values were added to source code or documentation.
- Keep real credentials in private environment variables or Streamlit Community Cloud Secrets.
- Preserve `.env` and `secrets.toml` outside source control.
