"""Rerun the PubMed search and check which known papers it finds.

Usage: python3 check_pubmed_search.py [query_file]

Uses the NCBI E-utilities API. Standard library only.
"""

import json
import sys
import time
import urllib.parse
import urllib.request

ESEARCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"

# Papers the search should find (PMID: short label).
KNOWN_PAPERS = {
    "32528156": "Black et al. 2020, ten recommendations for open pathogen genomic analysis",
    "40993121": "Hung et al. 2025, GPS Pipeline",
    "40053686": "Leoni et al. 2025, PathoSeq-QC",
    "40585005": "Brittain et al. 2025, GRAPEVNE",
    "40295532": "Mixao et al. 2025, cluster congruence between pipelines",
    "43104419": "Malaria Journal 2026, workflow management systems for P. falciparum",
    "30894839": "Bogaerts et al. 2019, validation of a WGS workflow for pathogen typing",
    "33656437": "Bogaerts et al. 2021, validation strategy of a WGS workflow for STEC",
    "32790776": "Baker et al. 2020, open data and open analytics",
    "35945154": "Carpi et al. 2022, GPU-accelerated framework, malaria",
    "35893066": "Comparison of pipelines for SARS-CoV-2 strain detection, 2022",
}


def count(term):
    data = urllib.parse.urlencode(
        {"db": "pubmed", "retmode": "json", "retmax": 0, "term": term}
    ).encode()
    result = json.load(urllib.request.urlopen(ESEARCH, data))
    time.sleep(0.4)  # stay under the 3 requests per second limit
    return int(result["esearchresult"]["count"])


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "pubmed_v1_query.txt"
    query = " ".join(open(path).read().split())
    print(f"Total results: {count(query)}")
    found = 0
    for pmid, label in KNOWN_PAPERS.items():
        hit = count(f"{pmid}[pmid] AND ({query})") == 1
        found += hit
        print(f"  {'found ' if hit else 'MISSED'}  {pmid}  {label}")
    print(f"Known papers found: {found}/{len(KNOWN_PAPERS)}")


if __name__ == "__main__":
    main()
