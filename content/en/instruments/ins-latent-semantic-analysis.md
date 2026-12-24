---
slug: "ins-latent-semantic-analysis"
id: "INS-2979"
type: "أداة قياس"
level: "متقدم"
quality: "confirmed"
title: "Latent Semantic Analysis"
en: "Latent Semantic Analysis"
crumb: "Psychology ← Instruments ← Latent Semantic Analysis"
active_end: "مستمر"
part: "psychology"
items_count: "A computational method rather than a fixed-item instrument: builds a term-document matrix, applies singular value decomposition, and truncates to rank k, with typical values of roughly 100 to 300 dimensions"
target_population: "Text corpora and word-association data, analyzed computationally for underlying semantic structure, with applications to models of human semantic memory, documented within The Cambridge Handbook of Metaphor and Thought, edited by Raymond W. Gibbs Jr."
reliability: "Not applicable in the traditional psychometric sense, as LSA is a computational text-analysis method; choosing the number of dimensions has no simple rule and is usually tuned empirically, and LSA assumes a Gaussian model while observed word counts look more Poisson-like, limitations that led to the development of Probabilistic LSA"
validity_note: "LSA similarity has been used as a model of semantic memory: word pairs with higher LSA similarity are more likely to be recalled one after another in free-recall tasks, a pattern known as the semantic proximity effect, with shorter inter-response times, and recall errors tend to be semantically related items from earlier study lists, known as prior-list intrusions, findings that support LSA's validity as a psychological model of semantic relatedness"
psychometric_standing: "developed by Scott Deerwester, Susan Dumais, George Furnas, Richard Harshman, Thomas Landauer, Karen Lochbaum, and Lynn Streeter, first applied to text at Bellcore in the late 1980s, with a retrieval method using latent semantic structure patented in 1988 and the seminal paper appearing the same year, followed by a fuller version in the Journal of the American Society for Information Science in 1990, documented within The Cambridge Handbook of Metaphor and Thought"
edges: []
related: []
gaps: []
---

# Latent Semantic Analysis

Latent Semantic Analysis (LSA), developed by Scott Deerwester, Susan Dumais, George Furnas, Richard Harshman, Thomas Landauer, Karen Lochbaum, and Lynn Streeter, first applied to text at Bellcore in the late 1980s, is a natural language processing technique, rooted in distributional semantics, that finds relationships between documents and the terms they contain by mapping both into a shared set of latent concepts, documented within The Cambridge Handbook of Metaphor and Thought, edited by Raymond W. Gibbs Jr.

## Mathematical Method

LSA rests on the distributional hypothesis: words that appear in similar contexts tend to have similar meanings. The method builds a term-document matrix A, with terms as rows and documents as columns, with cells holding weighted counts, often tf-idf or log-entropy weighting, then applies singular value decomposition, A = TSDᵀ, where T holds term vectors, S is a diagonal matrix of decreasing singular values, and D holds document vectors. The matrix is truncated to rank k, keeping only the largest k singular values, typically roughly 100 to 300 dimensions, yielding the best rank-k approximation and filtering out noise; comparisons in the reduced space then use cosine similarity between document vectors, term vectors, or a query folded into the space.

## Applications in Psychology and Cognitive Science

LSA similarity has been used as a model of semantic memory: word pairs with higher LSA similarity are more likely to be recalled one after another in free-recall tasks, a pattern known as the semantic proximity effect, with shorter inter-response times, and recall errors tend to be semantically related items from earlier study lists, known as prior-list intrusions. LSA has been compared with human word-association data, such as the Word Association Spaces model, which includes relatedness measures for over 72,000 word pairs, together supporting LSA's standing as a cognitively plausible model of semantic relatedness beyond its original text-retrieval applications.

## Limitations

The reduced dimensions are hard to interpret, and each word has a single vector, so polysemous words get averaged meanings. LSA assumes a Gaussian model, while observed word counts look more Poisson-like, a mismatch that led to the development of Probabilistic LSA, and choosing the number of dimensions has no simple rule and is usually tuned empirically, limitations relevant to both its text-analysis and psychological modeling applications.

## Sources

- Wikipedia contributors. Latent semantic analysis (describing the developers, mathematical method, psychological applications, and limitations in detail). en.wikipedia.org/wiki/Latent_semantic_analysis.
- Term source in the Atlas book collection: Gibbs, R. W., Jr. (ed.), The Cambridge Handbook of Metaphor and Thought, p. 7.
