---
slug: "tec-procrustes-rotation"
id: "TEC-4627"
type: "technique"
part: "psychology"
level: 2
quality: "confirmed"
title: "Procrustes Rotation"
en: "Procrustes Rotation"
crumb: "Psychology ← Techniques ← Procrustes Rotation"
edges: []
related: []
gaps:
  - "This search drew on journal abstracts and article excerpts rather than a single authoritative textbook definition; a full description from Colin Cooper's 'An Introduction To Psychometrics and Psychological Assessment' (the manifest's cited source) was not directly retrieved."
  - "Manifest source (Cooper, p. 423) was not directly examined."
source_book: "An Introduction To Psychometrics and Psychological Assessment - Using, Interpreting and Developing Tests-Routledge (2023) - Colin Cooper"
source_page: 423
---

## Overview

Procrustes Rotation is a target-based statistical technique used in factor analysis and psychometrics for rotating a factor loading matrix toward a pre-specified target pattern, rather than toward a generic simple-structure criterion as in standard exploratory rotations (such as Varimax). The researcher specifies, in advance, a target matrix representing their theoretical expectation of how the factor loadings should look, and the rotation procedure then mathematically adjusts the loadings to fit that target as closely as possible, minimizing the distance between the obtained and target matrices.

This technique represents a form of "unrestricted factor analysis," positioned as an alternative to formal confirmatory factor analysis: rather than fixing a confirmatory model with specific parameters constrained to exact values, Procrustes rotation allows the loadings to be freely estimated and then rotated toward the researcher's proposed target, offering more analytic flexibility while still incorporating theoretical expectations into the solution. Target specification can take different forms: in a "fully specified" target rotation, every single loading in the matrix is assigned a specific numeric value in advance (commonly 1 for loadings expected to be salient and 0 for all others), and the rotation minimizes a complexity-based mathematical function to achieve the best fit to this fully specified target; in a "partially specified" target rotation, a common and more flexible variant, only some entries (such as the zeros, representing loadings expected to be negligible) are constrained, while others are left free to be estimated. The method exists in both orthogonal forms (where factors remain uncorrelated) and oblique forms (where factors are permitted to correlate), with multiple specific mathematical variants developed by different researchers for each. Two-step exploratory variants also exist, such as the Promax rotation procedure, which first applies a standard simple-structure rotation (such as Varimax) to build an initial target, and then applies an oblique Procrustes rotation to further refine the solution toward that target. A further extension, Generalized Procrustes Analysis, rotates several separate factor loading matrices simultaneously toward a single, common solution, useful when comparing factor structures across multiple samples or studies.

## How it is used

A psychometrician or researcher conducting factor analysis specifies a target loading matrix in advance, based on theoretical expectations about which items should load on which factors, and then applies Procrustes rotation to mathematically rotate the empirically obtained factor loadings as closely as possible toward that pre-specified target, using this technique when they want to test or confirm a theoretically expected factor structure with more analytic flexibility than a fully confirmatory factor analysis would allow, or when comparing and aligning factor structures obtained across multiple independent samples or studies.

## Limits of current evidence

Procrustes Rotation is a well-established, standard statistical technique within exploratory and semi-confirmatory factor analysis, with a clear mathematical rationale and multiple documented variants (orthogonal/oblique, fully/partially specified, and generalized multi-matrix forms) described consistently across the psychometric literature. This search drew on journal abstracts and article excerpts rather than a single authoritative textbook definition, and this entry's account relies on this literature rather than the manifest's specifically cited textbook passage, which was not examined directly.

## Sources

- Springer, Psychometrika journal article, "Techniques for Rotating Two or More Loading Matrices to Optimal Agreement and Simple Structure." https://www.cambridge.org/core/journals/psychometrika/article/techniques-for-rotating-two-or-more-loading-matrices-to-optimal-agreement-and-simple-structure-a-comparison-and-some-technical-details/A08F850697E5B75B3C3E6BF92FA8080A
- PMC, article discussing unrestricted factor analysis based on Procrustes rotation. https://pmc.ncbi.nlm.nih.gov/articles/PMC4665092
- Springer, Behavior Research Methods article on rotation techniques in factor analysis. https://link.springer.com/content/pdf/10.3758/s13428-019-01209-1.pdf
