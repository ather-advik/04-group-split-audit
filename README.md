# group-split-audit

A small preflight check for group leakage between training and test data. It is useful when samples share a person, patient, device, session, or other grouping ID.

## How it works

The audit compares the supplied group IDs and reports the intersection. If both label lists are provided, it also lists labels present in test but absent from training. It does not alter either split.

## Try it

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
from src.split_audit import audit
report = audit(["subject-a", "subject-b"], ["subject-c"])
print(report["group_leakage"], report["overlap_groups"])
```

The example is a reference calculation, not a measurement. The public function can also be imported directly from the package shown in `src/`.

## Check the code

```powershell
py -m unittest discover -s tests -v
```

The tests cover reference values and input checks. They are useful regression checks, not evidence that every physical condition or input range has been validated.

## Scope and limitations

A clean report only means the supplied identifiers do not overlap. It cannot confirm that the identifiers are correct, that the split is statistically representative, or that a model is valid.

## Development note

AI assistance contributed to parts of the implementation, tests, and documentation. This is an experimental educational project; review the code and assumptions before relying on it. The repository license is in [LICENSE](LICENSE).
