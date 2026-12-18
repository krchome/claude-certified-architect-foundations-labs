---
name: case-review
description: Review one fictional ParcelDesk order using local fixture evidence and report unknowns and a safe next action. Use when reviewing a case, not when implementing code.
disable-model-invocation: true
argument-hint: "[order-id]"
---
Review case $ARGUMENTS, provided it is a fictional ID from fixtures/orders.json.
1. Read the relevant fixture and project rules.
2. Identify the observed delivery state, eligibility and source.
3. List facts that are missing or unverified; do not infer approval.
4. Return Evidence / Unknowns / Safe next action.
5. Do not write any files or call any external services.
