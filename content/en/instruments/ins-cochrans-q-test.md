---
slug: "ins-cochrans-q-test"
id: "INS-1624"
type: "أداة قياس"
level: "متقدم"
quality: "confirmed"
title: "Cochran's Q Test"
en: "Cochran's Q Test"
crumb: "Psychology ← Instruments ← Cochran's Q Test"
active_end: "مستمر"
part: "psychology"
items_count: "A statistical test applied to a table of b blocks (rows) by k treatments (columns), with k > 2, rather than a fixed-item questionnaire"
target_population: "Research data from a two-way randomized block design with a binary response variable, such as interobserver consistency checks"
reliability: "Not applicable in the traditional psychometric sense; this is a statistical test rather than a measurement instrument"
validity_note: "The chi-squared approximation underlying the test requires a large number of blocks, randomly selected blocks, and binary outcomes coded consistently within each block; for small samples, exact critical regions can be computed instead using methods from Patil (1975) and Fahmy and Bellétoile (2017)"
psychometric_standing: "a well-established nonparametric statistical test developed by William Gemmell Cochran in 1950, documented within the APA Dictionary of Statistics and Research Methods"
edges: []
related: []
gaps: []
---

# Cochran's Q Test

Cochran's Q Test is a nonparametric statistical test developed by William Gemmell Cochran, credited to his 1950 paper "The Comparison of Percentages in Matched Samples," published in Biometrika, documented within the APA Dictionary of Statistics and Research Methods.

## Purpose and Structure

The test evaluates whether k treatments have identical effects in a two-way randomized block design where the response is binary, such as success/failure or 1/0 coding. The null hypothesis states that the treatments are equally effective. Data form a table of b blocks (rows) by k treatments (columns), with k greater than 2. The test statistic is calculated as T = k(k−1) times the sum over treatments of the squared deviation of each treatment's column total from the grand mean, divided by the sum over blocks of each block's row total multiplied by k minus that row total. For a given significance level, the null hypothesis is rejected when this test statistic exceeds the corresponding quantile of a chi-squared distribution with k − 1 degrees of freedom.

## Applications and Related Tests

Cochran's Q Test is often used to check interobserver consistency, such as whether multiple raters or respondents answer k questions at equal rates. When a significant overall result is found, pairwise comparisons between two specific treatments can follow to identify which comparisons drive the overall difference. For small samples, exact critical regions can be computed using methods developed by Patil (1975) and Fahmy and Bellétoile (2017), rather than relying on the chi-squared approximation, which requires a sufficiently large number of blocks.

## Relationship to Other Statistical Tests

The Friedman test or the Durbin test is more appropriate when responses are non-binary rather than binary. With exactly two treatments, Cochran's Q Test becomes mathematically equivalent to McNemar's test, situating it within a broader family of nonparametric tests for repeated or matched binary measurements.

## Clinical and Research Significance

Cochran's Q Test supports researchers across psychology and other fields by providing a rigorous, nonparametric way to test whether multiple treatments or conditions produce equivalent binary outcomes within a matched or repeated-measures design, informing conclusions about treatment effectiveness and supporting checks on measurement consistency across raters or observers.

## Sources

- Wikipedia contributors. Cochran's Q test (describing the test's developer, year, structure, formula, assumptions, applications, and relationship to other statistical tests in detail). en.wikipedia.org/wiki/Cochran%27s_Q_test.
- Term source in the Atlas book collection: APA Dictionary of Statistics and Research Methods (Sheldon Zedeck, Ph.D., ed., American Psychological Association, 2013), p. 48.
