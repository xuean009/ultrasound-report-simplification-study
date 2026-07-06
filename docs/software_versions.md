# Software and version information

The public scripts are designed for Python 3.9 or later.

Core Python packages:

- numpy
- pandas
- scipy
- statsmodels
- matplotlib
- openpyxl

The original local analysis and figure-generation environment used Python, pandas, NumPy, SciPy, scikit-learn, matplotlib, Pillow and python-docx. Exact versions may differ across machines; the public scripts avoid private file paths and use only the dependencies listed in `requirements.txt`.

To record your exact local environment:

```bash
python --version
pip freeze > software_versions_local.txt
```
