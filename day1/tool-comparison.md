# Tool Comparison (Day 1) — Prabhudev B

Honest note: I did not run a separate controlled benchmark of every tool on the same questions, so I do not invent scores for runs I did not do. The comparison below records what I actually observed in course exercises and in my AI-48 project, and what I check for in any tool.

| Tool / assistant | Accuracy (1-5) | Clarity (1-5) | Admitted uncertainty? (Y/N) | Notes from my use |
|------------------|----------------|---------------|-----------------------------|-------------------|
| AI assistant used in course exercises | 3 before better prompts, 4-5 after | 3 before, 4-5 after | N — sounded confident even when generic | Quality depended mostly on my prompt: role + data boundary + format raised my average output score from about 4.4/10 to 8.8/10 (see 1-prompt-templates) |
| Groq API (inside AI-48) | 4 with restrictions, 2 without | 4 | N | Fast narration of calculated data; without restrictions it tried to predict prices, so the app restricts it to explaining Python-calculated historical results only |
| ChatGPT / Gemini / Claude / Copilot | Not separately scored | Not separately scored | — | I will not claim scores I did not measure. My checklist for any of them: does it follow the format, stay inside the given data, admit uncertainty, and avoid unsafe advice? |

## What I learned
The tool matters less than the prompt and the verification. A weak prompt gets a generic or unsafe answer from any tool; a structured prompt with a data boundary and restrictions gets a usable answer, and I still verify facts and numbers myself.
