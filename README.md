# The Average Rationalist IQ is About 122

This reproduces the seven survey estimates in [the article](https://stanichor.net/rat-iq/) from published summary statistics. The [results](results/estimates.csv) include the intermediate steps behind “Reported scores and calculations”. The estimates range from 121.5 to 125. The headline summarizes where these estimates cluster.

## Run locally

In the repository root, run the following commands with Python 3 (tested on 3.10.11). Only the standard library is required. Both commands work offline.

```sh
python3 calculate.py --check
python3 calculate.py
```

The first command recalculates and compares the entire CSV with the saved results without writing. The second replaces the CSV. No random draws or model fitting are involved.

## Inputs

[Survey data](data/surveys.csv) contains the published IQ and 1600-point SAT summaries transcribed from each linked LessWrong (LW) or Slate Star Codex (SSC) report. The year identifies the survey. Each statistic has its own mean or median label. The two columns can describe different subsets of respondents. Blank SAT cells indicate that the article used only IQ for that year. No individual records or survey weights enter the calculation.

The [2009 report](https://www.lesswrong.com/posts/ZWC3n9c6v4s35rrZ3/survey-results) gives a median of 141.5. The article displays 142. The calculation retains 141.5 until rounding the adjusted value. The [2014 report](https://www.lesswrong.com/posts/YAkpzvjC768Jm2TYb/2014-survey-results) gives both a mean and a median SAT score. The article uses the median of 1490.

## Calculation

1. **From IQ.** Subtract 17 points, the gap between 131 self-reported and 114 tested among IQ reporters in [Scott Alexander’s discussion of ClearerThinking](https://www.astralcodexten.com/p/the-mystery-of-internet-survey-iqs). Round to the nearest whole point, with halves rounded up.
2. **From SAT.** Standardize the SAT total as `(SAT − 1020) / 194` using the nationally representative reference in [College Board’s 2017 technical manual, Table 6.2](https://research.collegeboard.org/media/pdf/sat-suite-assessments-technical-manual.pdf#page=101). Multiply by the article’s assumed correlation of 0.80. Convert to IQ points using mean 100 and SD 15, then round to a whole point. Subtract 6 points for selection into reporting an SAT score (116 tested versus 110 overall in the comparison sample).
3. **Estimate.** Average the two corrected whole-point estimates equally when both are available. Otherwise retain the IQ estimate. The output shows intermediate z-scores and predicted IQ to eight decimal places. Those display values are never fed back into the calculation.

For LW 2014 the SAT z-score is about 2.42268 and the predicted IQ z-score is about 1.93814. This rounds to 1.94 at two decimals. The predicted IQ of 129.07 rounds to 129, giving 123 after adjustment. The IQ report gives 138.25 − 17 = 121.25, rounded to 121. Their average is 122.

## Limits

The calculation applies the same norms and offsets across survey years. SAT versions vary, respondents may recur across years, and the ClearerThinking gaps may differ in these samples. The calculation cannot establish that the surveys represent all rationalists. The SAT estimate moves one point for every point changed in its selection adjustment before averaging.
