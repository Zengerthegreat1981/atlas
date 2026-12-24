slug: "ins-word-in-context-test"
id: "INS-5244"
type: "أداة قياس"
level: "متقدم"
quality: "unverified"
title: "Word-in-Context Test (WiC)"
en: "Word-in-Context Test (WiC)"
crumb: "Psychology ← Instruments ← Word-in-Context Test"
active_end: "مستمر"
part: "psychology"
items_count: "Introduced by Pilehvar and Camacho-Collados (2019) as a large-scale Word-in-Context dataset based on expert-curated annotations, for generic evaluation of context-sensitive meaning representations; part of the SuperGLUE benchmark for natural language processing (NLP) models, not a psychological assessment instrument in the traditional sense"
target_population: "Used as a computational linguistics/NLP benchmark for evaluating language models rather than for assessing individual human examinees"
reliability: "As an NLP benchmark dataset rather than a psychometric instrument administered to individuals, traditional reliability concepts (test-retest, internal consistency across human respondents) do not directly apply; the dataset's quality instead rests on expert-curated annotation agreement, which was not detailed in the accessible search results during this research"
validity_note: "The task is a binary classification benchmark: for a target word (verb or noun) presented in two contexts, c1 and c2, models must decide whether the word has the same sense in both — a sense-level evaluation approach, testing whether models can distinguish word senses without relying on a pre-defined sense inventory; BERT significantly outperforms the FastText static word embedding on it, per benchmark reports; related work includes a multilingual, cross-lingual version (MCL-WiC); given that this instrument is a computational benchmark rather than a clinical or educational psychometric test of a human construct, its inclusion in the Atlas manifest under a Dictionary of Psychology Terms source suggests the manifest entry may intend a different, more clinically-oriented instrument that was not identified during this research — a documented, specific identification caveat"
psychometric_standing: "unconfirmed"
edges: []
related: []
gaps:
- "This instrument is an NLP computational linguistics benchmark evaluating language models, not a traditional psychometric test administered to human examinees; given the manifest's source (a Dictionary of Psychology Terms), the entry may intend a different, more clinically-oriented instrument that was not identified during this research."
---

# Word-in-Context Test (WiC)

The Word-in-Context Test (WiC) was introduced by Pilehvar and Camacho-Collados (2019) as a large-scale dataset based on expert-curated annotations, for generic evaluation of context-sensitive meaning representations. It is part of the SuperGLUE benchmark for natural language processing (NLP) models.

## Task Structure

The task is a binary classification benchmark: for a target word (verb or noun) presented in two contexts, models must decide whether the word has the same sense in both. BERT significantly outperforms the FastText static word embedding on it, per benchmark reports. Related work includes a multilingual, cross-lingual version (MCL-WiC).

## Note

As this instrument is a computational NLP benchmark rather than a traditional psychometric test of a human construct, its reliability and validity are evaluated differently than for clinical or educational assessment instruments.

## Sources

- WiC: the Word-in-Context Dataset for Evaluating Context-Sensitive Meaning Representations (arxiv.org, pdf/1808.09121).
- Word-in-Context (WiC) task documentation (lscdbenchmark.readthedocs.io, en/latest/tasks/wic.html).
- Term source in the Atlas book collection: Dictionary of Psychology Terms, p. 439.
