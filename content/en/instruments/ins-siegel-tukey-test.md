slug: "ins-siegel-tukey-test"
id: "INS-4497"
type: "أداة قياس"
level: "متقدم"
quality: "confirmed"
title: "Siegel-Tukey Test"
en: "Siegel-Tukey Test"
crumb: "Psychology ← Instruments ← Siegel-Tukey Test"
active_end: "مستمر"
part: "psychology"
items_count: "A nonparametric statistical procedure, not a psychometric instrument; introduced by Sidney Siegel and John Tukey in 1960 in the Journal of the American Statistical Association ('A Nonparametric Sum of Ranks Procedure for Relative Spread in Unpaired Samples')"
target_population: "Used by researchers analyzing whether two groups differ in dispersion (spread) rather than central tendency/location, on data that is at least ordinal in measurement"
reliability: "As a statistical procedure rather than a measurement instrument, conventional psychometric reliability concepts (such as internal consistency or test-retest reliability) do not directly apply; the test's method pools and ranks the data from both groups in an alternating-extremes pattern, then applies a Wilcoxon rank-sum test to those ranks"
validity_note: "The test's validity as a statistical method has a recognized limitation: it is sensitive to differences in medians, and may, under certain conditions, indicate significance due to differences in medians rather than true differences in variability/dispersion; because of this, some statistical references suggest considering the Mood test or the Ansari-Bradley test as alternatives; the test is also noted to have relatively low statistical power"
psychometric_standing: "confirmed"
edges: []
related: []
gaps:
- "As a statistical hypothesis test rather than a psychometric instrument, conventional reliability/validity concepts for self-report or performance measures do not directly apply; its known methodological limitation is that it can indicate significance due to median differences rather than true dispersion differences, and it has relatively low power compared to some alternatives (Mood test, Ansari-Bradley test)."
---

# Siegel-Tukey Test

The Siegel-Tukey test is a nonparametric statistical procedure, not a psychometric instrument. It was introduced by Sidney Siegel and John Tukey in 1960 in the Journal of the American Statistical Association ("A Nonparametric Sum of Ranks Procedure for Relative Spread in Unpaired Samples"). It is used by researchers analyzing whether two groups differ in dispersion (spread) rather than central tendency/location, on data that is at least ordinal in measurement.

## Method and Limitations

As a statistical procedure rather than a measurement instrument, conventional psychometric reliability concepts (such as internal consistency or test-retest reliability) do not directly apply. The test's method pools and ranks the data from both groups in an alternating-extremes pattern, then applies a Wilcoxon rank-sum test to those ranks.

The test's validity as a statistical method has a recognized limitation: it is sensitive to differences in medians, and may, under certain conditions, indicate significance due to differences in medians rather than true differences in variability/dispersion. Because of this, some statistical references suggest considering the Mood test or the Ansari-Bradley test as alternatives. The test is also noted to have relatively low statistical power. It is available in R (the DescTools and PMCMRplus packages) and in Wolfram Language as SiegelTukeyTest; PMCMRplus also provides a k-sample generalization, the Meyer-Bahlburg test (1970).

## Sources

- Siegel & Tukey (1960), original method (en.wikipedia.org, "wiki/Siegel%E2%80%93Tukey_test").
- PMCMRplus R package documentation (search.r-project.org, "CRAN/refmans/PMCMRplus/html/siegelTukeyTest.html").
- Term source in the Atlas book collection: APA Dictionary of Statistics and Research Methods, Sheldon Zedeck (Ed.), American Psychological Association (2013), p. 334.
