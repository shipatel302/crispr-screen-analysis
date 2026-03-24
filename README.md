# CRISPR Knockout Screen Analysis - Hart et al. (2015)

Analysis of real published CRISPR screen data identifying essential genes in HCT 116 colorectal cancer cells.

## Dataset

**Publication:** Hart T, et al. (2015). High-Resolution CRISPR Screens Reveal Fitness Genes and Genotype-Specific Cancer Liabilities. *Cell* 163(6):1515-26.

**Data Source:** BioGRID ORCS - https://orcs.thebiogrid.org/Screen/16

- **Cell line:** HCT 116 (human colorectal cancer)
- **Genes analyzed:** 17,651
- **Essential genes identified:** 1,960 (BF > 5)
- **Method:** BAGEL (Bayesian Analysis of Gene EssentiaLity)

## Results

### Top 10 Essential Genes

| Gene | Bayes Factor | Function |
|------|--------------|----------|
| WDR43 | 455.8 | Ribosome biogenesis |
| YARS | 449.8 | tRNA aminoacylation |
| KPNB1 | 435.8 | Nuclear import |
| TSR1 | 427.0 | Ribosome maturation |
| EIF6 | 417.8 | Translation initiation |

These genes represent core cellular machinery - translation, ribosome biogenesis, and nuclear transport - confirming biological validity of the screen.

### Visualization

![CRISPR Screen Results](hart2015_analysis.png)

**Figure:** Ranked genes by Bayes Factor. Red points = essential genes (BF > 5). Shows clear separation between essential and non-essential genes.

## Files

- `analyze.py` - Analysis script
- `hart2015_analysis.png` - Visualization
- `essential_genes.csv` - List of 1,960 essential genes with scores

## How to Run
```bash
# Download data
wget -O hart2015_HCT116.csv "https://orcs.thebiogrid.org/uploads/processed/59444efa5b3e3/PMID26627737-mmc3.csv"

# Run analysis
pip install pandas matplotlib
python3 analyze.py
```

## Purpose

Self-directed learning project demonstrating:
- Analysis of real published CRISPR screen data
- Understanding of BAGEL scoring methodology
- Functional genomics workflow applicable to targeted protein degradation research

## Author

Shivani Patel - March 2026

Computational biologist learning functional genomics methods for protein stability regulator identification and therapeutic target discovery.
