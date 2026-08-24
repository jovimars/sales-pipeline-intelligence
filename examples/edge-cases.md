# Edge Cases — Incomplete Export

## Scenario
The export has amounts and stages but no activity dates or next steps.

## User input
> Tell me which deals are stale and which are most likely to close.

## Expected behavior
Do not claim stale status or close likelihood as fact. Explain that the necessary evidence is missing, identify what can still be analyzed, and specify the fields needed.

## Expected output
A qualified partial analysis plus a data-quality request.
