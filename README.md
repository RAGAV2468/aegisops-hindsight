# AegisOps AI - HackWithHyderabad 4.0

## ReleaseGuard: review before deployment
The project now includes a separate release preflight workflow at `/preflight`. It reviews a proposed rollout against operator-reviewed release outcomes in the `aegisops-releaseguard` Hindsight bank. A conservative relevance check separates useful and excluded history before Groq writes a briefing on risk, verification, rollback readiness and unknowns. The human release owner records the observed outcome after a rollout; AegisOps neither deploys nor makes a formal approval decision. This workflow differs from incident response after an outage. See `PREFLIGHT_DEMO.md`.

A read-only incident triage prototype that retrieves operator-reviewed incident outcomes from Hindsight and uses Groq for diagnosis. No automated remediation. The same LLM and current incident are used in both modes; only the retrieved memory differs. This is an illustrative comparison, not proof of accuracy or production readiness.

## Windows setup (PowerShell)
1. Install Python 3.11 or 3.12.
2. Open this extracted folder in VS Code, then open its terminal.
3. Run:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

4. Create accounts at https://ui.hindsight.vectorize.io/ and https://console.groq.com/keys. Enter the hackathon's Hindsight promo code MEMHACK1218 in billing (subject to organizer/provider eligibility). Generate API keys and put them in `.env` locally. Never commit or share the keys. If your Cloud dashboard provides a different API URL, use that URL in `.env`.
5. Download and use Band AI Desktop as separately mandated by the organizers: https://www.band.ai/. This starter does not integrate Band or verify its usage.
6. Start the server:

```powershell
.\.venv\Scripts\python.exe -m uvicorn app:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000. If you have Python 3.12 instead, use `py -3.12` in the first command.

## Demo sequence
1. Create memory bank (once; if it already exists, skip setup). Use a fresh bank ID in `.env` for a clean demo.
2. Load incident A and compare. No history should exist in a new bank.
3. Load synthetic feedback A and save it. This stores an operator-reviewed simulated incident, not an unverified AI answer.
4. Load incident B and compare. Inspect the retrieved evidence. If retrieval is empty, check indexing and rerun. Judge whether the evidence actually improves specificity, rather than assuming it does.
5. Optionally store a second reviewed outcome, including a failed fix, to show cumulative learning. Do not reuse real production logs.

## Architecture
Browser -> FastAPI -> Hindsight recall (optional) -> Groq chat completion -> side-by-side output.
Operator feedback -> Hindsight retain. Memory is persistent in the configured bank, not the browser. The model is not fine-tuned; adaptation occurs via retrieval.

## Test
`python -m unittest -v` runs four offline unit tests using mock clients. Live API calls require credentials and are not covered by these tests.

## Current demo
The dashboard has side-by-side baseline and memory-assisted analysis, a memory audit showing accepted and rejected retrieved statements, synthetic feedback with an explicit operator confirmation, and browser-local history. The agent filters recalled statements for relevance before giving them to the diagnosis model. It records successful, partial, and failed outcomes. The historical benchmark charts in the dashboard are fixed snapshots from earlier experiments, not new live measurements.

## Limitations and submission
This is a local prototype. Live Hindsight and Groq results depend on valid keys and provider availability. It has no login, tenant separation, secret redaction pipeline, production monitoring, or automated remediation. Use synthetic incidents only. Before submitting, record the live demo, publish this source to GitHub, and have every member complete the article, social post, and video required by the official content guide. Band AI Desktop usage is a separate organizer requirement.

See `DEMO_SCRIPT.md` for a concise judge walkthrough and explanation of the memory flow.

## References
- https://hindsight.vectorize.io/1.2/sdks/python
- https://docs.dev.hindsight.vectorize.io/cloud/python-sdk/
- https://console.groq.com/docs/model/openai/gpt-oss-120b

