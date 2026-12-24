---
slug: "ins-magnetic-resonance-spectroscopy-mrs"
id: "INS-3121"
type: "أداة قياس"
level: "متقدم"
quality: "confirmed"
title: "Magnetic Resonance Spectroscopy (MRS)"
en: "Magnetic Resonance Spectroscopy (MRS)"
crumb: "Psychiatry ← Instruments ← Magnetic Resonance Spectroscopy (MRS)"
active_end: "مستمر"
part: "psychiatry"
items_count: "Most scans sample a single voxel via Single Voxel Spectroscopy (SVS); Magnetic Resonance Spectroscopic Imaging (MRSI) maps spectra across a region but takes longer and is more prone to artifacts; STEAM and PRESS are the most widely used pulse sequences, with newer SPECIAL and sLASER sequences representing the current state of the art for localization"
target_population: "Patients and research participants assessed for brain metabolite levels in conditions including depression, bipolar disorder, schizophrenia, autism, neurodegenerative disease, epilepsy, stroke, multiple sclerosis, and brain tumors, documented within The American Psychiatric Association Publishing Textbook of Psychiatry, edited by Laura Weiss Roberts (2019)"
reliability: "Limitations include low sensitivity and limited spatial and temporal resolution, and methods vary widely across studies, which lowers sensitivity and specificity for conditions such as multiple sclerosis"
validity_note: "Key metabolites include N-acetylaspartate (NAA, ~2.0 ppm), a marker of neuronal integrity reduced in several brain disorders; choline (~3.2 ppm), linked to membrane turnover; GABA (~3.0 ppm), the main inhibitory neurotransmitter, requiring J-coupling-based editing methods such as MEGA-PRESS due to overlap with creatine; and glutamate/glutamine, often reported together as Glx since they are hard to separate reliably; reduced GABA and Glx have been reported in major depressive disorder, elevated glutamate with reduced GABA in bipolar disorder, and reduced GABA in schizophrenia and autism"
psychometric_standing: "a non-invasive technique closely related to MRI, using the same magnetic resonance physics but measuring chemical signatures instead of anatomy, free of ionizing radiation; before acquisition, the magnetic field is shimmed to correct inhomogeneity, and water signal is suppressed because water outnumbers metabolites by roughly 10,000:1, documented within The American Psychiatric Association Publishing Textbook of Psychiatry"
edges: []
related: []
gaps: []
---

# Magnetic Resonance Spectroscopy (MRS)

Magnetic Resonance Spectroscopy (MRS), also called in vivo MR spectroscopy, is a non-invasive technique closely related to MRI, using the same magnetic resonance physics but measuring chemical signatures instead of anatomy, free of ionizing radiation, documented within The American Psychiatric Association Publishing Textbook of Psychiatry, edited by Laura Weiss Roberts (2019).

## How It Works and Localization Methods

Both MRI and MRS mainly detect hydrogen protons, but while MRI images water and fat, which are far more abundant, MRS detects smaller metabolite molecules, so its signal is much weaker. Before acquisition, the magnetic field is shimmed to correct inhomogeneity, and water signal is suppressed because water outnumbers metabolites by roughly 10,000:1. Most MRS scans sample a single voxel: Single Voxel Spectroscopy (SVS) gives clean spectra, while Magnetic Resonance Spectroscopic Imaging (MRSI) maps spectra across a region but takes longer and is more prone to artifacts. STEAM and PRESS are the most widely used pulse sequences, with STEAM suiting metabolites with shorter T2 values and lower SAR while PRESS has higher SNR; newer options such as SPECIAL and sLASER use adiabatic pulses and represent the current state of the art for localization.

## Key Metabolites

Each metabolite appears at a characteristic chemical shift (ppm): N-acetylaspartate (NAA, ~2.0 ppm) is a marker of neuronal integrity, with reduced levels appearing in several brain disorders; choline (~3.2 ppm) is linked to membrane turnover, with elevated levels indicating cell proliferation or membrane breakdown; creatine (~3.0 ppm) reflects energy metabolism; GABA (~3.0 ppm), the main inhibitory neurotransmitter, overlaps with creatine and requires J-coupling-based editing methods such as MEGA-PRESS; and glutamate and glutamine (2.2-2.4 ppm) are often reported together as Glx since they are hard to separate reliably. Raw spectra are converted into metabolite concentrations through linear combination modeling, fitting the data to basis sets, using tools such as LCModel, AMARES, Osprey, jMRUI, and TARQUIN.

## Use in Psychiatric and Neurological Research

Reduced GABA and Glx have been reported in major depressive disorder, elevated glutamate with reduced GABA in bipolar disorder, and reduced GABA in schizophrenia and autism. Altered myo-inositol and choline appear in Alzheimer's disease, and altered glutathione in Parkinson's and other basal ganglia disorders, with other neurological applications including epilepsy, stroke, multiple sclerosis, and brain tumors. Limitations include low sensitivity and limited spatial and temporal resolution, and methods vary widely across studies, which lowers sensitivity and specificity for conditions such as multiple sclerosis, so these research findings should be interpreted alongside the primary literature.

## Sources

- Wikipedia contributors. In vivo magnetic resonance spectroscopy (describing the technique's mechanism, localization methods, key metabolites, and psychiatric and neurological research applications in detail). en.wikipedia.org/wiki/In_vivo_magnetic_resonance_spectroscopy.
- Term source in the Atlas book collection: Roberts, L. W. (ed.), The American Psychiatric Association Publishing Textbook of Psychiatry, 2019, p. 2171.
