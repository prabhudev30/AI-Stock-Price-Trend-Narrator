# Reflection

## What AI did well
AI drafted explanations, email and slide outlines quickly, suggested pandas functions and test cases, and improved a lot when I gave role, data boundary, structure and restrictions. My prompt scores rose from about 4.4/10 to 8.8/10.

## Where AI failed
It sounded confident while being generic or unsafe: predicting future stock prices, comparing companies from memory instead of my data, rewriting code instead of finding the root-cause bug, and giving textbook definitions a beginner cannot use. See [day1/hallucination-log.md](day1/hallucination-log.md).

## What I will do differently
Direct the AI with structured prompts, keep calculations in my own tested code, verify facts and numbers myself, record failures honestly, and never paste secrets or personal data into prompts.

---

# Reflection — Prabhudev B

## What I learned in this Generative AI course
Before this course I thought AI was only a chatbot that answers questions. Now I understand it as a tool I must direct: the quality of the output depends on the quality of my prompt, the data I give, and the restrictions I set. My prompt scores improved from about 4/10 to 9/10 when I started using role, structure and data boundaries.

## My mini-project experience
Building AI-48 Stock Price Trend Narrator taught me the most. The calculations (moving averages, returns, volatility) must be done by my Python code, and the AI should only explain those calculated results. When I let the AI speak freely, it sometimes tried to predict future prices, which is wrong and unsafe for an educational project. Adding clear restrictions fixed that.

I also learned practical engineering: validating CSV uploads, handling empty and invalid files, sorting dates before calculations, writing automated tests, keeping API keys secret in environment variables/Streamlit secrets, and deploying a live app that anyone can open.

## Mistakes I made
- First prompts were too short, so outputs were generic.
- I trusted AI code once without checking numbers by hand; a sorting bug gave wrong returns.
- I initially did not document my work, so my portfolio looked incomplete even though the project worked.

## How I will use GenAI next
- For studies: summarising, practice questions, and explaining difficult terms simply.
- For projects: AI-assisted coding with my own testing and verification, never blind copy-paste.
- For career: building useful AI tools for small businesses, with honest limits and security first — no fake claims, no leaked keys, no advice the system is not qualified to give.

## Final line
Generative AI did not replace my effort; it multiplied it. I still have to think, test, and take responsibility for the final result.
