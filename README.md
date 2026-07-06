# Expert-reviewed AI simplification of ultrasound reports

This repository contains public materials for the study **Randomized multicentre evaluation of expert reviewed AI simplified ultrasound reports**.

The repository is designed for open-science review and reproducibility. It includes statistical analysis code, a data dictionary, blank questionnaires and expert-rating forms, the ultrasound-report simplification prompt and workflow description, software requirements, and simulated data that can be used to test the code.

## Repository contents

- `src/run_analysis.py`: Reproducible statistical analysis script for the simulated data.
- `src/generate_simulated_data.py`: Script used to generate the simulated test data.
- `src/consort_flow_diagram.py`: Standalone script to generate the CONSORT participant flow diagram.
- `data/simulated/`: Simulated patient-evaluation and expert-consensus datasets. These are not real participant data.
- `docs/data_dictionary.csv`: Data dictionary for the public simulated datasets and expected analysis variables.
- `docs/blank_patient_questionnaire.md`: Blank patient or guardian questionnaire reconstructed from the local questionnaire fields in the study data folder.
- `docs/blank_expert_rating_form.md`: Blank expert safety and quality scoring form reconstructed from the local expert-rating fields in the study data folder.
- `docs/prompt_model_workflow.md`: Prompt, model version, parameters, and processing workflow.
- `docs/randomization_logic_from_ai_software.md`: Randomization logic extracted from the local AI allocation software. The software itself is not included.
- `docs/software_versions.md`: Software and version information.

## Privacy and data availability

This public repository does **not** contain real participant-level data, real ultrasound reports, API keys, IP addresses, user agents, locations, hospital identifiers tied to individual records, or the local AI allocation software (`Ai报告分析.html`). The files in `data/simulated/` are synthetic and are provided only to test whether the analysis code runs.

De-identified participant-level data and a data dictionary are available from the corresponding authors after publication upon reasonable request, subject to ethics approval, institutional data-sharing requirements, and applicable privacy protections.

## Quick start

Create an environment with Python 3.9 or later, then install dependencies:

```bash
pip install -r requirements.txt
```

Run the analysis on simulated data:

```bash
python src/run_analysis.py --patient-data data/simulated/patient_evaluations_simulated.csv --expert-data data/simulated/expert_consensus_simulated.csv --output-dir outputs
```

Generate the CONSORT flow diagram:

```bash
python src/consort_flow_diagram.py --output-dir outputs
```

Expected outputs include `analysis_results.json`, `descriptive_summary.csv`, `expert_safety_summary.csv`, and `figure1_consort_flow.png`.

## Citation

Please cite the archived Zenodo release once the DOI has been minted. A `CITATION.cff` file and `.zenodo.json` metadata file are included for automated citation and Zenodo ingestion.

## License

Code is released under the MIT License. Documentation and simulated data are released under CC BY 4.0 unless otherwise noted.
