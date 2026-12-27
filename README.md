<div align="center">
  <h1>Predictive Maintenance: Engine Remaining Useful Life</h1>
  <a href="#about"><strong>Explore the screenshots »</strong></a>
  <br />
  <br />
  <a href="https://github.com/sharathi-dev/predictive-maintenance/issues/new?labels=bug&title=bug%3A+">Report a Bug</a>
  ·
  <a href="https://github.com/sharathi-dev/predictive-maintenance/issues/new?labels=enhancement&title=feat%3A+">Request a Feature</a>
  ·
  <a href="https://github.com/sharathi-dev/predictive-maintenance/issues/new?labels=question&title=question%3A+">Ask a Question</a>
</div>

---

## About

This project reads engine sensor values and estimates **how many cycles are left before the engine fails**.

If we repair a machine only after it breaks, work stops suddenly. If we service it too early, we waste money. I built this to learn how Python can help plan maintenance in industrial automation.

It uses NASA C-MAPSS FD001 data, which is **simulated** jet engine data.

**Results** (average error in cycles, lower is better)

| Model | Checked on | Error |
|---|---|---|
| Linear regression, RUL capped at 125 | Engines 81-100, capped RUL | 16.2 |
| Random forest, RUL capped at 125 | Engines 81-100, capped RUL | 14.3 |
| Final random forest | Official test set, capped RUL | 12.2 |
| Final random forest | Official test set, true RUL | 13.3 |

Rolling averages did not give a clear improvement, so I kept the simpler model.

<details open>
<summary>Screenshots</summary>
<br>

| Sensor trend (engine 1) | Actual vs predicted (first linear model, engine 81) |
| :---: | :---: |
| <img src="docs/images/sensor_trend.png" alt="Sensor trend" width="100%"> | <img src="docs/images/actual_vs_predicted.png" alt="Actual vs predicted" width="100%"> |

| API response | Tests passed |
| :---: | :---: |
| <img src="docs/images/api_response.png" alt="API response" width="100%"> | <img src="docs/images/test_passed.png" alt="Tests passed" width="100%"> |

</details>

### Built With

Python, pandas, matplotlib, scikit-learn, FastAPI, pytest and Jupyter.

## Getting Started

### Prerequisites

- Python (I used 3.11)
- Git
- The data: [CMAPSSData.zip](https://data.nasa.gov/docs/legacy/CMAPSSData.zip)

### Installation

These commands are for Windows.

```
git clone https://github.com/sharathi-dev/predictive-maintenance.git
cd predictive-maintenance
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

Copy `train_FD001.txt`, `test_FD001.txt` and `RUL_FD001.txt` into this folder. Then open `explore.ipynb` and click **Run All**. This creates `model.joblib`.

## Usage

Start the API:

```
.venv\Scripts\python -m uvicorn app:app
```

Open http://127.0.0.1:8000/docs, choose **POST /predict**, click **Try it out** and paste:

```json
{"sensors": [518.67, 643.54, 1601.41, 1427.2, 14.62, 21.61, 551.25, 2388.32, 9033.22, 1.3, 48.25, 520.08, 2388.32, 8110.93, 8.5113, 0.03, 396, 2388, 100.0, 38.48, 22.9649]}
```

This is the last cycle of engine 1. I got `3.1` cycles. The model trained on this engine, so it only shows that the API works.

Run the tests:

```
.venv\Scripts\python -m pytest
```

### Limitations

- Simulated data, one operating condition and one fault type.
- Looks at only one cycle of readings.
- Predictions are capped at 125 cycles.
- No confidence range. Do not use it for real maintenance decisions.

## Roadmap

- [ ] Remove sensors that never change
- [ ] Add a maintenance action to the API response
- [ ] Try FD002, FD003 and FD004
- [ ] Run it with Docker

See the [open issues](https://github.com/sharathi-dev/predictive-maintenance/issues) for more.

## Support

- [GitHub issues](https://github.com/sharathi-dev/predictive-maintenance/issues)
- [My GitHub profile](https://github.com/sharathi-dev)

## Contributing

Suggestions are welcome. Please open an issue first and tell me what you would like to change.

## License

This project is licensed under the **GNU General Public License v3**.

See [LICENSE](LICENSE) for more information.

## Acknowledgements

- NASA C-MAPSS turbofan engine degradation simulation data, from the NASA Prognostics Center of Excellence.
- [amazing-github-template](https://github.com/dec0dOS/amazing-github-template) for the README layout.
- [awesome-readme](https://github.com/matiassingers/awesome-readme) for README ideas.