# Software and version information

The public scripts are designed for Python 3.9 or later.

Core Python packages listed in `requirements.txt`:

- numpy
- pandas
- scipy
- statsmodels
- matplotlib

The public scripts avoid private file paths and use only the dependencies listed in `requirements.txt`. During public-package preparation, the scripts were run successfully with:

- numpy 1.19.5
- pandas 1.1.5
- scipy 1.5.4
- statsmodels 0.9.0
- matplotlib 3.3.4

To record your exact local environment:

```bash
python --version
pip freeze > software_versions_local.txt
```
