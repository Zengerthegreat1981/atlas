slug: "ins-shapiro-wilk-test"
id: "INS-4454"
type: "أداة قياس"
level: "متقدم"
quality: "confirmed"
title: "Shapiro-Wilk Test"
en: "Shapiro-Wilk Test"
crumb: "Psychology ← Instruments ← Shapiro-Wilk Test"
active_end: "مستمر"
part: "psychology"
items_count: "A statistical test of normality, published in 1965 by Samuel Sanford Shapiro and Martin Wilk; not a psychometric instrument but a statistical procedure used in psychological research methodology; cited in the APA Dictionary of Statistics and Research Methods"
target_population: "Used broadly across psychological and statistical research to test whether a sample could have come from a normally distributed population, as a precondition check for many parametric statistical tests"
reliability: "As a deterministic statistical calculation rather than a measurement instrument, conventional psychometric reliability (internal consistency, test-retest) does not apply; its statistical properties instead concern power and accuracy: Monte Carlo simulation has found that the Shapiro-Wilk test has the best power for a given significance level among common normality tests, followed closely by Anderson-Darling, when compared with Kolmogorov-Smirnov and Lilliefors tests, across a wide range of alternative distributions"
validity_note: "The statistic is obtained by dividing the square of an appropriate linear combination of the sample order statistics by the sum of squares error, effectively comparing the order statistics of the data to the theoretical order statistics of a normal distribution; software implementations differ in sample size limits (e.g., R's shapiro.test accepts between 3 and 5000 non-missing values); the test will almost always reject its null hypothesis when the sample is very large, a known practical limitation when applying it to large datasets"
psychometric_standing: "confirmed"
edges: []
related: []
gaps:
- "The Shapiro-Wilk test is a statistical procedure, not a psychometric instrument; its 'reliability' and 'validity' here refer to statistical properties (power, accuracy of critical values) rather than psychometric reliability or validity of a measurement scale."
- "A well-known practical limitation: the test will almost always reject its null hypothesis of normality when applied to very large samples, even for near-normal data, limiting its usefulness for large-sample normality checks."
---

# Shapiro-Wilk Test

The Shapiro-Wilk Test is a statistical test of normality, published in 1965 by Samuel Sanford Shapiro and Martin Wilk. It is not a psychometric instrument but a statistical procedure used in psychological research methodology, cited in the APA Dictionary of Statistics and Research Methods.

## Statistical Properties

As a deterministic statistical calculation rather than a measurement instrument, conventional psychometric reliability (internal consistency, test-retest) does not apply. Its statistical properties instead concern power and accuracy: Monte Carlo simulation has found that the Shapiro-Wilk test has the best power for a given significance level among common normality tests, followed closely by Anderson-Darling, when compared with Kolmogorov-Smirnov and Lilliefors tests, across a wide range of alternative distributions.

## How It Works and Limitations

The statistic is obtained by dividing the square of an appropriate linear combination of the sample order statistics by the sum of squares error, effectively comparing the order statistics of the data to the theoretical order statistics of a normal distribution. Software implementations differ in sample size limits (e.g., R's shapiro.test accepts between 3 and 5000 non-missing values). The test will almost always reject its null hypothesis when the sample is very large, a known practical limitation when applying it to large datasets.

## Sources

- Shapiro-Wilk test overview (en.wikipedia.org, "wiki/Shapiro-Wilk_test").
- Term source in the Atlas book collection: APA Dictionary of Statistics and Research Methods, Sheldon Zedeck (ed.), American Psychological Association (2013), p. 334.
