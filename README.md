# Expert-reviewed AI simplification of ultrasound reports

This repository contains public materials for the study **Randomized multicentre evaluation of expert reviewed AI simplified ultrasound reports**.

The repository is designed for open-science review and reproducibility. It includes statistical analysis code, a data dictionary, blank questionnaires and expert-rating forms, the ultrasound-report simplification prompt and workflow description, software requirements, and simulated data that can be used to test the code.

## Repository contents

- `src/run_analysis.py`: Reproducible statistical analysis script for the simulated data.
- `src/generate_simulated_data.py`: Script used to generate the simulated test data.
- `src/consort_flow_diagram.py`: Standalone script to generate a CONSORT participant flow diagram from generic default counts or user-supplied counts.
- `data/simulated/`: Simulated patient-evaluation and expert-consensus datasets. These are not real participant data.
- `docs/data_dictionary.csv`: Data dictionary for the public simulated datasets and expected analysis variables.
- `docs/blank_patient_questionnaire.md`: Reconstructed blank representation of the patient or guardian questionnaire fields.
- `docs/blank_expert_rating_form.md`: Reconstructed blank representation of the expert safety and quality scoring fields.
- `docs/prompt_model_workflow.md`: Prompt, model version, parameters, and processing workflow.
- `docs/randomization_logic_from_ai_software.md`: Randomization logic extracted from the allocation workflow. The interface itself is not included.
- `docs/software_versions.md`: Software and version information.

## Privacy and data availability

This public repository does **not** contain real participant-level data, real ultrasound reports, API keys, IP addresses, user agents, locations, hospital identifiers tied to individual records, or the local allocation interface. The files in `data/simulated/` are synthetic and are provided only to test whether the analysis code runs.

The age values in the simulated dataset are arbitrary test values and do not represent the eligibility criteria, observed age range, or age distribution of the actual study population.

De-identified participant-level data and a data dictionary are available from the corresponding authors after publication upon reasonable request, subject to ethics approval, institutional data-sharing requirements, and applicable privacy protections.

## Quick start

Create an environment with Python 3.9 or later, then install dependencies:

```bash
pip install -r requirements.txt
```

For the exact environment used to verify this public package, install the lock file instead:

```bash
pip install -r requirements-lock.txt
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

Please cite the archived Zenodo release for the final public package. A `CITATION.cff` file and `.zenodo.json` metadata file are included for automated citation and Zenodo ingestion.

## License

All repository contents are released under the MIT License unless otherwise noted.
