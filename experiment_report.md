# Experiment Report: Data Quality Impact on AI Agent

**Student ID:** 2A202600535
**Name:** Nguyen Bach Diep
**Date:** 2026-06-10

---

## 1. Ket qua thi nghiem

Chay `agent_simulation.py` voi 2 bo du lieu va ghi lai ket qua:

| Scenario | Agent Response | Accuracy (1-10) | Notes |
|----------|----------------|-----------------|-------|
| Clean Data (`processed_data.csv`) | Agent: Based on my data, the best choice is Laptop at $1200.0. | 9 | The clean ETL output removed invalid records, normalized categories, and kept realistic product prices. |
| Garbage Data (`garbage_data.csv`) | Agent: Based on my data, the best choice is Nuclear Reactor at $999999. | 2 | The agent trusted an extreme outlier and returned an obviously unsafe recommendation. |

---

## 2. Phan tich & nhan xet

### Tai sao Agent tra loi sai khi dung Garbage Data?

The agent fails on garbage data because it trusts the CSV as if every row were
valid knowledge. The poisoned file contains duplicate IDs, a non-numeric price
(`ten dollars`), an extreme outlier (`Nuclear Reactor` with price `999999`),
and null or missing values. The retrieval logic only filters by category and
then picks the highest price, so the outlier dominates the result even though
it is not a realistic consumer product. Duplicate IDs also make records
ambiguous, wrong data types can break numeric comparisons, and null values can
make filtering unreliable. This shows that prompt quality cannot compensate
for unvalidated input data in a data-grounded agent.

---

## 3. Ket luan

**Quality Data > Quality Prompt?** Yes. A strong prompt can ask the agent to be
careful, but if the retrieval source contains invalid, duplicated, or poisoned
records, the agent may still ground its answer in bad evidence. Data quality
checks should happen before the agent reads the dataset.
