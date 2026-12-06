# Targets or fantasy points? Predicting next-week scoring for NFL wide receivers

**Brendan Myers**

[Read the final report](report.md) · [View the executed notebook](analysis.ipynb) · [Original proposal](proposal.md) · [Data dictionary](data/README.md)

When setting a fantasy lineup, how much can a manager learn from last week’s targets compared with last week’s points? For NFL wide receivers in 2024, targets had a slightly stronger relationship with the next week’s full PPR score. A target is a pass directed to a receiver. Full PPR awards one point per catch in addition to other scoring plays.

## Data

Source: [nflverse's 2024 weekly player statistics CSV](https://github.com/nflverse/nflverse-data/releases/download/player_stats/player_stats_2024.csv), first collected November 8, 2026. The **December 6, 2026** verification download through the [GitHub release API](https://api.github.com/repos/nflverse/nflverse-data/releases/tags/player_stats) returned HTTP 200 and matched the original SHA-256 checksum. The raw file contains **5,597 records and 53 fields**. Filtering and validation produced **2,132 regular-season wide-receiver player-weeks (227 receivers)** and **1,560 consecutive-week pairs (183 receivers)**. No selected rows were missing required values or duplicated.

The repository includes a [50-row cleaned weekly sample](data/wr_weekly_sample.csv), a [50-row matched-pair sample](data/wr_pairs_sample.csv), a [data dictionary and cleaning notes](data/README.md), [collection metadata](data/collection_metadata.json), and [cleaning output](data/cleaning_summary.json). The [executed notebook](analysis.ipynb) shows the code calls and output.

Full raw data are saved locally but excluded from Git because they include unnecessary athlete names, photo URLs, and unrelated fields. Full cleaned tables are also excluded to keep the repository focused on small examples; the scripts regenerate them. Public athlete IDs remain in the sample for matching and are linkable, not anonymous. These omissions are a data-minimization and repository-size choice, not a claim that the license forbids redistribution. Data credit: nflverse contributors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the samples have been filtered and transformed as documented in the dictionary.

## Methods

I paired each receiver’s 2024 regular-season record with his record exactly one NFL week later using his player ID. Of 2,012 eligible records in weeks 1–17, 452 had no next-week observation. I left those outcomes missing. For the remaining 1,560 pairs, I calculated Pearson correlations between next-week PPR points and each of two current-week measures, targets and PPR points. Each pair counts once in both comparisons. I also grouped the same pairs by current targets and calculated their mean next-week score.

## Findings

Targets had the stronger association with next-week PPR scoring in the 2024 regular season. Across **1,560 consecutive-week pairs (183 receivers)**, the Pearson correlation was **0.410** for current targets and **0.357** for current PPR points, a difference of **+0.053** using unrounded values. Receivers who drew eight or more targets averaged **13.94 PPR points** the following week, compared with **5.91** after three or fewer targets.

| Current-week targets | Consecutive-week pairs | Mean next-week PPR points |
| --- | ---: | ---: |
| 0–3 | 587 | 5.91 |
| 4–7 | 600 | 10.13 |
| 8 or more | 373 | 13.94 |

![Two scatterplots of next-week PPR against current targets and PPR points, with fitted lines](figures/next-week-ppr.png)

*Figure 1. Across 1,560 consecutive-week pairs, targets had a stronger correlation with next-week PPR points than current PPR points did, although scores varied widely around both fitted lines.*

![Median scores and middle 50 percent of scores in the three groups](figures/score-ranges.png)

*Figure 2. The median next-week score rose from 3.7 to 13.2 points across groups, but the middle halves of their distributions overlapped.*

Two exploratory checks put the result in context. Among 962 pairs starting below ten PPR points, the highest target group averaged 11.55 points next week and the lowest averaged 5.84. The groups also differed in starting scores. After subtracting each receiver’s own averages across all matched weeks, the correlations were close to zero (0.0204 for targets and −0.0301 for points).

A receiver can appear several times. The correlations combine differences between receivers with week-to-week changes in workload. They describe receivers observed in consecutive weeks during one season. Individual outcomes varied substantially even at the same target count.

## How to reproduce

Use Python 3.12 and Git. The first run requires internet access. No API key is needed.

```bash
git clone https://github.com/brmy2261/nfl-wide-receiver-targets-and-ppr.git
cd nfl-wide-receiver-targets-and-ppr
python -m venv .venv
```

Activate the environment with `source .venv/bin/activate` on macOS or Linux, or `.venv\Scripts\Activate.ps1` in Windows PowerShell. Review the [source and access notes](data/README.md) before a fresh download. Then run these commands in the project folder.

```bash
python -m pip install -r requirements.txt
python -m jupyterlab analysis.ipynb
```

Select the Python kernel from this environment and choose **Run → Run All Cells**. The notebook calls [collect.py](scripts/collect.py) and [clean.py](scripts/clean.py), checks both samples, calculates the statistics and saves both PNGs in `figures/`. To regenerate only the tables, run `python scripts/collect.py` followed by `python scripts/clean.py`.

The collector caches a dated CSV in `data/raw/` and verifies its checksum on later runs. A fresh download updates the collection log. If the source changes, compare its checksum with the committed log before interpreting different results. If a robots policy appears or access is limited, the collector stops for review.

Cleaning writes `data/processed/wr_weekly_2024.csv` and `data/processed/wr_consecutive_weeks_2024.csv` and refreshes the samples and cleaning summary. Git ignores both full-data folders. The recorded run produced 2,132 weekly rows and 1,560 pairs. The analysis uses the full paired table.

## AI use

I used OpenAI ChatGPT and Codex to help develop the question and proposal, write and run Python code, build figures, prepare the presentation, draft the report and update repository documentation. The notebook shows the calculations behind the reported results. The statistics come from nflverse.
