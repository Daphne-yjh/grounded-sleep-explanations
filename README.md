# Grounded Sleep Explanations Under Incomplete Evidence

Daphne Yang - Data Science Honors Thesis, 2026-2027

Advisor: Prof. Yuzhe Yang, UCLA Health Intelligence Lab.

## Research question
Does adding recording-coverage and summary-stability evidence reduce unsupported claims in consumer-facing sleep explanations while retaining useful facts?

## Status
Initialized December 10, 2026. This is a proposed study. No participant data or clinical results are included. The synthetic example is fictional and does not run SleepLM.

## Study plan
Reuse a frozen SleepLM checkpoint. Target 20 pilot nights and 120 test nights (60 verified held-out SHHS participants and 60 CFS participants), subject to access and pilot feasibility. Compare basic evidence, coverage only, stability only, and both. Each night has one unmasked and twelve masked views, yielding 6,240 planned reports. Score unsupported claims and useful facts separately from physiological estimation accuracy.

## Repository contents
Dataset manifest, data dictionary, study configuration, data-management plan, a synthetic epoch example, and a Python validation script. Actual restricted manifests remain in approved storage.

## Data access
Request NSRR access and verify original checkpoint split identifiers before experiments. No EDF/XML recordings, clinical annotations, subject/family identifiers, participant-derived reports, or credentials belong in this public repository. CFS is restricted to non-commercial use. Private GitHub storage would not itself authorize uploading restricted data.

## Scope
PSG is the testbed. Wearable transfer, diagnosis, consumer comprehension, clinician preferences, and health outcomes require separate studies. No dataset redistribution permission is granted here.

## Sources
- https://arxiv.org/html/2602.23605v2
- https://github.com/yang-ai-lab/SleepLM
- https://sleepdata.org/datasets/shhs
- https://sleepdata.org/datasets/cfs
