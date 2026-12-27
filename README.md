# Predictive Maintenance: Engine Remaining Useful Life

Estimates how many cycles a jet engine has left (NASA C-MAPSS FD001, simulated data).

Data: download CMAPSSData.zip and put the FD001 files in this folder.

| Model | RUL target | Average error (cycles) |
|---|---|---|
| Linear regression | Capped at 125 | 16.2 |
| Random forest | Capped at 125 | 14.3 |

Trained on engines 1-80, checked on engines 81-100.
Adding rolling averages did not give a clear improvement.
## Official test set (100 engines, last recorded cycle)

Random forest trained on all 100 training engines, RUL capped at 125.

| Scored against | Average error (cycles) |
|---|---|
| RUL capped at 125 | 12.2 |
| True RUL | 13.3 |