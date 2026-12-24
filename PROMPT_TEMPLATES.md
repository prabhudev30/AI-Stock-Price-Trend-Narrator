# Prompt Templates — Prabhudev B

Five prompt templates I use, each shown before (weak prompt) and after (improved prompt), with my score for the output quality out of 10.

## 1. Historical trend narration (used in AI-48)
- **Before:** "Explain this stock chart."
  Output: generic answer, sometimes predicts future price. Score: **4/10**
- **After:** "You are a financial education assistant. Using only the historical data given (symbol, period, start/end price, moving averages, volatility), explain in simple words what happened in this period. Do not predict future prices. Do not give investment advice. End with one line: 'Historical data does not predict future performance.'"
  Output: clear, grounded explanation, no prediction. Score: **9/10**
- **Lesson:** Give role, data boundary, and forbidden actions.

## 2. Financial term explanation
- **Before:** "What is volatility?"
  Output: textbook definition, hard for beginners. Score: **5/10**
- **After:** "Explain 'volatility' to a college student in 3 lines: one simple meaning, one daily-life example, one line on why investors watch it. No jargon without explanation."
  Output: simple and memorable. Score: **9/10**
- **Lesson:** Audience + structure + length improves answers.

## 3. Code debugging help
- **Before:** "My code has error fix it" + full file paste.
  Output: rewritten code, hard to see what changed. Score: **4/10**
- **After:** "Here is the error message and the 15 lines around it. 1) Tell me the root cause in one line. 2) Show only the corrected lines. 3) Explain why the fix works. Do not rewrite the whole file."
  Output: small, understandable fix. Score: **9/10**
- **Lesson:** Ask for root cause first, minimal change.

## 4. Two-stock comparison
- **Before:** "Compare TCS and Infosys."
  Output: general company info, may be outdated. Score: **5/10**
- **After:** "Compare these two symbols using only the statistics provided (period return, volatility, moving-average trend). Present a small table, then 3 bullet points: stronger trend, higher risk, one caution. No buy/sell recommendation."
  Output: data-based comparison, no advice. Score: **8/10**
- **Lesson:** Force the model to use given data, not memory.

## 5. Email drafting
- **Before:** "Write email to sir about project."
  Output: too casual, missing details. Score: **4/10**
- **After:** "Write a polite email from a student to his trainer. Subject line included. Points: project name AI-48, live link working, tests passed, one question about next improvement. Tone: respectful, short, Indian college style. Sign as Prabhudev B."
  Output: ready-to-send email with small edits. Score: **9/10**
- **Lesson:** Give points, tone, and sign-off format.

## My prompt formula
Role + Task + Data boundary + Output structure + Restrictions + Example/length. This formula raised my average output score from about 4.4/10 to 8.8/10.
