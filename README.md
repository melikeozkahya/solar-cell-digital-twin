# AI-Powered Solar Cell Digital Twin Prototype

An educational machine-learning surrogate for a simulated solar-cell manufacturing process, with an interactive what-if interface. It is not a physics-validated or live industrial digital twin.

## Problem and approach
Explore how process settings could affect a simulated efficiency outcome. Generate a reproducible dataset, train a random forest, compare against a mean-prediction baseline on held-out data, then expose predictions and one-factor sensitivity analysis through Streamlit.

```mermaid
flowchart LR
 A[Synthetic process data] --> B[Train/test split]
 B --> C[Random forest]
 C --> D[Held-out evaluation]
 C --> E[Streamlit what-if simulator]
```

## Quick start
Python 3.10+ recommended.

```bash
python -m venv .venv
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python model.py
python -m unittest -v
python -m streamlit run app.py
```

## Data and assumptions
| Feature | Simulated range |
|---|---|
| temperature_c | 140–200 °C |
| coating_nm | 65–95 nm |
| speed_m_min | 1–3 m/min |
| humidity_pct | 20–60% |
| efficiency_pct | Generated target, percent |

2,500 independent observations are generated using seed 42. The target is an invented quadratic response surface with Gaussian noise (standard deviation 0.25 percentage points). It is not calibrated to a particular cell technology. The assumed optimum is embedded in the generator, not discovered from real experiments.

## Evaluation
80% training and 20% held-out test data. Random forest with 150 trees and minimum leaf size 3. No test-set tuning was performed.

| Metric | Result |
|---|---:|
| Test MAE (percentage points) | 0.254 |
| Mean baseline MAE (percentage points) | 0.831 |
| Test R² | 0.903 |

![Held-out predictions](outputs/predictions.png)

These results measure recovery of the synthetic relationship, not accuracy on actual solar cells. The simulator restricts inputs to the generated feature ranges; its sensitivity curves are predictions, not causal estimates.

## Repository guide
- `model.py`: data generation, training, evaluation and model export.
- `app.py`: interactive process settings and sensitivity chart.
- `test_model.py`: data validity and reproducibility checks.
- `data/synthetic_cells.csv`: synthetic training dataset.
- `outputs/`: evaluation metrics, test predictions and chart. Model generated locally.

## Limitations and next steps
No live sensor synchronisation, physical calibration, uncertainty intervals or external validation. A real digital twin would require equipment integration, time-dependent process data, domain expertise and validation against measured outcomes.

## Attribution
AI-assisted portfolio prototype. All data and process assumptions are synthetic; no employer data or affiliation is implied. Review and adapt the implementation before presenting it as personal work.
