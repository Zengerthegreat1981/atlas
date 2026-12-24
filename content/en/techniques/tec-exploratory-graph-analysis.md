---
slug: "tec-exploratory-graph-analysis"
id: "TEC-2648"
type: "technique"
part: "psychology"
level: 2
quality: "confirmed"
title: "Exploratory Graph Analysis"
en: "Exploratory Graph Analysis"
crumb: "Psychology ← Techniques ← Exploratory Graph Analysis"
edges: []
related: []
gaps: []
source_book: "Colin Cooper - An Introduction to Psychometrics and Psychological Assessment: Using, Interpreting and Developing Tests"
source_page: 422
---

## Overview

Exploratory Graph Analysis (EGA) is a network-psychometrics method for estimating how many underlying dimensions a set of psychological measures actually contains, introduced by Golino and Epskamp in a 2017 PLOS ONE paper. The method frames dimensionality estimation as a problem of estimating a graphical model using the graphical lasso technique, with the Extended Bayesian Information Criterion (EBIC) used to set the model's regularization parameter; once this network model is estimated, specific dimensions are identified through cluster detection applied directly to that network structure.

The method's originators specifically positioned EGA against established alternatives such as parallel analysis and related dimensionality criteria, which they argue perform inconsistently across different data conditions; their simulation study compared EGA directly against Parallel Analysis, the Minimum Average Partial (MAP) criterion, BIC, EBIC, and Very Simple Structure (VSS) as competing methods. EGA sits within the broader field of network psychometrics, which treats observed item responses as linked through a network of pairwise conditional dependencies rather than solely as indicators pointing to one or more latent variables in the traditional factor-analytic sense; a Nature Reviews Methods Primer on psychometric network analysis positions this network approach as a genuine complement to, rather than a simple replacement for, traditional exploratory factor analysis. The EGAnet R package (version 2.3.0, as of April 2025) implements the full EGA framework for practical psychometric use.

## How it is used

A psychometrician or psychological researcher applies Exploratory Graph Analysis by estimating a graphical network model of item-level responses using the graphical lasso with EBIC regularization, then using cluster detection on this resulting network to determine the number of underlying dimensions present in a psychological measure, often comparing these results against traditional dimensionality methods such as parallel analysis for validation.

## Limits of current evidence

EGA's origin (Golino and Epskamp, 2017), its core methodology (graphical lasso, EBIC, cluster detection), and its position within the broader network psychometrics field are well documented through the original PLOS ONE paper and subsequent methodological literature, including a Nature Reviews Methods Primer.

## Sources

- PMC, Golino & Epskamp (2017), "Exploratory Graph Analysis: A New Approach for Estimating the Number of Dimensions in Psychological Research." https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5465941/
- Nature Reviews Methods Primers, psychometric network analysis primer. https://www.doi.org/10.1038/s43586-021-00055-w
- CRAN, EGAnet R package documentation. https://stat.ethz.ch/CRAN/web/packages/EGAnet/EGAnet.pdf
