---
slug: "ins-fleiss-kappa"
id: "INS-2311"
type: "أداة قياس"
level: "متقدم"
quality: "confirmed"
title: "Fleiss' Kappa (Interrater Agreement Statistic)"
en: "Fleiss' Kappa (Interrater Agreement Statistic)"
crumb: "Psychology ← Instruments ← Fleiss' Kappa"
active_end: "مستمر"
part: "psychology"
items_count: "A chance-corrected agreement index for more than two raters, used with binary or nominal-scale data, taking values between 0 and 1, where a value of 1 means complete agreement"
target_population: "Not applicable in the usual sense; this is a statistical method applied to rating data from a fixed number of raters assigning categorical ratings to items, rather than a self-report instrument administered to people"
reliability: "As a reliability statistic itself rather than a scale, Fleiss' kappa's own psychometric 'reliability' is better understood through its known limitations: a 2021 PMC article argues that the large-sample variance of Fleiss' generalized kappa is systematically being misused, is invalid as a precision measure for kappa, and cannot be used for constructing confidence intervals, meaning software-reported standard errors or confidence intervals should be treated with caution"
validity_note: "Fleiss' kappa's correction for chance is its main advantage over raw percent agreement, since it accounts for the amount of agreement expected by chance alone; it does not reduce to Cohen's kappa when the number of raters is 2, since its generalization is specifically designed to work for any constant number of raters giving categorical ratings; a design caveat noted on Wikipedia is that the condition of random sampling among raters makes Fleiss' kappa not suited for cases where all raters rate all patients, suggesting Conger's kappa as an alternative for that specific design; a 2023 arXiv paper notes that some scholars have pointed out that these kappa coefficients are not free from paradoxes and can occasionally yield unexpected results, and a 2018 comparison found that different kappa-family coefficients provide very different numerical values when applied to the same data"
psychometric_standing: "Fleiss' kappa is a standard, widely used multi-rater nominal agreement statistic whose chance correction is its central advantage over raw percent agreement, but it carries several well-documented methodological concerns: its fixed-rater-count assumptions, its unsuitability for designs where all raters rate all subjects (where Conger's kappa is recommended instead), documented confidence-interval and variance-estimation problems, and known paradoxes that can produce counterintuitive results; no dedicated source on its formal 'validity' or specific benchmark interpretation thresholds was located in this search, consistent with its nature as a statistical method rather than a psychological construct measure"
edges: []
related: []
gaps:
- "No dedicated source on Fleiss' kappa's formal validity or specific benchmark thresholds for interpretation was located in this search, which is expected given its nature as a statistical agreement method rather than a psychological construct-measuring instrument. Software-reported standard errors or confidence intervals for Fleiss' kappa should be treated with caution given the documented variance-estimation problems noted above."
---

# Fleiss' Kappa

Fleiss' kappa is a chance-corrected agreement index assessing the reliability of agreement between a fixed number of raters when assigning categorical ratings to a number of items. It can be used with binary or nominal-scale data, taking values between 0 and 1, where a value of 1 means complete agreement.

## Key Advantage

Fleiss' kappa's correction for chance is its main advantage over raw percent agreement, since it accounts for the amount of agreement that can be expected by chance alone.

## Relation to Cohen's Kappa

Fleiss' kappa does not reduce to Cohen's kappa when the number of raters is 2, since its generalization is specifically designed to work for any constant number of raters giving categorical ratings, unlike Cohen's kappa, which is specific to exactly two raters.

## Design Caveat

A noted limitation is that the condition of random sampling among raters makes Fleiss' kappa not suited for cases where all raters rate all patients or subjects; Conger's kappa is suggested as an alternative for that specific design.

## Variance and Confidence Interval Concerns

A 2021 study argues that the large-sample variance of Fleiss' generalized kappa is systematically being misused, is invalid as a precision measure for kappa, and cannot be used for constructing confidence intervals. Software-reported standard errors or confidence intervals for Fleiss' kappa should therefore be treated with caution.

## Known Paradoxes

A 2023 paper notes that some scholars have pointed out that kappa-family coefficients, including Fleiss' kappa, are not free from paradoxes and can occasionally yield unexpected results. A 2018 comparison found that different kappa-family coefficients provide very different numerical values when applied to the same data, a practical concern for anyone comparing agreement statistics across studies.

## Care in General Terms

Use and interpretation of this statistic's results should be guided by a qualified researcher trained in its application.

## Sources

- Wikipedia (en.wikipedia.org). Fleiss' Kappa.
- PMC8243202. Fleiss' Generalized Kappa Variance and Confidence Interval Misuse.
- arXiv (arxiv.org, 2303.12502). Measuring Agreement Among Several Raters Classifying Subjects into One or More (Hierarchical) Categories: A Generalization of Fleiss' Kappa.
