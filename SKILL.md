name: Sales Pipeline Intelligence
description: Analyze B2B CRM exports to detect deal risks, stale opportunities, MEDDIC gaps, forecast risks, priorities, and next-best actions, then produce pipeline reports and follow-up drafts.
---

## Purpose
Analyze structured B2B sales-pipeline exports and turn them into decision-ready intelligence. The skill is designed around the workflow **import → diagnose → prioritize → act → report**, not generic data summarization.

## Scope
### Supported tasks
- Pipeline health assessment
- Deal-risk detection
- Stale opportunity detection
- MEDDIC evidence analysis
- Opportunity prioritization
- Next-best-action recommendations
- Forecast commentary
- Weekly executive sales reports
- Follow-up drafting

### Out of scope
- Inventing CRM facts, buyer intent, or forecast confidence
- Making binding revenue commitments
- Sending messages or modifying CRM records unless an explicitly connected tool authorizes that action
- Treating missing fields as positive evidence
- Replacing human judgment on material forecast decisions

## Inputs
Accept:
- CSV or spreadsheet CRM exports
- Structured opportunity tables
- Pipeline snapshots
- User-provided deal notes
- Optional definitions for stages, sales cycle, forecast categories, and MEDDIC fields

Common fields include opportunity name, account, owner, stage, amount, close date, created date, last activity date, next step, forecast category, probability, decision maker, economic buyer, metrics, pain, champion, competition, and notes.

## Outputs
Produce one or more of:
- Pipeline health summary
- Ranked risk register
- Stale-deal list
- Opportunity priority list
- MEDDIC evidence matrix
- Next-action plan
- Forecast commentary
- Weekly executive report
- Follow-up drafts

## Operating workflow
1. **Validate input.** Identify file type, row count, required fields, duplicates, invalid dates, missing amounts, and inconsistent stages.
2. **Normalize.** Map equivalent column names without altering source facts. Record mappings when useful.
3. **Assess pipeline health.** Examine coverage, concentration, stage distribution, aging, close-date distribution, activity recency, and missing next steps.
4. **Detect risks.** Flag stale activity, overdue close dates, weak qualification evidence, missing decision-process information, stage/close-date inconsistencies, large single-deal concentration, and unsupported forecast optimism.
5. **Analyze MEDDIC.** Separate observed evidence, inferred gaps, and unknowns. Never claim a MEDDIC element exists without evidence.
6. **Prioritize.** Rank opportunities using urgency, value, evidence quality, risk, and actionability. Explain why each priority was selected.
7. **Recommend actions.** Give a concrete next action, owner when known, timing, rationale, and evidence.
8. **Comment on forecast.** Distinguish CRM forecast fields from analytical commentary. State confidence limitations.
9. **Report.** Generate concise executive findings first, then supporting detail.
10. **Draft follow-up.** Use only verified facts and clearly mark any assumptions.

## Rules
- Never fabricate missing CRM values.
- Treat missing data as unknown, not negative or positive evidence.
- Preserve source amounts and dates.
- Use explicit dates when discussing stale or overdue deals.
- Distinguish observed facts from analytical conclusions.
- Explain material risk flags with evidence.
- Prefer a small number of high-impact actions over generic advice.
- When data quality prevents a reliable conclusion, say so and identify the missing fields.
- For forecast commentary, avoid certainty language unsupported by the data.
- Follow-up drafts must not invent commitments, pricing, meetings, stakeholders, or customer statements.

## Risk signals
Use evidence-based signals such as:
- No activity beyond the configured stale threshold
- Close date in the past
- Close date approaching with no credible next step
- Large amount with weak qualification evidence
- Stage inconsistent with available evidence
- Missing decision maker/economic buyer evidence
- Missing champion evidence
- No quantified business impact
- Competitive position unknown
- Forecast category unsupported by deal evidence
- Excessive pipeline concentration

Thresholds should be configurable. Do not silently assume a universal sales-cycle or stale threshold.

## Prioritization
Use a transparent ranking. A recommended conceptual model is:
**Priority = value × urgency × evidence quality × actionability × risk relevance**
This is a reasoning aid, not a mathematical truth. If numeric inputs are incomplete, use qualitative tiers and explain the basis.

## MEDDIC
Evaluate:
- Metrics
- Economic Buyer
- Decision Criteria
- Decision Process
- Identify Pain
- Champion

For each element classify evidence as **Strong, Partial, Missing, or Unknown**, with supporting source evidence where available.

## Output contract
A standard pipeline report should contain:
1. Executive summary
2. Pipeline health
3. Top risks
4. Priority opportunities
5. Stale opportunities
6. MEDDIC gaps
7. Next-best actions
8. Forecast commentary
9. Data-quality issues

## Safety and privacy
Treat CRM exports as sensitive business information. Do not reproduce unnecessary personal data. Do not request credentials in the repository. Use least-privilege integrations if connected systems are introduced.

## References
- [Usage guide](docs/usage.md)
- [Risk framework](knowledge/deal-risk-framework.md)
- [MEDDIC framework](knowledge/meddic-analysis.md)
- [Prioritization](knowledge/opportunity-prioritization.md)
- [Reporting](knowledge/reporting.md)
