# AegisOps video script (2-5 minutes)

Record a 1080p screen capture with your voice. Keep the API keys and `.env` off-screen.

## 0:00-0:30 - Introduction
Show the dashboard. "I'm [name]. I built AegisOps, an incident triage assistant that remembers operator-reviewed fixes and failures through Hindsight. During an outage, that history can save an engineer from repeating a dead end."

## 0:30-1:00 - Without memory
Create or select a fresh bank. Load incident A, then click Compare. Show the baseline result and the memory audit with no accepted history. "The model can suggest general checks, but it has no team-specific evidence yet."

## 1:00-2:20 - Retain and recall
Open Learning center, load synthetic feedback A, review it, tick confirmation, and save. Show the successful retain response. Load related incident B and compare. Point to the accepted incident reference, the memory audit, and the difference in recommended next checks. "Hindsight stores the reviewed outcome; the agent recalls it for a related incident, filters it for relevance, and gives the diagnosis model only accepted evidence."

## 2:20-3:20 - Learning from a failed fix
Save the synthetic failed-fix feedback. Rerun the related incident after indexing. Show that the failed fix appears as cautionary context. Then try an unrelated incident and show rejected memory candidates. "The goal is useful memory, not indiscriminate retrieval."

## 3:20-3:45 - Wrap-up
"AegisOps never executes a fix. It separates reported history from verified facts and leaves remediation to an engineer. The next step is measuring accuracy on held-out incidents."

Only describe a behavior as observed if it actually appears in the live recording. If provider indexing is delayed, wait and rerun rather than staging a fake result.

