# LLM-Assisted Screening of Healthcare AI Literature

## Overview

This repository provides the Python implementation of an LLM-assisted
literature screening approach developed to identify healthcare artificial
intelligence (HAI) research relevant to selected diseases in the Global
Burden of Disease (GBD) Study.

The complete screening prompts, disease-specific operational definitions,
eligibility criteria, and model configurations are provided to facilitate
methodological transparency and reproducibility.

## Methodological Note: GBD-Informed Disease Definitions

Although the GBD Study provides standardised definitions for disease
burden estimation and cause-of-death attribution, defining the scope of
research relevant to a particular disease is inherently less clear-cut
and involves a degree of judgement.

For example, although deaths attributable to gestational diabetes mellitus
(GDM) are not generally classified as diabetes mellitus deaths in the GBD
cause hierarchy, research on GDM was considered relevant to diabetes
mellitus given their clinical relationship and the substantially increased
risk of subsequent type 2 diabetes among individuals with GDM.

Accordingly, the disease-specific descriptions used in this screening
framework are **GBD-informed operational definitions**, rather than
strict reproductions of GBD case definitions or cause-of-death coding rules.

Consistent with this broader conceptual framework, the screening prompt
explicitly encompasses:

> the disease itself, its preclinical states, complications, diagnosis,
> prognosis, or management

This approach was intended to capture clinically relevant research across
the disease continuum, rather than impose the mutually exclusive
classification used for underlying cause-of-death attribution.

Consequently, a publication may be relevant to more than one disease
category.

These operational definitions should not be interpreted as modifications
to the original GBD disease classification or burden estimates.

## Screening Criteria

A publication was classified as eligible when both conditions were met:

1. The publication applied artificial intelligence (AI), machine
   learning (ML), or large language model (LLM) methods.
2. The research addressed the target disease or its clinically relevant
   preclinical states, complications, diagnosis, prognosis, or management.

Studies using only conventional statistical methods, as well as protocols,
reviews, or commentaries without original AI applications, were excluded.

The complete screening instructions are provided in the Python script.

## Model Configuration

| Parameter | Setting |
|---|---|
| Model | Qwen-Plus |
| API model identifier | `qwen-plus` |
| API provider | Alibaba Cloud DashScope |
| Temperature | 0.1 |
| Input | Publication title and abstract |
| System prompt | GBD-informed disease-specific screening instructions |
| Expected response | `yes` or `no` |

## Input Data

The input CSV file should contain the following columns:

| Column | Description |
|---|---|
| `Key` | Record identifier |
| `title` | Publication title |
| `abstract` | Publication abstract |
| `std_name` | Standardised target disease name |

## Installation

Install the required Python packages:

```bash
pip install pandas dashscope tqdm
```

Set your DashScope API key as an environment variable:

```bash
export DASHSCOPE_API_KEY="your_api_key"
```

## Usage

Specify the input and output CSV file paths in the Python script.

Run the screening script:

```bash
python screening.py
```

## Output

The screening results are stored in an additional column:

`is_ai_application`

- `Yes`: Classified as meeting the screening criteria.
- `No`: Classified as not meeting the screening criteria.

In the original implementation, missing titles and abstracts, API
exceptions, empty responses, and unexpected model outputs are also
assigned `No`.

A separate summary file containing record identifiers, disease names,
publication titles, and screening results is generated.

## Human Oversight and Validation

The assessment of disease-specific research relevance involves a degree
of interpretative judgement.

Human oversight, adjudication, and validation procedures are described
in the accompanying manuscript and Supplementary Appendix.

Validation against human reference assessments evaluates the consistency
of the screening process with the operational eligibility criteria,
rather than establishing that these criteria are entirely free of
subjective judgement.

## Data Availability

The screening code and prompts are provided to facilitate methodological
transparency and reproducibility.

Original bibliographic records are not distributed through this
repository because their redistribution may be subject to database
licensing and copyright restrictions.

## Citation

The associated manuscript citation will be added upon publication.
