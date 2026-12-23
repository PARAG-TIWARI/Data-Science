# Synthetic datasets

Run `python scripts/generate_synthetic_data.py` from the `swiss-re-insurance-analytics` directory to generate:

- `customers.csv`: 1,200 synthetic customer records.
- `policies.csv`: 3,200 synthetic policy records.
- `claims.csv`: 2,100 synthetic claims.

The generator is deterministic. These records are fictional teaching data, not data from Swiss Re or any real insurer. Generated CSVs are intentionally not committed; they can be recreated locally at any time.
