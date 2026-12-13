# Bounded UI runtime audit — 2026-12-14

## Scope

This pass was limited to the Digital Twin/IFC visualization path in
`frontend/src/components/Operations.tsx` and its API contract in
`backend/app/main.py`. Existing user artifacts, including
`sample_data/reports/northstar_weekly_progress.pdf`, were not changed.

## Finding and fix

`GET /api/v1/bim/models?project_id=1` and
`GET /api/v1/bim/models/{model_id}/elements` intentionally return JSON arrays.
When either array was empty, the Digital Twin page rendered an empty KPI/table
region with no explanation or next action. The page now shows an explicit
empty state for a project without IFC models and a separate empty state when a
model has no parsed elements. The existing populated model and element
rendering path is unchanged.

The frontend navigation test now protects both messages and the Digital Twin
render branch.

## Verification boundary

- `git diff --check`: passed.
- Frontend navigation/static contract tests: 2 passed with the installed Node
  test runner.
- `npm run lint` and `npm run typecheck` could not start because the existing
  checkout does not expose `eslint` or `tsc`; no npm packages were installed.
- Backend pytest: 24 passed; Ruff check and Python compile checks passed.
- No browser inspection, screenshot, visual score, or production UI claim is
  made in this audit because frontend package installation/browser execution is
  outside this bounded source-level pass.
