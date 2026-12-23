# Metric definitions and caveats

| Metric | Definition | Caveat |
|---|---|---|
| GWP | Sum of annual premium | Synthetic written premium, not earned premium |
| Insured exposure | Sum of sum_insured | Not a capital requirement |
| Incurred claims | Paid plus outstanding reserve | Synthetic accounting identity |
| Indicative ratio | Incurred claims / GWP | Not an actuarial earned loss ratio |
| Claim count | Distinct claim IDs | Events, not unique policies |
| Claims per 100 policies | Claim count / policy count × 100 | Can exceed 100 with multiple claims per policy |
| Average severity | Incurred / claim count | Sensitive to large claims |
| Outstanding reserve | Sum of reserves | Not a reserve adequacy opinion |
| Reporting delay | Reported date minus claim date | Not an SLA without a defined target |

Avoid premium double-counting by aggregating claims at policy grain before joining. Always state numerator and denominator. Keep customer, policy and claim counts distinct. Do not infer causality from segment differences or treat the simulated risk score as a production underwriting model.
