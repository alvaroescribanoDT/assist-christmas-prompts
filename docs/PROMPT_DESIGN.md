# Prompt design

The catalog was tested in **three Dynatrace environments** (a demo environment and two real customer
environments, with different module coverage) and iterated over five versions. This document summarises the
rules that came out of those tests; it contains no customer data. Example phrases are quoted in Spanish, the
language the prompts are written in.

## Rules

1. **One dimension per prompt.** Single-question prompts work better than ones that mix several (for example,
   browser + device + country was split into two prompts).
2. **Direct measures, not derived ones.** Prefer “average and peak usage” over “margin per replica” or “days
   until exhausted”: calculated quantities fail when a base metric is missing.
3. **Fix the unit and the comparison base in the prompt itself** (“in milliseconds”, “percentage of what was
   requested”). Without it, unit errors of up to 1,000× appear.
4. **Separate evidence from hypothesis** with a structure (“Observado: … / Hipótesis: …”). Asking “do not
   speculate” does not work; asking for the structure does.
5. **Allow “fewer than 5”.** “Si hay menos de 5 casos reales, devuelve solo esos” avoids padding the top 5.
6. **Keep “if there is no X, say so explicitly”.** It is the most effective rule for missing modules: no prompt
   made up an answer when the module was absent.
7. **Do not conclude “no data” after looking at a single source.** Ask to check at least two (for example, the
   problem field and RUM).
8. **Windows with numbers, not dates** (“last 14 days versus the previous 30”), so the prompt stays valid at
   any time.
9. **Ask for count and source** when the figure is going to be quoted, to detect inconsistencies between
   prompts.
10. **Fix the sort criterion** when the main metric may be missing (“if there are no affected users, sort by
    duration and number of entities”); otherwise the top changes between runs.
11. **Exclude the platform's own noise** (for example, Dynatrace synthetic services) from service rankings.
12. **Read-only and ≤ 300 characters**, in all three languages (`python -m assist_prompts check` enforces
    it). Prompts query and analyse; they never ask for changes in the environment.

## Observed failure modes

| Mode | Cause in the prompt | Mitigation |
|---|---|---|
| Wrong units | Times or magnitudes requested without fixing the unit | Rule 3 |
| Non-existent or inflated derived quantity | A calculated figure is requested instead of a measure | Rule 2 |
| Several dimensions in one answer | Prompt too broad | Rule 1 |
| Top 5 padded without real cases | “Fewer than 5” not allowed | Rule 5 |
| Speculated root cause | “Base the cause only on observed data” is not enough | Rule 4 |
| False “no data” | Only one field is checked | Rule 7 |
| Different figures for the same thing | Different sources and windows | Rule 9 |
| Badly defined windows | Ambiguous calendar dates | Rule 8 |
| Different order between runs | Sort criterion not fixed | Rule 10 |
| Truncated answers | Very long answers | Bounded prompts |

The model is not deterministic: the data is usually stable, but the order or the selection can vary between
runs if the prompt does not fix them.

## Test results (catalog version 5)

In the broadest-coverage environment (cloud, Kubernetes, vulnerabilities; no RUM, SLOs or instrumented
databases), out of 44 prompts: **32 correct, 3 with caveats, 9 with no data properly declared** (module absent,
clearly stated by Assist) and none failed or blocked.

Prompts that depend on RUM and on instrumented databases remain unvalidated end to end.

## Sensitive information

Some prompts may return sensitive data from the environment itself (resources exposed to the internet, error
patterns in logs that include credentials). They are kept in the catalog for their value, marked with
`sensitive: true`, and the footer of the page and of the PDF warns to review the answers before sharing your
screen.
