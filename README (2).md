 Bioinformatics Scripted Analysis Pipeline
Automated sequence statistics calculations and NCBI database query pipeline.
An automated, end-to-end Python-based bioinformatics pipeline designed to download genomic sequence data, compute comprehensive local sequence statistics, perform online homology searches against the NCBI database, and parse raw biological results into structured datasets.

🧬 Pipeline Architecture & Features

This pipeline is modularized into 5 major automated execution stages:

1. Automated Data Retrieval & Decompression
   - Downloads the reference genome sequence of *Saccharomyces cerevisiae* (Yeast) Chromosome I from the NCBI FTP server.
   - Programmatically handles file decompression (`.gz` formats) without requiring external system shell tools.

2. Custom FASTA Parser & Genomic Statistics Engine
   - Uses a stream-based parser to process large sequence files line-by-line under a low memory footprint.
   - Computes sequence-level statistics: Sequence Length (bp), total GC Content (%), and individual base counts (A, T, G, C) calculated case-insensitively.
   - Exports structured results directly to `fasta_analysis_results.csv`.

3. NCBI BLAST Web API Integration
   - Queries the online NCBI Nucleotide database (`nt`) using the `NCBIWWW` protocol.
   - Standardizes sequence alignment configurations (E-value threshold, target size limits, and search algorithm settings) inside a central configuration dictionary.
   - Safely saves raw XML replies (`blast_results_raw.xml`) locally to preserve source authenticity.

4. Structured BLAST XML Parser
   - Extracts key scientific fields from raw alignment XML trees including Accession IDs, full Sequence Definitions, Align Length, Alignment Scores, E-Values, and exact Identity Percentages.
   - Tabulates raw tree data into clean, analysis-ready tables exported to `blast_annotation_table.csv`.

5. Automated Artifact Generation & Reporting
   - Compiles runtime configuration settings into a structured metadata log (`search_parameters.md`) to ensure reproducibility across runs.

---

## 📂 Repository File Structures

| File Name | Format | Description |
| :--- | :--- | :--- |
| `pipeline.py` | Python Script | Executable Python file implementing the complete end-to-end logic. |
| `fasta_analysis_results.csv` | CSV Dataset | Processed genomic sequence length, GC Content, and base composition metrics. |
| `blast_results_raw.xml` | XML Raw Data | Raw unmodified response directly received from NCBI's servers. |
| `blast_annotation_table.csv` | CSV Dataset | Parsed clean data table showcasing the top matches found during the search. |
| `search_parameters.md` | Markdown | Metadata logging parameters utilized for the NCBI BLAST sequence search. |
| `README.md` | Markdown | Extensive portfolio documentation detailing project features and usage instructions. |

---

🚀 Installation & Local Execution

Prerequisites
Make sure you have Python 3.8+ and `pip` installed on your machine.

Setup Instructions
1. Clone this repository to your local system:
   ```bash
   git clone https://github.com/khancod/Bioinformatics-Scripted-Analysis-Pipeline.git
   cd Bioinformatics-Scripted-Analysis-Pipeline
   ```

2. Run the pipeline in a single command:
   ```bash
   python pipeline.py
   ```
   *(Note: If Biopython is not present on your system, the script will automatically install it silently before launching).* 
