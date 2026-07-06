# Software and version information

The public scripts are designed for Python 3.9 or later.

Supported minimum Python package versions are defined in `requirements.txt` and are repeated here for consistency:

- numpy>=1.23
- pandas>=1.5
- scipy>=1.9
- statsmodels>=0.13
- matplotlib>=3.6

The public scripts avoid private file paths and use only the dependencies listed in `requirements.txt`. For exact reproduction of the environment used to verify this public package, install `requirements-lock.txt`.

To record your exact local environment:

```bash
python --version
pip freeze > software_versions_local.txt
```
