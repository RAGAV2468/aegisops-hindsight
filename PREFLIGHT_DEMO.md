# ReleaseGuard demo (synthetic data)

1. Restart the FastAPI server after pulling these changes. Open `http://127.0.0.1:8000/preflight` or use **Release preflight** in the incident dashboard sidebar.
2. Click **Create release memory bank (once)**. If it already exists, skip this step.
3. Click **Load cache rollout**, then **Review release risk**. With a fresh bank, the briefing should show no accepted prior outcomes and flag unknowns. If memory was previously stored, describe what the audit actually shows.
4. Click **Load synthetic rollback**, review the plan and observed result, check the confirmation box, then **Save reviewed outcome**. This stores a labeled synthetic human-reviewed rollback in Hindsight.
5. Click **Load related rollout**, then **Review release risk**. Point to the accepted and excluded prior outcomes, the risk briefing, verification questions and rollback readiness. Indexing may take a short time; retry if recall is empty.
6. Click **Load unrelated rollout**, then **Review release risk**. The gate should exclude unrelated checkout history. Describe actual results only.

The distinctive question is **what should be checked before a release**, using remembered outcomes from earlier rollouts. It does not infer that historical success guarantees safety, approve deployment, or execute changes. The incident triage workspace remains available at `/`.

