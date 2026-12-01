"""Monte Carlo model: what if Ghana's church buildings were converted to other uses?

All conversion parameters are ASSUMPTIONS (see README). Church counts and national
baselines come from data/*.csv. Run:  python src/model.py
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SEED, N = 42, 20_000
GDP, POP, LABOUR = 1.4e12, 30.8e6, 13.93e6      # GH¢, people, workers
BEDS_PER_1000_BASE = 0.9

SECTORS = ["Hospitals & clinics", "Schools & education", "Training / TVET", "Agriculture",
           "Engineering & tech", "Resource mgmt (water, energy)", "Entertainment / film", "Other"]
JOBS = [(10, 20, 40), (8, 15, 30), (6, 12, 25), (5, 10, 20), (8, 15, 30), (4, 8, 15), (6, 12, 30), (3, 6, 12)]
VA_PER_JOB = np.array([80, 60, 55, 70, 110, 160, 75, 50]) * 1e3      # GH¢ per job per year
BED_RANGE = (4, 10, 20)                                              # beds per converted clinic

BASE_MIX = [.20, .20, .15, .12, .08, .07, .08, .10]
EDU_ENG_MIX = [.08, .35, .15, .05, .25, .05, .02, .05]
SHARED_MIX = [.18, .22, .20, .10, .12, .08, .04, .06]

# name: (mix, fraction of churches affected, church-job scale, displacement tri, cost per site tri in GH¢)
SCENARIOS = {
    "A. Close all, original mix":        (BASE_MIX,    1.0, 1.0, (.20, .35, .60), (.4e6, 1.2e6, 3.5e6)),
    "B. Close all, engineering+education": (EDU_ENG_MIX, 1.0, 1.0, (.20, .35, .60), (.4e6, 1.2e6, 3.5e6)),
    "C. Close smallest 30%":             (BASE_MIX,    0.3, 0.5, (.20, .35, .60), (.4e6, 1.2e6, 3.5e6)),
    "D. Shared-use partnership (30%)":   (SHARED_MIX,  0.3, 0.0, (.10, .20, .40), (.2e6, .6e6, 1.8e6)),
}


def run(name, seed=SEED):
    mix, frac, cscale, disp, cost = SCENARIOS[name]
    rng = np.random.default_rng(seed)
    T = lambda lo, m, hi: rng.triangular(lo, m, hi, N)
    churches = T(13_000, 25_000, 40_000) * frac
    real = np.column_stack([T(.25, .45, .70) for _ in SECTORS])      # realization rate
    displ, pscale = T(*disp), T(.6, 1, 1.4)
    church_jobs = churches * T(2, 4, 8) * cscale
    church_va = church_jobs * T(30e3, 45e3, 70e3)
    jobs_site = np.column_stack([T(*j) for j in JOBS])
    sites = churches[:, None] * np.array(mix)[None, :]
    new_jobs = sites * jobs_site * real * (1 - displ[:, None])
    new_va = new_jobs * VA_PER_JOB * pscale[:, None]
    gdp_pct = (new_va.sum(1) - church_va) / GDP * 100
    beds = sites[:, 0] * T(*BED_RANGE) * real[:, 0]
    pct = lambda a, p: float(np.percentile(a, p))
    return {
        "scenario": name, "churches_used": round(pct(churches, 50)),
        "gdp_pct_p5": pct(gdp_pct, 5), "gdp_pct_p50": pct(gdp_pct, 50), "gdp_pct_p95": pct(gdp_pct, 95),
        "prob_gain": float((gdp_pct > 0).mean()), "prob_gain_over_1pct": float((gdp_pct > 1).mean()),
        "net_jobs_p50": pct(new_jobs.sum(1) - church_jobs, 50),
        "beds_added_p50": pct(beds, 50), "beds_per_1000_after": pct(beds, 50) / POP * 1000 + BEDS_PER_1000_BASE,
        "schools_added_p50": pct(sites[:, 1] * real[:, 1], 50),
        "engineering_sites_p50": pct(sites[:, 4], 50),
        "cost_gbp_bn_p50": pct(churches * T(*cost), 50) / 1e9,
    }


def main():
    df = pd.DataFrame([run(n) for n in SCENARIOS]).round(3)
    df.to_csv("results/scenarios.csv", index=False)
    print(df.T.to_string())
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    y = np.arange(len(df))
    err = [df.gdp_pct_p50 - df.gdp_pct_p5, df.gdp_pct_p95 - df.gdp_pct_p50]
    ax[0].barh(y, df.gdp_pct_p50, xerr=err, color="#0f766e", capsize=3)
    ax[0].set_yticks(y, df.scenario, fontsize=8); ax[0].invert_yaxis()
    ax[0].set_xlabel("Net GDP change, % per year (median, 5-95% range)")
    ax[1].barh(y, df.beds_added_p50 / 1000, color="#b45309")
    ax[1].set_yticks(y, [""] * len(df)); ax[1].invert_yaxis()
    ax[1].set_xlabel("Hospital beds added (thousands, median)")
    plt.tight_layout(); plt.savefig("results/scenario_comparison.png", dpi=150)


if __name__ == "__main__":
    main()
