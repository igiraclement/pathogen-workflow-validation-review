# Testing and Validation of Bioinformatics Workflows for Pathogen Genomic Surveillance: A Scoping Review of Reproducibility Evidence

Draft protocol. Converted from the shared Word version (the one with review comments, November 2026). The text below is unchanged apart from formatting. The review comments are listed as open items at the end.

## 1. Background

Bioinformatics workflows are increasingly used in pathogen genomic surveillance. However, the approaches used to test, validate, and assess their reproducibility may vary considerably.

Understanding current practices and identifying gaps could help improve the reliability, transparency, and reproducibility of pathogen genomic analysis.

## 2. Review objective

To map existing approaches for testing and validating bioinformatics workflows used in pathogen genomic surveillance, and examine the evidence reported regarding their reproducibility.

## 3. Main research question

How are bioinformatics workflows for pathogen genomic surveillance tested and validated, and what evidence is reported regarding their reproducibility?

## 4. Secondary questions

- What testing approaches are used for workflow components and complete pipelines?
- How is the accuracy and reliability of workflow outputs evaluated?
- How is computational reproducibility assessed?
- What roles do workflow managers, containers, software versions, and reference datasets play?
- What gaps exist in current practices?

## 5. Review scope

The review will be workflow-system agnostic.

Potential workflow systems include Nextflow, Snakemake, WDL/Cromwell, Galaxy, CWL, and other relevant approaches.

The focus will be pathogen genomic surveillance and related pathogen genomic analysis.

## 6. Definitions and eligibility criteria

To be developed and agreed upon by the team:

- Testing
- Validation
- Reproducibility
- Repeatability
- Portability

We will also decide whether to include grey literature, software documentation, GitHub repositories, preprints, and technical reports.

## 7. Literature search strategy

Databases, search terms, and search strategies are still to be defined.

A first PubMed draft is in [`../search/pubmed_v1.md`](../search/pubmed_v1.md).

## 8. Study selection and data extraction

Screening criteria and a data extraction form will be developed and piloted before the full review.

A first draft of the extraction form is in [`../extraction/`](../extraction/).

## 9. Evidence synthesis

We will map the identified testing and validation approaches, reproducibility evidence, and knowledge gaps.

## 10. Timeline

- November: Protocol and search strategy.
- December: Refinement and light work.
- January: Screening.
- April: First manuscript draft.

## 11. Open decisions

- Is a scoping review the most appropriate approach?
- What exactly qualifies as testing and validation?
- How should reproducibility be defined?
- Which workflow types and pathogens should be included?
- Should grey literature be included?
- Which databases should we search?

## Key references

- Black et al. (2020). Ten recommendations for supporting open pathogen genomic analysis in public health. Nature Medicine. Particularly relevant to reproducibility, validation, version control, containers, and pathogen genomic surveillance.
- Roy et al. (2018). Standards and Guidelines for Validating Next-Generation Sequencing Bioinformatics Pipelines. Useful for understanding pipeline validation, although its focus is clinical genomics rather than pathogen surveillance.
- Duncavage et al. (2023). Recommendations for the Use of in Silico Approaches for Next-Generation Sequencing Bioinformatic Pipeline Validation. Useful for understanding simulated datasets and computational approaches to pipeline validation.

The longer reference list is still in the shared Word document. It will be added here once it has been trimmed to a seed set and each entry has been checked.

## Open items from the review comments

| Section | Comment |
|---|---|
| Title | The title says "reproducibility evidence" but the objective also covers testing and validation. Which is the core concept? Make the title match. |
| 5. Review scope | "Related pathogen genomic analysis" is too open. Define pathogen types, data types (WGS, amplicon, metagenomic) and what counts as a workflow. |
| 6. Definitions | Ground each definition in a cited source, because these terms are used differently across fields. |
| 6. Eligibility | Write eligibility as Population, Concept, Context, and add date range, language and publication types. |
| 6. Grey literature | Decide before searching. In Nextflow/nf-core, much of the testing evidence is in GitHub repositories and CI, so excluding them would drop a lot. |
| 7. Search strategy | List databases now (PubMed, Scopus or Web of Science, plus bioRxiv/medRxiv) and agree on two reviewers for screening. |
| 10. Timeline | February and March are empty, and there is no data charting step. |
| 11. Approach | A scoping review fits, since we are mapping mixed practices. Confirm the framework (Arksey and O'Malley / JBI, PRISMA-ScR). |
| References | Many references are duplicated (e.g. Girgis 2022, Mayor 2022, BEAST 2.5) and some lack authors, year or DOI. Trim to a small seed set and verify each entry. |
| References | How will this review differ from the 2026 Malaria Journal paper on workflow management systems for P. falciparum surveillance? Say so in the protocol. |
| General | Agree roles and authorship, so that contribution decides the order. |
