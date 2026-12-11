# Data management plan

## Public materials
This repository contains code, schemas, study configuration, source links, and explicitly synthetic examples. It contains no participant data.

## Restricted storage
Source EDF/XML files, expert annotations, subject/family linkage, split manifests, predictions, generated reports, and audits remain in lab-approved storage. Confirm the authorized storage location and any DeltaAI transfer route before moving data. Use separate raw, derived, manifests, runs, and audit directories; keep raw files immutable. No participant records belong in this public checkout or its issues, logs, and notebook outputs.

## Provenance
Record dataset release, checksum, acquisition date, permission, code commit, model hash, preprocessing version, split identifier, mask seed, prompt version, and decoding settings. Keep participant linkage and source checksums restricted. Distinguish original missingness from experimental masking.

## Access and retention
Obtain NSRR access and verify authorized users. Do not share credentials. Follow dataset agreements and institutional backup and retention requirements. Exact storage and retention details remain to be confirmed with the advisor; approval is not claimed. CFS permits non-commercial use only.

## Release review
Review every tracked file and diff before publication. Only documentation, code, schema files, synthetic fixtures, and cleared aggregates may be released. De-identification and private GitHub storage do not independently grant redistribution permission. Git ignore rules are a guardrail, not a disclosure guarantee.

## Sources
https://sleepdata.org/datasets/shhs
https://sleepdata.org/datasets/cfs
https://github.com/yang-ai-lab/SleepLM
