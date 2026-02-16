# Universal Plasmid Maker

A research-grade bioinformatics pipeline for computational plasmid analysis and universal backbone construction.

This project analyzes a reference plasmid (pUC19), detects its Origin of Replication (ORI) using GC-skew analysis, validates requested genetic features against a marker database, removes unwanted restriction sites, and constructs a clean universal plasmid backbone. The final plasmid is exported in FASTA format.

------------------------------------------------------------

PROJECT PURPOSE

This project simulates real-world plasmid engineering logic in a reproducible computational workflow. It demonstrates sequence analysis, molecular feature validation, restriction site cleanup, and plasmid backbone redesign using Python.

The pipeline is structured to resemble how plasmid modification might be approached computationally in a synthetic biology or cloning context.

------------------------------------------------------------

PIPELINE WORKFLOW

1. FASTA sequence loading (Biopython)
2. GC-skew based ORI detection
3. Feature validation against marker database
4. Restriction site removal (EcoRI example)
5. Clean plasmid reconstruction
6. FASTA output generation
7. Automated test validation

------------------------------------------------------------

PROJECT STRUCTURE

Universal-Plasmid-Maker/

- main.py  
  Main controller for entire plasmid construction pipeline.

- utils.py  
  Handles file reading (FASTA, marker database, design file).

- ori_finder.py  
  Implements cumulative GC-skew algorithm to approximate ORI.

- plasmid_builder.py  
  Contains plasmid modification and construction logic.

- test_plasmid.py  
  Automated tests to validate core functionality.

- pUC19.fa  
  Reference plasmid sequence.

- markers.tab  
  Restriction enzyme and marker database.

- Design_pUC19.txt  
  Requested feature list.

- Output.Fa  
  Generated final plasmid output.

- requirements.txt  
  Python dependency list.

- README.md  
  Project documentation.

------------------------------------------------------------

INSTALLATION

Python 3.10 or higher required.

Install dependency:

pip install -r requirements.txt

Required package:

biopython

------------------------------------------------------------

HOW TO RUN

If using Anaconda:

conda activate plasmid_env

Run main pipeline:

python main.py

Run automated tests:

python test_plasmid.py

------------------------------------------------------------

ALGORITHM DETAILS

ORI DETECTION

The ORI is approximated using cumulative GC-skew analysis:

GC-skew = (G - C) / (G + C)

The minimum cumulative skew position is used as an approximate origin. A fixed window (500 bp) is extracted around this position.

FEATURE VALIDATION

Requested design features are read from Design_pUC19.txt and compared against keys parsed from markers.tab. Matching features are classified as valid; unmatched features are reported.

RESTRICTION SITE CLEANUP

EcoRI (GAATTC) sites are removed from the plasmid sequence if present. This step simulates restriction site cleaning in backbone engineering.

PLASMID RECONSTRUCTION

The detected ORI replaces the original ORI region to create a standardized backbone. The final sequence is written in FASTA format with 70 bp line wrapping.

------------------------------------------------------------

EXAMPLE OUTPUT

--- UNIVERSAL PLASMID MAKER ---

Genome length: 2686

Detected ORI position: 958  
ORI length: 500  

Constructing Clean Universal Plasmid  
EcoRI sites removed: 1  
Final plasmid length: 2680  

Output written to Output.Fa

------------------------------------------------------------

SCIENTIFIC NOTES

- GC-skew ORI detection is an approximation method.
- Restriction site removal is purely sequence-based.
- Marker validation is name-based and does not confirm genomic coordinates.
- This is a computational simulation of plasmid engineering logic.

------------------------------------------------------------

AUTHOR

Balay Bikram Nath

------------------------------------------------------------

LICENSE

This project is intended for academic and educational use.
