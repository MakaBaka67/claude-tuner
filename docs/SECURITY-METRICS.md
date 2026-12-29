# Security metrics and OpenSSF assessments

Claude Tuner uses OpenSSF Scorecard to assess repository security practices and
publishes SARIF results to GitHub code scanning when the workflow has the required
permissions.

## Run and inspect Scorecard

- Workflow: [OpenSSF Scorecard](../.github/workflows/scorecard.yml)
- Results: GitHub repository **Security → Code scanning** (after a successful run).
- Official project: https://github.com/ossf/scorecard
- Scorecard documentation: https://scorecard.dev/

The workflow runs on pushes to `main`, weekly, and by manual dispatch. Its result
is an assessment of security practices. It is not a certification and does not
prove that a dependency or integration is safe.

## Criticality Score is different

The OpenSSF Criticality Score is a separate project that estimates the importance
and influence of open-source projects in their ecosystem. It uses a 0–1 score and
is not calculated by the Scorecard workflow.

- Criticality Score project: https://github.com/ossf/criticality_score

Do not use a Scorecard security score as evidence for a Criticality Score threshold.
If a public Criticality Score becomes available for this repository, record its
source, value, and measurement date in [ECOSYSTEM-IMPACT.md](ECOSYSTEM-IMPACT.md).

## Reporting

Do not add a numeric security badge or claim a score until the workflow has run and
the result has been independently checked. Record the date and any important
limitations when reporting results.
