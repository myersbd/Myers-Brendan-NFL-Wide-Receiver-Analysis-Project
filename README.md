# NFL wide receivers: targets or fantasy points?

**Brendan Myers** · Python, pandas, NumPy, Matplotlib, Jupyter · INFO 4617, Web Data Science

[Read the report](report.md) · [Explore the notebook](analysis.ipynb) · [View sample data](data/wr_pairs_sample.csv) · [Reproduce the analysis](#reproduce-the-analysis)

Three NFL receivers each drew four targets and scored five fantasy points in Week 3 of 2024. The next week, they scored **0, 5.4, and 16.3**. If you were setting a lineup, how much could you learn from last week’s box score?

**Targets had a small edge overall.** Across 1,560 consecutive-week pairs, the number of passes thrown to a receiver correlated more strongly with next week’s score than his current score did (0.410 vs. 0.357). I used full point-per-reception (PPR) scoring, which awards one point per catch in addition to yardage and touchdowns.

![Pearson correlations with next-week PPR for targets and current points. Across all pairs they were 0.4095 and 0.3570. Within receivers they fell to 0.0204 and −0.0301.](figures/receiver-comparison.svg)

**The result changed when I compared each receiver with himself.** I subtracted each player’s averages from his weekly numbers and repeated the analysis. Both correlations fell close to zero. A high target count helped distinguish receivers with different workloads, but one unusually busy game gave little indication that a player would beat his own average the next week.

## What happened after a quiet game?

Among the 962 pairs that started with fewer than 10 PPR points, receivers with eight or more targets averaged 11.55 points the following week. Those with three or fewer targets averaged 5.84.

| Targets this week | All pairs | Average next-week PPR | Pairs starting below 10 PPR | Average next-week PPR for those pairs |
|:---|---:|---:|---:|---:|
| 0–3 | 587 | 5.91 | 545 | 5.84 |
| 4–7 | 600 | 10.13 | 361 | 9.11 |
| 8+ | 373 | 13.94 | 56 | 11.55 |

Only 56 low-scoring games fell in the highest target group, and the groups differed in starting scores. This comparison describes one season. I did not test a lineup strategy on future games.

<details>
<summary>See the individual scores and how much the groups overlap</summary>

![Scatterplots comparing next-week PPR with current targets and current points](figures/next-week-ppr.png)

Each dot represents one receiver in two consecutive weeks. The spread around each line shows how much individual outcomes varied.

![Median next-week scores and the middle 50 percent of scores by target group](figures/score-ranges.png)

The median rose from 3.7 to 13.2 points across groups, but the middle halves of the distributions overlapped.

</details>

## How I built the analysis

1. **Collect and verify.** I used [Python requests](scripts/collect.py) to retrieve 5,597 weekly player records from the [nflverse 2024 release](https://github.com/nflverse/nflverse-data/releases/download/player_stats/player_stats_2024.csv). The script caches the CSV and checks its SHA-256 hash before reuse.
2. **Clean and match.** I [filtered and validated the data](scripts/clean.py) in pandas, retaining 2,132 regular-season observations for 227 wide receivers. A one-to-one join on player ID, season, season type, and week paired each record with exactly the next NFL week. Of 2,012 eligible starts, 452 lacked a next-week record. I excluded those pairs without assigning zero points or skipping ahead to the next appearance.
3. **Compare on the same sample.** I calculated both Pearson correlations on the same 1,560 pairs from 183 receivers, giving each pair equal weight. I then examined low-scoring games and repeated the comparison after subtracting each receiver’s averages.

[Data dictionary and access notes](data/README.md) · [Weekly sample](data/wr_weekly_sample.csv) · [Collection log](data/collection_metadata.json) · [Cleaning summary](data/cleaning_summary.json) · [Project proposal](proposal.md)

## Reproduce the analysis

The [executed notebook](analysis.ipynb) includes the results and plots. To rerun it, use Python 3.12, Git, and an internet connection for the first download. No API key is required.

```sh
git clone https://github.com/myersbd/Myers-Brendan-NFL-Wide-Receiver-Analysis-Project.git
cd Myers-Brendan-NFL-Wide-Receiver-Analysis-Project
python -m venv .venv
```

Activate the environment with `source .venv/bin/activate` on macOS or Linux, or `.\.venv\Scripts\Activate.ps1` in Windows PowerShell. Then run the following commands from the project folder.

```sh
python -m pip install -r requirements.txt
python -m jupyterlab analysis.ipynb
```

Select the environment’s Python kernel and choose **Run → Run All Cells**. The notebook calls the collection and cleaning scripts, checks the samples, computes the statistics, and rebuilds both PNG figures. The summary graphic above uses the notebook’s overall and within-receiver correlations.

To rebuild just the data tables, run `python scripts/collect.py` followed by `python scripts/clean.py`. The full tables are written to `data/processed/`. The repository includes two 50-row samples. Full downloads and processed tables stay local.

Review the [source access notes](data/README.md) before collecting. The collector stops if a host publishes a robots policy or limits access. A fresh run updates the collection log. Compare the source checksum with the committed log if results differ.

Data from nflverse contributors under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The samples were filtered, matched, and transformed as described in the data dictionary. Public player IDs remain linkable.
