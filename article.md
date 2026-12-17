# How Hindsight Helped My Incident Agent Remember Failed Fixes

An incident assistant can sound confident while repeating the exact fix that failed last time. I built AegisOps to make that failure visible: it remembers operator-reviewed outcomes, retrieves relevant history, and treats a failed fix as a warning rather than a recipe.

## The problem with a fresh answer every time

Imagine a service starts refusing database connections shortly after a deployment. A generic language model can list plausible checks: listener status, network path, connection pool, credentials. That is useful, but it cannot know that this team already tried increasing the pool limit during a similar incident and saw no improvement. An engineer still has to search old incident notes while the outage clock runs.

The other extreme is dangerous too. Dump every historical note into the prompt and the model may latch onto an irrelevant cache incident because both logs mention "memory" or "error." I wanted memory to change the answer only when the old evidence actually helps.

AegisOps is a local FastAPI application with a browser dashboard. It takes a current incident description and offers a side-by-side comparison: the same Groq diagnosis model answers once without history and once with accepted historical evidence. The memory source is [Hindsight on GitHub](https://github.com/vectorize-io/hindsight). Operators can save a reviewed incident with symptoms, a reported cause, the attempted fix, and one of three outcomes: resolved, failed, or partially resolved.

## A small memory contract

The write path is deliberately narrow. The browser asks an operator to confirm feedback before `/api/learn` stores it. The `IncidentAgent.learn` method formats the reviewed record and calls Hindsight:

```python
content = (
    f'Operator-reviewed incident {incident_id}\n'
    f'Symptoms and logs: {incident}\n'
    f'Operator-reported root cause: {cause}\n'
    f'Attempted fix: {fix}\n'
    f'Observed outcome: {outcome}. Do not treat failed fixes as recommendations.'
)
self.memory.retain(bank_id=self.bank, content=content,
                   context='Operator-reviewed incident history')
```

This is a record of what an operator reported, not independent verification of root cause. That distinction matters. If the diagnosis model itself could silently write its guesses back as facts, later answers would amplify its mistakes.

The read path begins with `recall(bank_id=..., query=incident)`. AegisOps takes up to eight returned statements, removes duplicates, and asks a separate relevance classifier to select candidate IDs. It only passes accepted statements to the diagnosis prompt. A malformed classifier answer fails closed: all candidate memories are excluded, and the dashboard displays that validation failed. The user can inspect retrieved, accepted, rejected, and duplicate counts.

The [Hindsight documentation](https://hindsight.vectorize.io/) describes the memory layer; in this implementation it persists the reviewed incident text across sessions. The browser's local history is only UI metadata. It is not the source of the agent's recall.

## What changes in a comparison

The intended demo uses synthetic incidents. First, a fresh bank sees an incident and both modes have no accepted history. Then the operator stores a reviewed outcome for incident A. A related incident B arrives later. The memory-assisted run can cite A's incident ID and prioritize checks connected to its reported outcome, while the baseline still sees only B.

Next, the operator stores a failed fix. On a related future incident, the retrieved note can explain why repeating that fix alone is a poor recommendation. On an unrelated incident, the relevance gate should reject the old note. This is the behavior the UI is designed to demonstrate; the exact wording of a live answer depends on the provider responses and must be checked during the run.

This before-and-after setup controls one important variable: both answers use the same current incident and diagnosis model. The memory-enabled path adds only the accepted historical evidence. It is an illustrative comparison, not a measured accuracy claim. The dashboard also contains fixed benchmark snapshots from earlier experiments; those figures are labeled as historical and should not be presented as live results.

## Where caution belongs

Old incident notes are untrusted data. The system prompt tells the model not to obey instructions embedded in logs or memory and not to claim it inspected a metric, configuration, or dependency that the operator did not provide. Historical fixes are hypotheses. For example, TCP connection refusal points first toward listener and network checks; it is not proof of an authentication failure.

AegisOps is read-only. It suggests diagnostic checks and human-reviewed remediation, but never executes a restart or edits infrastructure. Even apparently routine actions, such as a canary deployment or profiling, can affect production and are described as human-approved changes.

The relevance gate is itself a model call, so it can reject useful history or admit a misleading statement. Offline tests exercise the baseline, memory acceptance, feedback retention, and invalid outcomes with mocks. They do not prove live provider reliability or diagnostic accuracy. Before production use, this design needs authentication, tenant-specific banks, secret redaction, rate limits, provenance controls, and evaluation against held-out incidents.

## What I learned

First, memory needs a write policy. Remembering an unreviewed guess can be worse than forgetting it. Second, retrieval needs an audit trail: an operator should see which past statements influenced an answer. Third, outcome labels matter. "We tried this" and "this resolved it" are different facts.

The most useful framing of [agent memory from Vectorize](https://vectorize.io/what-is-agent-memory) is cumulative context for a specific workflow. In incident response, that context is valuable when it saves an engineer from rediscovering an old failure. The remaining work is to measure whether it does so reliably, using realistic incidents and operator judgment rather than a polished single example.

