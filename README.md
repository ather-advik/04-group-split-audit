# group-split-audit
Detects group overlap between train and test sets and optionally reports labels present in test but absent from training. Useful for checking subject, patient, device or session leakage before evaluating a model.

```python
from src.split_audit import audit
print(audit(train_subjects, test_subjects, y_train, y_test))
```

Run `python -m unittest discover -s tests -v`. It audits supplied IDs; it does not construct a split, establish independence, or certify model validity. Experimental utility; AI assistance was used.

From the repository root in PowerShell, run:

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```

Import the project-specific `solve` function from the package named in its source folder. The test file contains the verified reference input and expected result.
