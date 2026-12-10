# bifurcation-signatures-movement-2026

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![License: CC BY 4.0](https://img.shields.io/badge/Data%20License-CC%20BY%204.0-lightgrey.svg)](LICENSE-DATA)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22671403.svg)](https://doi.org/10.5281/zenodo.22671403)

Data and code for: **Convergent bifurcation signatures in movement: a logistic-map model tested on open data from locomotion, elementary coordination, and perceptual expertise**

Reproducibility package, release v2.0.0, December 2026, for the revised manuscript. Archived at Zenodo under [10.5281/zenodo.22671403](https://doi.org/10.5281/zenodo.22671403), which always resolves to the latest release.

## Overview

This repository contains the complete reproducibility package for the manuscript. It applies a systemic variance-modulation analysis to four publicly available datasets that cover three categories of movement. Locomotion provides the quantitative test of a damped logistic-map model, and elementary coordination and perceptual expertise are reported as supporting cases.

- **Locomotion (running, n = 28)**: consecutive-speed variance ratios tested against the golden ratio φ and the Feigenbaum constant δ.
- **Locomotion (walking, n = 29)**: same procedure on an independent walking dataset.
- **Test of the model (running and walking)**: comparison of four descriptions of the ratios by the Akaike information criterion, and a second reading of the damping from the lag-one autocorrelation of the cycle-to-cycle series.
- **Elementary coordination (n = 8, Group 2 of the source study)**: entropy of bimanual relative phase in standardised units under heat and cold perturbation at two circadian phases, with a 2 × 2 repeated-measures design and simple-effects decomposition.
- **Perceptual expertise (n = 20)**: separation of the per-participant absolute-error means of experts and novices into two groups, illustrated by a supercritical pitchfork normal form.

The reference model is a damped extension of the logistic map (Equations 11 to 16 of the manuscript). Its damping is read in two ways, from the variance ratios (Equations 15 and 16) and from the correlation between successive cycles (Equations 12 to 14).

## Repository structure

```
bifurcation-signatures-movement-2026/
├── README.md                          this file
├── LICENSE                            MIT for code
├── LICENSE-DATA                       CC BY 4.0 for data tables and figures
├── CITATION.cff                       machine-readable citation metadata
├── requirements.txt                   pinned Python dependencies (pip)
├── environment.yml                    conda environment specification
├── .gitignore                         standard Python ignores
│
├── code/                              standalone Python scripts
│   ├── 01_running_pipeline.py         Section B of S1 Text, Results (Locomotion, Running)
│   ├── 02_walking_pipeline.py         Section C of S1 Text, Results (Locomotion, Walking)
│   ├── 03_perception_pipeline.py      Section E of S1 Text, Results (Perceptual expertise)
│   ├── 04_coordination_pipeline.py    Section D of S1 Text, Results (Elementary coordination)
│   ├── 05_damped_simulation.py        Section K.2 of S1 Text, Equations 11, 15 and 16
│   ├── 06_cycle_test.py               Section K.3 of S1 Text, Results (Test of the model)
│   └── 07_model_check.py              Section K.4 of S1 Text, Equations 12 and 13
│
├── notebooks/                         Jupyter master replication
│   └── 00_master_replication.ipynb    end-to-end run of the seven scripts
│
├── data/                              processed tables (Tables A to G of S1 Text)
│   ├── README.md                      data source documentation
│   ├── running_per_subject.csv        Table A (n = 28)
│   ├── walking_per_subject_values.csv Table B, per-subject values (n = 29)
│   ├── walking_per_subject.csv        Table B, population summary
│   ├── coordination_heat.csv          Table C (Group 2, n = 8)
│   ├── coordination_cold.csv          Table D (Group 2, n = 8)
│   ├── perception_per_participant.csv Table E (n = 20)
│   ├── walking_sensitivity.csv        Table F
│   ├── lag_one_running.csv            Table G, running (n = 26)
│   ├── lag_one_walking.csv            Table G, walking (n = 29)
│   ├── cycles_running.csv             per-cycle series read by 06_cycle_test.py
│   ├── cycles_walking.csv             per-cycle series read by 06_cycle_test.py
│   └── coordination_baseline_temperature.csv   core temperature behind Fig 3c (Group 1, n = 8)
│
└── figures/                           figure documentation
    ├── README.md                      figures are provided with the manuscript; data sources in data/README.md
    └── fig_damped_simulation.png      supplementary figure written by 05_damped_simulation.py
```

## Data sources

All four primary datasets are previously published and openly accessible. This repository contains the processed per-subject tables. The coordination and perception tables reproduce the values of the original publications, and the locomotion tables were computed from the original archives. To re-run the pipelines from raw data, the original archives are at:

| Dataset | Reference | Access |
|---|---|---|
| Running biomechanics, n = 28 | Fukuchi et al. (2017) PeerJ, reference [42] of the manuscript | figshare [10.6084/m9.figshare.4543435.v4](https://doi.org/10.6084/m9.figshare.4543435.v4) |
| Walking 3D motion capture, n = 29 | Riglet et al. (2024) Scientific Data, reference [43] | figshare [10.6084/m9.figshare.c.7056797.v1](https://doi.org/10.6084/m9.figshare.c.7056797.v1) |
| Haptic perception, n = 20 | Park (2026) Inf. Process. Manag., reference [35] | https://github.com/pcw8531/Dimensional-motor-expertise |
| Bimanual coordination, n = 16 | Park (2026) J. R. Soc. Interface, reference [34] | Zenodo [10.5281/zenodo.19201270](https://doi.org/10.5281/zenodo.19201270) and https://github.com/pcw8531/thermodynamic-motor-control |

## Reproduction

### Environment setup

With pip:

```bash
python -m venv .venv
source .venv/bin/activate    # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

With conda:

```bash
conda env create -f environment.yml
conda activate bifurcation-movement
```

### Running the pipelines

Each script is standalone and corresponds to one part of the Results of the manuscript and one section of S1 Text:

```bash
python code/01_running_pipeline.py        # Results, Locomotion, Running
python code/02_walking_pipeline.py        # Results, Locomotion, Walking
python code/03_perception_pipeline.py     # Results, Perceptual expertise
python code/04_coordination_pipeline.py   # Results, Elementary coordination
python code/05_damped_simulation.py       # calibrated damping of Equation 16
python code/06_cycle_test.py              # Results, Test of the model (Table 3, Table G of S1 Text)
python code/07_model_check.py             # simulation check of Equations 12 and 13
```

For the locomotion pipelines (01 and 02), point the `DATA1` / `DATA2` paths in the script to local copies of the figshare archives to recompute from raw marker data; without the archives they read the per-subject tables in `data/` (Tables A and B of S1 Text) and reproduce the population statistics from them. Scripts 03, 04 and 06 read the tables in `data/` directly, and script 07 needs no data.

For a single end-to-end run, open `notebooks/00_master_replication.ipynb` in JupyterLab.

### Expected outputs

- `01_running_pipeline.py`: R₁ median = 1.623, R₂ median = 1.546, p vs φ = 0.295 (R₁) and 0.020 (R₂; 0.022 with φ rounded to 1.618 as in the manuscript), p vs δ < 0.0001 (both).
- `02_walking_pipeline.py`: R₁ median = 1.409, R₂ median = 1.256, geometric means 1.380 and 1.183, p vs φ = 0.031 / 0.001, p vs δ < 0.0001.
- `03_perception_pipeline.py`: novice M = 4.215, expert M = 2.130, no participant in the AE gap (2.5, 3.7). Recomputed on the ten per-participant means per group, the t-test gives t(18) = 14.44, d = 6.46; the manuscript reports the values of the source publication [35], computed on the trial-level data of that study, t(18) = 15.36, d = 6.9. The within-group entropy–AE correlations are printed as given in the manuscript, because the trajectory-entropy values are not part of the shipped table.
- `04_coordination_pipeline.py`: simple-effect magnitudes heat +0.154 / −0.645 and cold +0.203 / −0.668 z-units at 05:00 / 17:00. The ANOVA F values and simple-effect t values in the manuscript are those of the source publication [34], computed on the trial-level data (six trials per participant and cell). The script prints them as reported values next to the paired t values recomputed on the per-participant cell means.
- `05_damped_simulation.py`: calibrated γ of Equation 16 for the four locomotion ratios under κ = 1, running 1.06 and 1.10, walking 1.20 and 1.31; writes `figures/fig_damped_simulation.png`.
- `06_cycle_test.py`: bootstrap intervals of the median ratios, running 1.53 to 1.84 and 1.40 to 1.61, walking 1.23 to 1.71 and 1.01 to 1.59. The differences in the Akaike information criterion of Table 3. Median lag-one autocorrelation −0.02, −0.19 and −0.22 in running (n = 26) and 0.10, 0.24 and 0.22 in walking (n = 29). Damping averaged over speeds 0.85 in running and 1.15 in walking. The script writes `data/lag_one_running.csv` and `data/lag_one_walking.csv`.
- `07_model_check.py`: simulated variance within 1 percent of Equation 13 and autocorrelations within 0.003 of Equation 12 at six parameter pairs.

What recomputes from the shipped tables and what is quoted: every locomotion statistic and every group mean and effect magnitude for elementary coordination and perceptual expertise are recomputed here. The inferential statistics for elementary coordination and perceptual expertise (t, F, p, d) are the published values of [34] and [35], whose trial-level data are held by those studies; the two scripts label them as such in their output.

## Citation

If you use this code or data, please cite the manuscript and this repository.

```bibtex
@article{park2026bifurcation,
  author  = {Park, Chulwook},
  title   = {Convergent bifurcation signatures in movement: a logistic-map model tested on open data from locomotion, elementary coordination, and perceptual expertise},
  year    = {2026},
  note    = {manuscript under review},
  doi     = {[DOI on publication]}
}

@software{park2026bifurcation_code,
  author    = {Park, Chulwook},
  title     = {bifurcation-signatures-movement-2026: Reproducibility package},
  year      = {2026},
  publisher = {Zenodo},
  version   = {2.0.0},
  doi       = {10.5281/zenodo.22671403},
  url       = {https://github.com/pcw8531/bifurcation-signatures-movement-2026}
}
```

A `CITATION.cff` file is included so GitHub displays a "Cite this repository" button.

## License

- **Code** (everything in `code/`, `notebooks/`, and `figures/`) is released under the **MIT License**. See [LICENSE](LICENSE).
- **Data tables** (everything in `data/`), the **README**, and the **figure files** are released under **Creative Commons Attribution 4.0 International (CC BY 4.0)**. See [LICENSE-DATA](LICENSE-DATA).

## Contact

Chulwook Park · BK21 FOUR, Department of Physical Education, Seoul National University · ORCID [0000-0001-8714-5760](https://orcid.org/0000-0001-8714-5760)
GitHub: [@pcw8531](https://github.com/pcw8531)
