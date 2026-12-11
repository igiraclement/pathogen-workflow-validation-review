# PubMed search strategy, draft v1

Drafted 2026-12-04 and rerun on 2026-12-11 with the PubMed API (E-utilities). No date, language or publication-type limits yet, because the team hasn't agreed them.

- Query: [`pubmed_v1_query.txt`](pubmed_v1_query.txt). Paste it into PubMed Advanced Search.
- Check: `python3 check_pubmed_search.py` prints the total and which known papers are found.

## Structure

Three groups of terms, joined with AND:

1. **Workflow:** bioinformatics pipelines and workflows, and workflow managers (Nextflow, nf-core, Snakemake, Galaxy, CWL, WDL/Cromwell).
2. **Testing, validation and reproducibility:** validation, reproducibility, benchmarking, CI and unit tests, test data, containers and Conda, version control, provenance, concordance between pipelines, proficiency testing, truth sets, in silico data, accreditation (ISO 15189/17025).
3. **Pathogen genomic surveillance:** a surveillance or epidemiology context, AND sequencing or genomics, AND a pathogen (bacteria, viruses, parasites, malaria, SARS-CoV-2, TB, AMR, foodborne).

"Workflow" terms use PubMed proximity search, for example `"bioinformatics pipeline"[tiab:~3]`, so they match phrases such as "bioinformatics analysis pipeline" but not "drug development pipeline".

## Results

| | Results |
|---|---|
| Workflow group | 64,367 |
| Testing group | 4,283,229 |
| Pathogen surveillance group | 99,823 |
| **All three combined** | **665 on 2026-12-04, 671 on 2026-12-11** |

**Known papers it should find (9 of 11 caught):**

| Paper | PMID | Caught |
|---|---|---|
| Black et al. 2020, Ten recommendations for open pathogen genomic analysis | 32528156 | yes |
| Hung et al. 2025, GPS Pipeline | 40993121 | yes |
| PathoSeq-QC 2025 | 40053686 | yes |
| Brittain et al. 2025, GRAPEVNE | 40585005 | yes |
| Mixão et al. 2025, cluster congruence between pipelines (foodborne) | 40295532 | yes |
| Malaria Journal 2026, workflow management systems for P. falciparum | 43104419 | yes |
| Bogaerts et al. 2019, validation of a WGS workflow for pathogen typing | 30894839 | yes |
| Bogaerts et al. 2021, validation strategy of a WGS workflow for STEC | 33656437 | yes |
| Baker et al. 2020, "No more business as usual" (open data and open analytics) | 32790776 | yes |
| Carpi et al. 2022, GPU-accelerated framework, malaria | 35945154 | **no**: abstract uses "compute framework" and "standard pipelines" |
| Comparison of pipelines for detecting SARS-CoV-2 strains (2022) | 35893066 | **no**: no surveillance or epidemiology wording |

Out of scope and not caught, as intended: Roy et al. 2018 and Duncavage et al. 2023 (clinical NGS validation), Kanwal et al. 2017 (provenance case study), Langer et al. 2025 (nf-core in general). If the team wants clinical validation standards as background, we can add them by hand.

**How many results are relevant:** in a random sample of 40, about 15 to 18 titles look relevant (new pipelines with an evaluation, pipeline comparisons, proficiency testing, benchmarking). Most of the rest are comparative genomics or drug and vaccine studies that mention a pipeline. This is normal for a scoping review search, and screening removes them.

## Open questions for the team

Clement's initial preference (2026-12-04): keep the surveillance focus and search from database inception. To be agreed with the team.

1. Should the surveillance context be required? Without it, the search finds pipeline comparisons such as PMID 35893066, but the total rises to about 2,600 and more of the results are off-topic.
2. Do we want a start year? Most relevant work is after about 2012, when WGS was first used in public health.
3. Which pathogens count? The current list is broad.
4. Is clinical diagnostic validation (e.g. metagenomic NGS assays) in scope? This search currently includes some of it.
5. GitHub and workflow registries (nf-core, WorkflowHub, the Snakemake catalog) need a separate method, because PubMed doesn't index them.
