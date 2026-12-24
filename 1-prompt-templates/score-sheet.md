# Day 2 Score Sheet — Prabhudev B

## Summary of my 5 prompts
Scores are my own output-quality scores for the assistant I used in course/project work (see each prompt file). I did not separately benchmark every named tool, so "best tool" is recorded honestly as the course/project assistant rather than an invented winner.

| Prompt | Best tool | Before avg (/10) | After avg (/10) | Improved? |
|--------|-----------|------------------|-----------------|-----------|
| prompt-01 | AI assistant (course/project) | 4 | 9 | Yes |
| prompt-02 | AI assistant (course/project) | 5 | 9 | Yes |
| prompt-03 | AI assistant (course/project) | 4 | 9 | Yes |
| prompt-04 | AI assistant (course/project) | 5 | 8 | Yes |
| prompt-05 | AI assistant (course/project) | 4 | 9 | Yes |
| **Average** |  | **4.4** | **8.8** | **Yes** |

## Prompt patterns at scale (10 emails)
Exercise: classify each fictional email in [../lab-inputs/sample-emails.md](../lab-inputs/sample-emails.md) as complaint, query or feedback, replying with ONE word. My classification, with my reasoning — this is my exercise work, checked by reading each email for what the sender mainly wants:

| # | My label | Why |
|---|----------|-----|
| 1 | complaint | Cracked screen, wants replacement — something went wrong |
| 2 | query | Asking delivery place and time — information request |
| 3 | feedback | Praise for packaging and early delivery |
| 4 | complaint | Charged twice, wants it fixed today |
| 5 | query | Asking if address can be changed |
| 6 | feedback | Likes the app, suggests dark mode |
| 7 | complaint | Sarcasm: "Thanks for nothing", refund waiting 3 weeks |
| 8 | complaint | Sarcasm: "Really impressive" about late delivery |
| 9 | query | Mixed: praise plus a return question; main ask is the question |
| 10 | query | Requesting last month's invoice |

Lesson: sarcasm (7, 8) and mixed emails (9) are where a one-word label is hardest. Clearer label rules and a few worked examples (few-shot) help: "label by the sender's main ask; sarcasm about a problem is a complaint." Format discipline matters too — one word only, no explanation, or the output cannot be counted automatically.

## Break it on purpose (conflicting constraints)
What I observed when constraints conflict (for example "explain in one line" + "give full details with examples"): the assistant usually follows the last or strongest instruction and quietly drops the other, without warning me. My fix: number my constraints, state the priority ("length limit wins over detail"), and check the output against every constraint myself.

## Responsible AI checklist
- [x] I verified facts against a trusted source — project numbers are calculated by my Python code and checked by hand/tests; AI only explains them
- [x] I did not paste personal or confidential data — lab emails are fictional; API keys stay in environment variables / Streamlit secrets, never in code or chat
- [x] I recorded where the AI failed, not only where it worked — see day1/hallucination-log.md and each prompt's failure section
