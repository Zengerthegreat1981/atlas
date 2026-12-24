---
slug: "ins-durbin-watson-test"
id: "INS-2080"
type: "أداة قياس"
level: "متقدم"
quality: "confirmed"
title: "Durbin-Watson Test"
en: "Durbin-Watson Test"
crumb: "Psychology ← Instruments ← Durbin-Watson Test"
active_end: "مستمر"
part: "psychology"
items_count: "A single statistic computed as the sum of squared differences between successive residuals, divided by the sum of squared residuals, ranging from 0 to 4"
target_population: "Researchers conducting regression analysis, checking for autocorrelation at lag 1 in regression residuals, documented within the APA Dictionary of Statistics and Research Methods"
reliability: "Not applicable in the traditional psychometric sense, as this is a statistical regression diagnostic rather than a self-report or observer-rated instrument"
validity_note: "A value near 2 indicates no autocorrelation, values well below 2 suggest positive autocorrelation, and values above 2 suggest negative autocorrelation; decisions use lower and upper critical values (dL and dU) that depend on the significance level and regression degrees of freedom, with a result between these bounds considered inconclusive"
psychometric_standing: "developed by James Durbin and Geoffrey Watson in 1950 and 1951 (building on John von Neumann's 1941 derivation of the small-sample distribution of the underlying ratio), a standard regression diagnostic included in many statistical packages such as R, Stata, SAS, and SPSS, documented within the APA Dictionary of Statistics and Research Methods"
edges: []
related: []
gaps: []
---

# Durbin-Watson Test

The Durbin-Watson Test is a statistical regression diagnostic that checks for autocorrelation at lag 1 in regression residuals, documented within the APA Dictionary of Statistics and Research Methods.

## Development

James Durbin and Geoffrey Watson developed the test and its bounds tests in 1950 and 1951, building on John von Neumann's 1941 derivation of the small-sample distribution of the underlying ratio. The test examines whether each prediction error is related to the one before it, with the null hypothesis being that errors are serially uncorrelated and the alternative hypothesis being a first-order autoregressive process.

## Statistical Method

The statistic is the sum of squared differences between successive residuals, divided by the sum of squared residuals. For large samples, the value is approximately 2(1 − ρ̂), where ρ̂ is the lag-1 residual autocorrelation. Values range from 0 to 4: a value near 2 indicates no autocorrelation, values well below 2 suggest positive autocorrelation, and values above 2 suggest negative autocorrelation. Decisions use lower and upper critical values (dL and dU) that depend on the significance level and regression degrees of freedom, with a result between these bounds considered inconclusive; if the design matrix is known, exact critical values can be computed. The Durbin h-statistic serves as an alternative when lagged dependent variables are included, since the Durbin-Watson test is inappropriate in that case.

## Use in Research

The Durbin-Watson test is a standard regression diagnostic, included in many statistical packages such as R, Stata, SAS, and SPSS. Uncorrected positive autocorrelation can make standard errors too small, inflating t-statistics and increasing false rejections of null hypotheses, making this test an important check before interpreting regression results. If autocorrelation is found, the Cochrane-Orcutt procedure is suggested as a remedy, with the Breusch-Godfrey and Ljung-Box tests offered as alternative diagnostic approaches.

## Research Significance

The Durbin-Watson Test supports researchers by providing a standardized way to detect autocorrelation in regression residuals, informing whether standard errors and significance tests from a regression model can be trusted, and guiding the choice of remedial procedures when autocorrelation is detected.

## Sources

- Wikipedia contributors. Durbin-Watson statistic (describing the test's development, statistical method, interpretation, and use in detail). en.wikipedia.org/wiki/Durbin%E2%80%93Watson_statistic.
- Term source in the Atlas book collection: Zedeck, S. (ed.), APA Dictionary of Statistics and Research Methods, American Psychological Association (2013), p. 107.
