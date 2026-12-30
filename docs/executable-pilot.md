# Five deterministic executable skill pilots

These are pure Python calculations for five original definitions from PR #5: deposit maturity ladder, customer concentration, inventory variance, forecast interval calibration and budget commitment availability. They are local, allowlisted and must not be exposed to the cloud runtime until separate authorization, schema review, and integration tests. Fixture tests verify representative arithmetic, boundaries and rejection of invalid inputs; they do not certify all instructions or accounting outcomes. Input record limits, finite decimal strings and limits on numeric precision protect the pilot. No external integrations, credentials, model calls or writes to business systems.

Example:
```sh
echo '{"as_of":"2026-12-30","records":[{"id":"1","currency":"BDT","maturity":"2027-01-29","amount":"200.20"}]}' | python -m executors.pilot deposit-maturity-ladder
python -m unittest discover -s tests -v
```

These handlers intentionally require supplied data, use no exchange rates, and never make credit decisions. Remaining semantic/edge-case coverage, independent human validation and authenticated runtime integration are required. Distinguish tested local calculation handlers from production-ready executable skills.
