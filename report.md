# What does a receiver’s last game tell us about next week?

**Brendan Myers · Web Data Science · December 6, 2026**

## Three receivers with the same stat line

In Week 3 of the 2024 NFL season, three wide receivers in my data had exactly four targets and scored exactly five fantasy points each. The next week, one scored 0, another scored 5.4, and the third scored 16.3. A fantasy manager looking at those two stats on Tuesday would have seen a three-way tie. By the end of the next round of games, the difference between the highest and lowest scores was more than 16 points.

I found those three cases while looking for a way to explain a decision I care about in fantasy football. After a disappointing Sunday, how much attention should I give the points a receiver scored, and how much should I give the number of times his quarterback threw to him? A manager choosing a starter has to make that call before seeing how the next game plays out. A fantasy writer recommending a player after a quiet game faces a similar problem. What evidence would justify giving that player another chance?

A target counts a pass directed toward a receiver, whether he catches it or misses it. In a full point-per-reception (PPR) league, each catch adds one fantasy point. Yards, touchdowns and other plays also affect the score. Imagine two receivers who each catch two passes for 30 yards and have no other scoring plays. Under a scoring system with one point per ten receiving yards, both earn five points. One might have caught both of his two targets. The other might have caught only two of ten. The score gives them equal credit for their production while the targets tell different stories about how often their teams looked their way.

My question was **which had a stronger relationship with a wide receiver’s PPR score the following week during the 2024 regular season, his current targets or his current PPR points?** I expected targets to have an edge because I thought a receiver’s role in an offense might carry over from game to game. I was less sure how much that would help with a decision about a particular player.

Across 1,560 comparisons, targets had a small advantage. The more surprising result came when I asked a second question. When a receiver drew more targets than he usually did, did he tend to follow that game with more points than usual? In this sample, that relationship was close to zero.

## Building a season of weekly comparisons

I used the [2024 weekly player statistics published by nflverse](https://github.com/nflverse/nflverse-data/releases/tag/player_stats). The [field dictionary](https://nflreadr.nflverse.com/articles/dictionary_player_stats.html) describes the statistics. I used the full PPR total supplied by nflverse so that the same scoring definition applied throughout the season. A manager in a league that awards half a point per catch would need to repeat the comparison with that scoring system.

I first collected the CSV on November 8, 2026. For the final run on December 6, the [collection script](scripts/collect.py) looked up the file by name through GitHub’s releases API and downloaded the asset. The two copies had the same SHA-256 checksum, a way to check whether the contents changed between downloads. Each contained 5,597 records and 53 columns. The [collection log](data/collection_metadata.json) records the time, source, response status and checksum for the final run.

I reviewed GitHub’s [terms](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service), [acceptable use policies](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies) and [robots rules](https://github.com/robots.txt). My proposal treated the direct download path as permitted. On review, a wildcard rule covering download paths made that reading uncertain. I switched the final collector to the release API. Both the API host and the host serving the file returned HTTP 404 for their robots files on December 6. The script stops for review if either response changes. It identifies the project and repository in its User-Agent, waits at least two seconds between requests, stops on access or rate limits, and reuses a verified local copy.

The data come from nflverse contributors under [CC BY 4.0](https://github.com/nflverse/nflverse-data/blob/main/LICENSE.md). The public samples contain selected fields and derived comparisons. I left athlete names and photo links out of the cleaned tables. The player IDs let me match records across weeks and remain linkable to public identities. I kept the raw file and full tables local and included two 50-row samples so readers can inspect the structure. All the season results below use the full matched table.

### What counts as next week?

I kept 2024 regular-season records marked WR, which removed 3,465 rows and left 2,132 observations for 227 receivers. Each row described one receiver in one NFL week. I kept the player ID, season, season type, week, position, targets and PPR points. The [cleaning script](scripts/clean.py) checked for missing IDs, invalid numbers, weeks outside 1 through 18, negative or fractional targets, and duplicate records. All 2,132 selected rows passed. An actual score of zero stayed in the data.

For each receiver, I matched Week 1 to Week 2, Week 2 to Week 3, and so on through Week 17 to Week 18. The week numbers had to differ by exactly one. For example, the first player in the notebook preview has entries for Weeks 1, 2, 3 and then 12. His Week 2 score of 4.0 serves as the outcome for Week 1 and as the starting score for Week 3’s comparison. Matching Week 3 to Week 12 would stretch a one-week question across nine weeks, so that row drops out as a starting observation.

Week 18 could supply an outcome only, leaving 2,012 eligible starting records. Of those, 452 lacked an observation the following week, about 22.5%. I could see the gap in the records but could not tell from these fields whether a player had a bye, was injured or was missing for another reason. Assigning zero to every gap would make an assumption about performance in each of those 452 cases. I excluded them and kept 1,560 pairs covering 183 different receivers.

## Comparing the two signals

I calculated two Pearson correlations using the same 1,560 pairs. This statistic measures how closely two quantities follow a straight-line pattern. A positive correlation means that higher values of one tend to go with higher values of the other. A value near zero indicates little linear relationship. The outcome in each calculation was the same player’s PPR score one week later. Switching the starting measure from targets to points while keeping the rows fixed gave both measures the same set of games to explain.

| Starting measure | Correlation with next-week PPR |
| --- | ---: |
| Targets | 0.4095 |
| PPR points | 0.3570 |
| Difference, targets minus points | +0.0525 |

![Two scatterplots showing next-week PPR points against current targets and current PPR points, with upward fitted lines and dispersed observations](figures/next-week-ppr.png)

*Figure 1. Both starting measures rose with next-week scoring across 1,560 pairs, with a slightly stronger correlation for targets and wide variation around both lines.*

The difference of 0.0525 is measured in correlation units. It tells us which relationship was stronger in this sample. Translating that number into a percentage of correct lineup decisions would require actually choosing between players and counting how often each choice worked. I measured associations across the season. I did not set up a weekly contest between two lineup strategies.

The left panel of Figure 1 shows vertical stacks because a receiver can get only a whole number of targets. Reading up one stack shows how many different outcomes followed the same workload. The right panel shows a similar problem with using points alone. Even knowing both numbers can leave plenty of room for different outcomes, as the three Week 3 receivers illustrate.

### Putting the result in fantasy points

To see what the pattern looked like on a scoreboard, I divided current targets into the three groups I chose in the proposal. I calculated the average and median next-week PPR score for each group. The median is the middle score after sorting the results, so an unusually high score has less influence on it than on the average.

| Targets this week | Pairs | Mean next week | Median next week | Middle 50% of next-week scores |
| --- | ---: | ---: | ---: | ---: |
| 0–3 | 587 | 5.91 | 3.7 | 1.6–8.6 |
| 4–7 | 600 | 10.13 | 7.8 | 4.0–14.6 |
| 8 or more | 373 | 13.94 | 13.2 | 7.5–19.0 |

The difference between the highest and lowest groups was 8.04 points using the unrounded averages. The middle group fell between them. The median also increased at each step, which helped answer a concern I had about the averages. If a few huge performances were carrying the entire comparison, I would have expected the middle scores in the three groups to look more alike.

![Horizontal lines show the middle half of next-week scores for each target group, with dots at 3.7, 7.8 and 13.2 points](figures/score-ranges.png)

*Figure 2. The middle half of next-week scores for the lowest and highest target groups overlapped between 7.5 and 8.6 points despite a 9.5-point gap in their medians.*

The 8.04-point gap and the small difference between correlations can sound like conflicting results. They answer different questions. The group averages compare a busy receiver week with a quiet one. The correlations compare two ways of describing the same set of receiver weeks. A receiver who gets a lot of chances can also put up a large score that week. Both measures can therefore pick up some of the same differences across players. The eight-point gap alone would tell me very little about which statistic to use.

## Would I give a receiver another chance after a low score?

I added an exploratory comparison after the original analysis. I kept the 962 pairs where the receiver started with fewer than ten PPR points. I picked ten because a single-digit result is an easy way to describe a quiet fantasy week. The cutoff is a choice for this example. A manager’s expectations will depend on the player and the lineup spot.

| Targets in the low-scoring week | Pairs | Mean starting PPR | Mean next-week PPR | Median next-week PPR |
| --- | ---: | ---: | ---: | ---: |
| 0–3 | 545 | 2.97 | 5.84 | 3.7 |
| 4–7 | 361 | 5.71 | 9.11 | 7.4 |
| 8 or more | 56 | 7.96 | 11.55 | 9.5 |

Even after a low score, the busiest group averaged 5.71 more points the following week than the quietest group. That gives me a reason to check the targets behind a disappointing score before dropping someone. The table also shows why I would be careful about using that gap to choose between the two hypothetical five-point receivers.

For one thing, the groups started at different places. Receivers with eight or more targets averaged 7.96 points in the first week, almost five points above the low-target group’s 2.97. Restricting everyone to fewer than ten points still leaves a big difference in starting scores. Only 56 high-target observations met that cutoff. Their next-week median was 9.5, meaning even the middle of that group fell short of ten. To learn how much extra information targets add at exactly the same score, I would want more seasons and enough examples to compare narrow scoring ranges.

## A busy receiver or a busy week?

A fantasy manager might already know that one receiver usually gets ten targets and another usually gets two. The harder question is what to do when the second receiver suddenly gets ten. I wanted to separate those two situations because the original correlations combine them.

For each receiver, I calculated his own average targets, starting PPR and following-week PPR over his matched pairs. I then subtracted the corresponding average from each observation. For example, eight targets would count as three above usual for someone averaging five and two below usual for someone averaging ten. I repeated both correlations using those differences. Of the 183 receivers with pairs, 167 had multiple pairs. A receiver with a single pair has zero deviation on every measure and contributes no variation to this calculation.

| Starting measure | Across all pairs | After subtracting each receiver’s averages |
| --- | ---: | ---: |
| Targets | 0.4095 | 0.0204 |
| PPR points | 0.3570 | −0.0301 |

This changed how I would explain the result to a fantasy manager. Across the whole season, receivers who drew more targets tended to score more the following week. Within a receiver’s own season, an unusually busy game had very little linear relationship with whether he beat his usual score a week later. The same was true of an unusually high fantasy score. I would put little weight on the small negative value for points.

The drop in both correlations suggests that differences between receivers account for much of the pattern in the first chart. The analysis cannot separate talent, team strategy and other potential reasons for those differences. It also uses each receiver’s full set of matched weeks to define his average. In September, a manager would have known only the earlier games. This calculation helps explain the season in hindsight.

## Limits and conclusion

The results describe one regular season and players recorded in consecutive weeks. A receiver who appeared regularly could contribute many pairs, while a receiver who missed several weeks contributed fewer. Adjacent pairs can also share a game. For those reasons, treating all 1,560 pairs as independent players would overstate how much distinct evidence I have. I did not test whether the small difference in correlations would persist across seasons or estimate an uncertainty interval for it.

Another limitation comes from what I kept in the data. A target near the goal line and a short pass far from the end zone each count as one chance. I also left out opponent strength, quarterback changes and injuries. Those details could help explain why two receivers with the same workload might have different outlooks. To test actual lineup decisions, I would use earlier weeks to estimate scores, hold later weeks aside, and compare the errors from points alone, targets alone and both together. I would also track player availability separately so that missed games get explicit treatment.

For the original question, targets had the stronger relationship with next-week PPR in 2024 by about 0.05 in correlation. I expected the direction and was surprised by how little of either relationship remained when comparing receivers with their own averages. If I saw five fantasy points on a Monday morning, I would look up how many chances the player got and whether that workload was typical for him. A single busy Sunday would give me a reason to look more closely. I would want evidence that his role had changed before counting on a bigger game.

## Sources and project materials

The [executed notebook](analysis.ipynb) contains the calculations and figures. The [data dictionary](data/README.md) documents the transformations and credits nflverse contributors. The [README](README.md) includes reproduction instructions and the AI use disclosure.
