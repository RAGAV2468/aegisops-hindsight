Title: I built an incident agent that remembers failed fixes

I built a small incident triage agent using Hindsight memory and Groq. An operator can save reviewed incident symptoms, a reported cause, an attempted fix, and whether it resolved the issue. On a later incident, the agent recalls relevant history and shows which notes were accepted or rejected before generating advice.

The interesting case is a failed fix: remembering it should stop the agent from proposing it as a standalone answer next time. I added a side-by-side baseline and memory comparison to make that behavior inspectable.

It is a local, read-only prototype using synthetic incidents. No automated remediation, and I have not measured production accuracy. I would appreciate feedback on the relevance gate and how to evaluate it against held-out incidents.

Project: [ADD PUBLIC GITHUB URL]
Technical write-up: [ADD PUBLISHED ARTICLE URL]

