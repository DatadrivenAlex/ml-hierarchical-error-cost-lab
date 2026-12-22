# ML Hierarchical Error Cost Lab

Scores class predictions by distance in a label taxonomy, alongside exact accuracy.

This is an offline Python 3.11+ portfolio demo. Inputs used by the demo and tests are synthetic; no services, credentials or third-party Python packages are needed.

## Run the demo and tests

```sh
python lab.py
python -m unittest -v
```

## Example

The demo calls:

```python
taxonomy_report({"root":None,"vehicle":"root","nature":"root","car":"vehicle","bus":"vehicle","oak":"nature"}, [("car","bus"),("car","oak"),("oak","oak")])
```

Output:

```json
{
  "samples": 3,
  "accuracy": 0.3333333333333333,
  "mean_distance": 2.0,
  "distance_counts": {
    "0": 1,
    "2": 1,
    "4": 1
  }
}
```

## Scope and limitations

Distances count unweighted tree edges. The demo supports a single taxonomy tree and does not replace domain-specific error costs.
