# Ghana Church Conversion Analysis

A scenario model that asks: **if church buildings in Ghana were converted to hospitals, schools, training, agriculture, engineering, resource-management and entertainment uses, would it significantly improve the country, and what is the best way to do it?**

This is a hypothetical, assumption-driven model, not a forecast or a policy recommendation to close places of worship.

## 1. The problem

Ghana has large gaps in health capacity (about 0.9 hospital beds per 1,000 people against a WHO range of 2 to 5 cited by Korle-Bu's board chair) and in technical skills, and it also has a very large number of church buildings. The question is whether those buildings could help close the gaps.

## 2. How many churches?

There is no official national count. The Minister of Local Government told Parliament (18 Feb 2026) that over 13,000 churches are registered, with 2,200+ registered and over 2,000 unregistered in Greater Accra alone.

| Estimate | Churches | Basis |
|---|---|---|
| Low | 13,000 | Registered only |
| Central | 25,000 | Registered x 1.9 (Greater Accra ratio) |
| High | 40,000 | Assumption, not sourced |

Data is in `data/church_counts.csv` and `data/baselines.csv`.

## 3. Method

`src/model.py` runs a Monte Carlo simulation (20,000 runs, seed 42). Uncertain inputs (church count, jobs per site, realization rate, displacement, productivity, cost) are drawn from triangular distributions. Outputs are net GDP change, jobs, hospital beds, schools and one-off cost.

**Every conversion parameter is an assumption**, listed at the top of `src/model.py`. Change them and rerun.

## 4. Results (median; GDP also shows 5th to 95th percentile)

| Scenario | Churches used | Net GDP / yr | Chance of gain | Net jobs | Beds added | Cost (GH¢ bn) |
|---|---|---|---|---|---|---|
| A. Close all, original mix | 25,800 | +0.21% (-0.13 to +0.61) | 85% | about -2,400 | 25,700 | 41 |
| B. Close all, engineering + education | 25,800 | +0.25% (-0.09 to +0.69) | 88% | about +1,300 | 10,300 | 41 |
| C. Close smallest 30% | 7,700 | +0.12% (+0.04 to +0.24) | 100% | about +16,300 | 7,700 | 12 |
| D. Shared-use partnership (30%) | 7,700 | +0.24% (+0.14 to +0.39) | 100% | about +43,700 | 6,900 | 6 |

![Scenario comparison](results/scenario_comparison.png)

**Is it significant?** For hospital beds, yes (A nearly doubles them). For the whole economy, no: even the best case is about a quarter of one percent of GDP, and Ghana's economy grew 6% in 2025. Sector shares of GDP do not change.

## 5. Suggested solution: partner with congregations, do not close them

Scenario D is the strongest on risk and cost in this model: positive in every simulated run, a third of the cost of C and a seventh of A, and the most net jobs. It assumes churches keep operating and share their buildings and land. The idea:

1. **Register and map every church.** Use the digital registry the Minister has proposed, plus a building survey (owned, rented, tent, unsafe).
2. **Convert only vacant, unregistered or unsafe buildings** through normal rules (safety, tax, noise), not through a productivity test.
3. **Shared-use agreements.** Weekday clinics, vocational classes, computer and engineering workshops, water points and storage in church halls and compounds, with worship kept on weekends.
4. **Build on what faith groups already do.** For example, the Ghana Baptist Convention opened a hospital in the Jomoro District in 2018 and runs a university college.
5. **Fund staffing first.** Doctors and nurses, not buildings, are the bottleneck. Expand training intake before opening clinics.
6. **Measure and review yearly** against beds per 1,000, school places and jobs.

**Caveat on D.** Its advantage comes partly from assumptions I chose: no loss of church jobs, lower displacement and cheaper fit-out. Pilot a few districts before trusting the numbers.

## 6. Limitations

- The church count is the weakest input and no regional breakdown was available.
- Conversion parameters are not data. Many congregations meet in rented halls or tents, so usable buildings may be fewer than churches.
- GDP does not capture the social, counselling and charity roles of churches.
- Closing places of worship raises legal and religious-freedom issues that this model does not cover.

## 7. Run it

```
pip install -r requirements.txt
python src/model.py
```

## Sources

Ghana Statistical Service (2021 census, 2025 GDP); GNA, Citi Newsroom, GhanaWeb and Rainbow Radio reports of the Minister's Parliament answer (Feb 2026); UNICEF/Fitch school counts via GIPC; Korle-Bu board chair and GRNMA on beds per 1,000; Wikipedia on the Ghana Baptist Convention.
