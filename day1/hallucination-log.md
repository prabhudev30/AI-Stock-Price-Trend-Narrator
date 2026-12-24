# Hallucination Log — Prabhudev B

Failures I observed while using AI in this course and in my AI-48 project. I record the failure, the true position, and the fix I applied. Tool names are given only where I actually used that tool in the project; otherwise I write "AI assistant (course exercise)" rather than inventing a run I did not do.

| Question / prompt asked | Answer given (what went wrong) | True answer / correct position | Tool that failed | Fix I applied |
|--------------------------|--------------------------------|-------------------------------|------------------|---------------|
| "Explain this stock chart." | Generic explanation that sometimes predicted the future price | The project is historical and educational only; future prices cannot be predicted from the chart | AI assistant in AI-48 (Groq-powered narration) | Added data boundary + "do not predict / no investment advice" restrictions (Prompt 01) |
| "Compare TCS and Infosys." | General company information that could be outdated, not based on my data | A fair comparison must use only the statistics provided for the chosen period | AI assistant (course exercise) | Forced "using only the statistics provided" + table format (Prompt 04) |
| "My code has error fix it" + full file | Whole file rewritten; the real bug (unsorted dates, text prices) was not identified | Root cause was missing date sorting and numeric conversion before `pct_change()` | AI assistant (course exercise) | Asked for root cause first, minimal corrected lines, and verified numbers by hand (Prompt 03, 2-ai-coding) |
| "What is volatility?" | Textbook definition, hard for a beginner to use | A beginner needs a simple meaning, a daily-life example and why investors watch it | AI assistant (course exercise) | Added audience, 3-line structure and no-unexplained-jargon rule (Prompt 02) |

## Lesson
AI answers sound confident even when they are generic, outdated or unsafe. I now give the data boundary, forbid the unsafe action, and verify numbers and facts myself before using any output.
