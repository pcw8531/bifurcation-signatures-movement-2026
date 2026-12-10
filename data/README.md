# Data

This folder contains the processed data tables behind Tables A to G of S1 Text and the numerical results of the manuscript. All tables are licensed CC BY 4.0 (see ../LICENSE-DATA).

## Files

| File | S1 Text | Source | n |
|---|---|---|---|
| `running_per_subject.csv` | Table A | Fukuchi et al. 2017 PeerJ (reference [42]), figshare 10.6084/m9.figshare.4543435.v4, computed by 01_running_pipeline.py | 28 |
| `walking_per_subject_values.csv` | Table B (per-subject values) | Riglet et al. 2024 Sci. Data (reference [43]), figshare 10.6084/m9.figshare.c.7056797.v1, computed by 02_walking_pipeline.py | 29 |
| `walking_per_subject.csv` | Table B (population summary) | as above | 29 |
| `coordination_heat.csv` | Table C | Park 2026 J. R. Soc. Interface (reference [34]), Table S2 | 8 (Group 2) |
| `coordination_cold.csv` | Table D | Park 2026 J. R. Soc. Interface, Table S3 | 8 (Group 2) |
| `perception_per_participant.csv` | Table E | Park 2026 Inf. Process. Manag. (reference [35]), Appendix D | 20 |
| `walking_sensitivity.csv` | Table F | computed by 02_walking_pipeline.py from Riglet archive | 29 |
| `lag_one_running.csv` | Table G (running) | computed by 06_cycle_test.py from `cycles_running.csv` | 26 |
| `lag_one_walking.csv` | Table G (walking) | computed by 06_cycle_test.py from `cycles_walking.csv` | 29 |
| `cycles_running.csv` | series of Section K.3 | per-cycle excursion of the pelvic signal, computed from the Fukuchi archive | 28 |
| `cycles_walking.csv` | series of Section K.3 | per-cycle vertical pelvic excursion, computed from the Riglet archive | 30 |
| `coordination_baseline_temperature.csv` | values behind Fig 3c of the manuscript | Park 2026 J. R. Soc. Interface, Table S1a | 8 (Group 1) |

## Column conventions

**running_per_subject.csv**
subject, var_2.5, var_3.5, var_4.5, R1, R2
Variances in mm², ratios dimensionless. `R1 = var_3.5 / var_2.5`, `R2 = var_4.5 / var_3.5`.

**walking_per_subject_values.csv**
subject, var_Slow, var_Comfortable, var_Fast, R1, R2
Same conventions as running; variance of the per-cycle peak-to-peak vertical pelvic excursion in mm².

**walking_per_subject.csv**
statistic, R1_slow_to_comfortable, R2_comfortable_to_fast
Population summary (median, geometric mean, IQR, Wilcoxon p-values, n) of the per-subject file above.

**coordination_heat.csv** and **coordination_cold.csv**
participant, normal_0500, normal_1700, heat_0500, heat_1700
participant, normal_0500, normal_1700, cold_0500, cold_1700
Z-scored entropy values, normalised within-participant.

**perception_per_participant.csv**
participant, group, AE_mean, AE_sd
`group` is "Expert" or "Novice". AE in centimetres on the 20 × 20 cm grid; per-participant mean and within-participant SD over 10 trials. The trajectory-entropy values used for the within-group correlations are reported in the source publication and are not part of this table.

**walking_sensitivity.csv**
variable, R1_median, R1_p_vs_phi, R1_p_vs_delta, R2_median, R2_p_vs_phi, R2_p_vs_delta, in_phi_band
Variable-dependence sensitivity for four kinematic state variables.

**lag_one_running.csv** and **lag_one_walking.csv**
subject, 2.5, 3.5, 4.5
subject, Slow, Comfortable, Fast
Lag-one autocorrelation of the cycle-to-cycle series for each participant and speed. Running speeds in m/s. The running table holds the 26 runners who meet the quality rule of Section K.3 of S1 Text at all three speeds.

**cycles_running.csv**
dataset, subject, speed, cycle, t_start_s, dur_s, excursion_mm, kept
One row per stride cycle. `t_start_s` is the start time of the cycle and `dur_s` its duration in seconds, `excursion_mm` is the excursion of the pelvic signal within the cycle, and `kept` marks the cycles whose duration lies within 0.7 to 1.3 times the trial median.

**cycles_walking.csv**
dataset, subject, speed, cycle, t_start_s, excursion_mm
One row per gait cycle, with the peak-to-peak vertical pelvic excursion of the cycle in mm. The file holds 30 walkers, and 06_cycle_test.py retains the 29 walkers with all three speeds.

**coordination_baseline_temperature.csv**
participant, temp_0500, temp_1200, temp_1700, temp_0000
Core body temperature in °C at the four times of day under normal conditions.

## Reproduction

To regenerate any of these tables, run the corresponding script in `../code/`:

- `01_running_pipeline.py` produces `running_per_subject.csv` from the Fukuchi figshare archive.
- `02_walking_pipeline.py` produces `walking_per_subject_values.csv`, its summary `walking_per_subject.csv`, and `walking_sensitivity.csv` from the Riglet figshare archive; without the archive it reads `walking_per_subject_values.csv` and recomputes the population statistics.
- `03_perception_pipeline.py` reads `perception_per_participant.csv` directly (values from [35], Appendix D).
- `04_coordination_pipeline.py` reads `coordination_heat.csv` and `coordination_cold.csv` directly (values from [34], Tables S2 and S3).
- `06_cycle_test.py` reads the two per-subject locomotion tables and the two cycle files, and writes `lag_one_running.csv` and `lag_one_walking.csv`.

Group means and effect magnitudes recompute exactly from these tables. The inferential statistics quoted in the manuscript for elementary coordination and perceptual expertise (t, F, p, d) are the published values of [34] and [35], computed on trial-level data that those studies hold.
