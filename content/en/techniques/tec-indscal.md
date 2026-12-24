---
slug: "tec-indscal"
id: "TEC-3277"
type: "technique"
part: "psychology"
level: 2
quality: "confirmed"
title: "INDSCAL (Individual Differences Scaling)"
en: "INDSCAL (Individual Differences Scaling)"
crumb: "Psychology ← Techniques ← INDSCAL (Individual Differences Scaling)"
edges: []
related: []
gaps:
  - "The kinds of individual differences in perception permitted by INDSCAL's weighted Euclidean model are much more restricted than those allowed by Tucker's Three-mode Multidimensional Scaling or Carroll's Idiosyncratic Scaling models; group-average and individual weighting parameters may not be estimated uniquely without imposing subjective constraints that could encourage misleading interpretations."
source_book: "Carroll & Chang (1970) - INDSCAL psychometric model"
source_page: 0
---

## Overview

INDSCAL (Individual Differences Scaling) is a psychometric model, introduced by Carroll and Chang in 1970, used for comparing multidimensional scaling solutions across multiple individuals who have each rated the same set of stimuli. The method takes one similarity or dissimilarity matrix as input per subject (usually one matrix per participant in a study), and returns a shared, group-average stimulus space along with a weight for each dimension for every individual subject, with that weight indicating the specific subject's own perceptual emphasis on each dimension.

INDSCAL is formally a weighted Euclidean model: each individual subject's own similarity matrix is approximated by the shared, group-average configuration scaled by that specific subject's own diagonal weighting matrix, with the underlying statistical criterion minimizing the sum of squared differences between each individual's observed matrix and this weighted group-average approximation. A key limitation is that the kinds of individual differences in perception the model permits are considerably more restricted than those allowed by alternative models, such as Tucker's Three-mode Multidimensional Scaling (TMMDS) or Carroll's own later Idiosyncratic Scaling (IDIOSCAL) model; additionally, the group-average and individual weighting parameters may not be uniquely estimable without imposing subjective constraints that risk encouraging misleading interpretations. Subsequent methodological development has extended the original model: Takane, Young, and de Leeuw (1977) developed a nonmetric alternating least squares version incorporating optimal scaling features, formally generalizing Eckart and Young's two-way canonical decomposition to the n-way case; more recent work includes a two-phase algorithm by Gower, Le Roux, and Gardner-Lubbe (2022) aimed specifically at improving interpretation of the group-average and individual weight components.

## How it is used

A researcher collects one similarity or dissimilarity matrix from each of several individual subjects who have rated the same set of stimulus objects, then applies INDSCAL to derive a shared, group-average multidimensional stimulus space along with individual dimension weights for each subject, allowing the researcher to characterize how different individuals emphasize different perceptual dimensions of the same stimuli.

## Limits of current evidence

INDSCAL's core mathematical model and its introduction by Carroll and Chang in 1970 are well documented through psychometric literature; however, the model carries documented restrictions on the kinds of individual differences it can represent compared to alternative models, and its parameters may not be uniquely estimable without additional subjective constraints.

## Sources

- Open University, "Procrustes Analysis of INDSCAL" paper. https://www5.open.ac.uk/stem/mathematics-and-statistics/sites/www.open.ac.uk.stem.mathematics-and-statistics/files/files/ProcrustesINDSCAL.pdf
- University of Amsterdam (Praat Manual), "Individual Difference Scaling." https://www.fon.hum.uva.nl/praat/manual/individual_difference_scaling.html
- Leiden University, Takane, Young & de Leeuw (1977), nonmetric INDSCAL paper. https://three-mode.leidenuniv.nl/pdf/t/takane_etal1977pmet.pdf
