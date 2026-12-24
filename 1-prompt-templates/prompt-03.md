# Prompt 03: Code debugging help

**Task:** Find and fix a bug in my Python data code.

## Weak prompt (before)
```
My code has error fix it (+ full file paste)
```
Output: Rewritten code; hard to see what changed or why. My score: **4/10**.

## Improved prompt (after)
```
ROLE: Debugging partner.
TASK: Find the root cause and fix only the faulty lines.
CONTEXT: Error message plus the 15 lines around it.
INSTRUCTIONS / CONSTRAINTS: 1) Root cause in one line. 2) Only corrected lines. 3) Why the fix works. Do not rewrite the whole file.
FORMAT / AUDIENCE / TONE: Short, step-by-step, for a student.
```
Output quality after the change: my score **9/10**.

## Scores (1 to 5)
My overall output-quality score, converted from my /10 scoring (4/10 before, 9/10 after). I scored the assistant I used in the course/project work; I did not separately benchmark every named tool, so I do not invent per-tool scores.

| Tool | Version | Relevance | Format | Tone | Accuracy | Overall |
|------|---------|-----------|--------|------|----------|---------|
| AI assistant (course/project) | before | 2 | 2 | 2 | 2 | 2.0 |
| AI assistant (course/project) | after | 4 | 4 | 4 | 4 | 4.5 |

## Failure observed
AI rewrote instead of diagnosing.

## Change made
Asked for root cause first and minimal change.

## Result after change
Improved — 4/10 to 9/10.

## Honest conclusion
Ask for root cause first, minimal change.
