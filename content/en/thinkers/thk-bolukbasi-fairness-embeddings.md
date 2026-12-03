---
slug: "thk-bolukbasi-fairness-embeddings"
id: "THK-13221"
type: "مفكر"
part: "linguistics"
level: "متقدم"
title: "Tolga Bolukbasi"
en: "Tolga Bolukbasi"
dates: "Contemporary"
country: "Multiple"
language: "English"
active_start: 1960
active_end: "ongoing"
major_works: []
major_schools: []
edges: []
related: []
gaps: []
---

# Tolga Bolukbasi

A computer researcher specialized in machine learning and natural language processing, known for his landmark paper "Man is to Computer Programmer as Woman is to Homemaker? Debiasing Word Embeddings" (2016), published in collaboration with Kai-Wei Chang, James Zou, Venkatesh Saligrama, and Adam Kalai, which is counted among the first systematic quantitative studies to document the gender bias latent in the word vector representation models (Word Embeddings) widely used in natural language processing.

## The Problem: Bias Latent in Vector Representations

Word vector representation models (such as the famous Word2Vec model) rely on representing each word with a numerical vector derived statistically from patterns of its co-occurrence with other words across huge text corpora (such as Google News). Bolukbasi and his colleagues showed that these vectors, despite their efficiency in capturing useful semantic and syntactic relationships (such as the vector difference between "king" and "man" being approximately equal to the difference between "queen" and "woman"), also capture, systematically, harmful cultural gender biases latent in the texts they were trained on, as the model produces analogies of the type "man is to computer programmer as woman is to homemaker" when asked to complete analogies similar to the semantically correct "king and queen" analogy.

## Measuring Bias Quantitatively

The paper presented a quantitative methodology for measuring the degree of gender bias in word vectors, by defining a "gender direction" (Gender Direction) in the vector space (derived from pairs of words such as "he/she" and "man/woman"), then measuring how far words that are in principle gender-neutral (such as occupation names: "nurse," "engineer," "secretary") lean toward one of the two poles of this axis. The results showed that many occupation names were strongly biased toward a specific gender pole, reflecting the prevailing social stereotypes in the training texts, not any objective linguistic or semantic property of the occupation itself.

## The Debiasing Algorithm

Alongside diagnosing the problem, the team proposed an algorithm for "debiasing" (Debiasing) word vectors without harming their general functional quality in other linguistic tasks: neutralizing words that are in principle gender-neutral (such as occupation names) by removing their projection on the extracted gender axis, while deliberately preserving the linguistically legitimate gender differences (such as the difference between "king" and "queen" themselves, or "father" and "mother"), which should not be neutralized because they reflect a correct semantic distinction and not a harmful cultural bias.

## Criticism and Later Development

This methodology faced later criticism from researchers (among them Hila Gonen and Yoav Goldberg, 2019) who showed that superficial debiasing through this method may hide the bias from direct measurement metrics without actually removing it from the deep structure of the vector space, since the model can recover the apparently neutralized gender information through other residual nonlinear statistical patterns. This criticism led to the emergence of an active research field searching for more robust metrics and methods for evaluating and correcting bias in language models, which later extended from static word vectors to contemporary contextual large language models.

## The Wider Significance of the Work

The paper represented a turning point in the natural language processing community's awareness that "neutral" algorithms mathematically are not necessarily neutral socially, but reflect and sometimes amplify the biases latent in their training data, and it established a growing research field concerned with fairness and algorithmic accountability (Fairness & Accountability in Machine Learning) that today extends to contemporary large language models and their applications in hiring, machine translation, and recommendation systems. The paper has been cited thousands of times in the later literature, and has become a foundational reference taught in courses on AI ethics and natural language processing around the world, alongside a parallel study by Aylin Caliskan and her colleagues (2017) which showed that similar biases (racial and gender) also appear in implicit association tests applied to word vectors, thereby widening the scope of concern about algorithmic bias beyond gender alone.

## Its Relation to the Arabic Language and Its Machine Processing

The results of this research aroused a parallel interest in studying similar biases in vector representation models trained on Arabic corpora, where later studies documented similar gender and class biases in Arabic word representations (such as the association of the names of some occupations with one gender rather than the other despite the word's grammatical validity for both genders through regular feminization), which made the methodology of Bolukbasi and his colleagues a methodological starting point for Arab researchers interested in the ethics of Arabic machine language processing.

## Sources

- Bolukbasi, Tolga; Chang, Kai-Wei; Zou, James Y.; Saligrama, Venkatesh; Kalai, Adam T. (2016). "Man is to Computer Programmer as Woman is to Homemaker? Debiasing Word Embeddings." *Advances in Neural Information Processing Systems (NeurIPS)* 29.
- Gonen, Hila; Goldberg, Yoav (2019). "Lipstick on a Pig: Debiasing Methods Cover up Systematic Gender Biases in Word Embeddings But Do Not Remove Them." *Proceedings of NAACL-HLT*.
- Caliskan, Aylin; Bryson, Joanna J.; Narayanan, Arvind (2017). "Semantics Derived Automatically from Language Corpora Contain Human-Like Biases." *Science* 356(6334).
