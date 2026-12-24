slug: "ins-tukeys-honestly-significant-difference-test"
id: "INS-5066"
type: "أداة قياس"
level: "متقدم"
quality: "confirmed"
title: "Tukey's Honestly Significant Difference Test (HSD)"
en: "Tukey's Honestly Significant Difference Test (HSD)"
crumb: "Psychology ← Instruments ← Tukey's Honestly Significant Difference Test"
active_end: "مستمر"
part: "psychology"
items_count: "Not a psychometric test but a post hoc statistical procedure that compares every pair of group means while controlling the family-wise error rate; uses the studentized range (q) distribution; typically applied after a significant ANOVA; implemented in software such as SciPy (scipy.stats.tukey_hsd)"
target_population: "Used across quantitative research wherever multiple group-mean comparisons follow a significant ANOVA"
reliability: "Not applicable in the traditional psychometric sense, since this is a statistical procedure rather than a measurement instrument; its properties are mathematically derived rather than empirically estimated via reliability coefficients"
validity_note: "The method's validity as a family-wise error control procedure rests on its mathematical derivation rather than empirical validation studies; the original formulation assumed equal group sizes, and in the case of unequal sample sizes the test uses the Tukey-Kramer method, with the Tukey method noted as conservative when there are unequal sample sizes; if equal variances are not assumed, the test instead uses the Games-Howell method; the main assumptions are independent observations, normally distributed data within groups, and equal finite variance across groups — violations of these assumptions are a documented limitation requiring the variant methods noted above"
psychometric_standing: "confirmed"
edges: []
related: []
gaps:
- "This entry describes a statistical procedure, not a psychometric instrument; traditional reliability/validity framing does not directly apply, and its appropriate use depends on meeting specific assumptions (independence, normality, equal variances) or substituting the Tukey-Kramer or Games-Howell variants when those assumptions are violated."
---

# Tukey's Honestly Significant Difference Test (HSD)

Tukey's Honestly Significant Difference Test (HSD) is not a psychometric test but a post hoc statistical procedure that compares every pair of group means while controlling the family-wise error rate. It uses the studentized range (q) distribution and is typically applied after a significant ANOVA. It is implemented in software such as SciPy (scipy.stats.tukey_hsd).

## Method Notes

The original formulation assumed equal group sizes. In the case of unequal sample sizes, the test uses the Tukey-Kramer method, and the Tukey method is noted as conservative when there are unequal sample sizes. If equal variances are not assumed, the test instead uses the Games-Howell method. The main assumptions are independent observations, normally distributed data within groups, and equal finite variance across groups.

## Sources

- Tukey's range test, general background (en.wikipedia.org, wiki/Tukey_range_test).
- scipy.stats.tukey_hsd documentation (docs.scipy.org, doc/scipy/reference/generated/scipy.stats.tukey_hsd.html).
- Term source in the Atlas book collection: APA Dictionary of Statistics and Research Methods, Sheldon Zedeck (2013), p. 391.
