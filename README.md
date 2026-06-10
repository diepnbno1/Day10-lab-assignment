[![Open in Visual Studio Code](https://classroom.github.com/assets/open-in-vscode-2e0aaae1b6195c2367325f4f02e2d04e9abb55f0b24a779b69b11b9e10269abc.svg)](https://classroom.github.com/online_ide?assignment_repo_id=24114265&assignment_repo_type=AssignmentRepo)
# Day 10 Lab: Data Pipeline & Data Observability

**Student ID:** 2A202600535
**Student Email:** bachdiep.k49ftu@gmail.com
**Name:** Nguyen Bach Diep

---

## Mo ta

This lab builds a small automated ETL pipeline with basic data observability.
The pipeline extracts product records from `raw_data.json`, validates data
quality, transforms valid records, and loads the final clean dataset to
`processed_data.csv`.

I also ran a clean-vs-garbage stress test to show how poor data quality affects
a simple AI-agent-style retrieval workflow.

---

## Cach chay (How to Run)

### Prerequisites

```bash
pip install pandas pytest
```

### Chay ETL Pipeline

```bash
python solution.py
```

Expected output:

- `processed_data.csv` is created.
- Invalid records are dropped and logged.
- Valid records include `discounted_price` and `processed_at`.

### Tao Garbage Data

```bash
python generate_garbage.py
```

### Chay Agent Simulation (Stress Test)

```bash
python agent_simulation.py
```

### Chay Autograder Tests Local

```bash
python -m pytest tests/test_autograder.py -v
```

---

## Cau truc thu muc

```text
├── solution.py              # ETL Pipeline script
├── processed_data.csv       # Output cua pipeline
├── garbage_data.csv         # Poisoned data for stress test
├── experiment_report.md     # Bao cao thi nghiem
└── README.md                # File nay
```

---

## Ket qua

Input `raw_data.json` has 5 records. The validation step kept 3 valid records
and dropped 2 invalid records:

- Dropped `Mystery Box` because `price <= 0`.
- Dropped `Phone` because `category` is empty.

The final clean dataset contains:

- `Laptop`, category `Electronics`, price `1200.0`, discounted price `1080.0`
- `Chair`, category `Furniture`, price `45.0`, discounted price `40.5`
- `Monitor`, category `Electronics`, price `300.0`, discounted price `270.0`

Stress test summary:

- Clean data answer: agent recommends `Laptop` at `$1200.0`.
- Garbage data answer: agent recommends the outlier `Nuclear Reactor` at
  `$999999`, showing that garbage data can mislead an otherwise unchanged agent.
