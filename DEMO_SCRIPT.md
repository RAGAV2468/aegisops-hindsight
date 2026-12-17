# AegisOps judge demo (about 2 minutes)

## Problem
During an outage, engineers waste time searching old incident notes. AegisOps recalls operator-reviewed outcomes, then checks whether they are relevant before using them to suggest safe next checks.

## Live walkthrough
1. Show the empty or fresh Hindsight bank. Load incident A and compare baseline against memory mode. Both should lack accepted historical evidence.
2. Open Learning center, load synthetic feedback A, confirm review, and save it to Hindsight. This is an operator-reported outcome, not a model-generated fact.
3. Load related incident B and compare again. Point to the accepted memory, incident reference, and more specific diagnostic checks. Show the memory audit. If indexing is delayed, retry after Hindsight has processed the write.
4. Load the synthetic failed-fix feedback and save it. Rerun a related incident; show that a failed fix is recalled as cautionary context rather than recommended as a standalone remedy.
5. Load an unrelated incident. Show rejected memory candidates and explain that unrelated history is withheld from diagnosis.

## What Hindsight does
`/api/learn` calls Hindsight `retain` with reviewed symptoms, reported cause, attempted fix, and outcome. `/api/analyze` calls Hindsight `recall`; a Groq relevance gate accepts only useful statements. The same diagnosis model processes the same current incident in baseline and memory modes; only accepted historical evidence changes. Hindsight persists the memory across sessions. The browser history is just local UI metadata.

## Honest claims
This demo proves the retrieval and feedback loop when live credentials are configured. It does not establish production accuracy or autonomous incident resolution. The dashboard's historical benchmark figures are recorded snapshots, not results from this live run. Use synthetic data and do not display API keys in the recording.

## Submission items
- Public GitHub repository with this source and setup instructions.
- Recorded screen demo of the live sequence above.
- Live project ready on the presenting laptop with `.env` set locally.
- Short explanation of the Hindsight retain, recall, and relevance flow.
- Article, social post, and video by each team member according to the organizer's content guide.
- Band AI Desktop downloaded and used as required by the organizer.

