# Universal Plasmid Maker

## Bioinformatics Coding Challenge Submission

This project implements a modular bioinformatics pipeline to construct a host-compatible plasmid from an unknown organism genome sequence.

---

## Assignment Objective

Given:

1. An unknown organism DNA sequence (Input.Fa)
2. A plasmid design specification file (Design.txt)
3. A marker reference file (markers.tab)

The program performs the following:

- Detects the Origin of Replication (ORI) using GC-skew analysis
- Validates requested plasmid features
- Removes unwanted restriction sites (EcoRI test case)
- Replaces plasmid ORI with detected ORI
- Constructs a biologically clean plasmid
- Outputs the final plasmid in FASTA format (Output.Fa)
- Includes automated testing

---

## Project Structure

434Project/

- main.py
- utils.py
- ori_finder.py
- plasmid_builder.py
- test_plasmid.py
- requirements.txt
- README.md
- pUC19.fa
- Design_pUC19.txt
- markers.tab

---

## Methodology

### 1. ORI Detection

GC-skew analysis is used to approximate the replication origin.
The cumulative GC skew is computed across the genome, and a 500 bp region
around the minimum skew position is extracted as the ORI candidate.

### 2. Feature Validation

Requested design features from Design_pUC19.txt are parsed.
They are validated against entries in markers.tab.
Invalid features are reported but do not terminate execution.

### 3. Backbone Cleaning

The EcoRI restriction site (GAATTC) is removed from the backbone.
This is required for the provided test case.
Removal is verified through automated testing.

### 4. ORI Replacement

The original ORI region is replaced with the detected ORI.
No duplication occurs.
Backbone integrity and plasmid size are preserved.

### 5. Output Generation

The final plasmid is written to Output.Fa.
FASTA formatting standard is followed (70 bp per line).

---

## How to Run

Step 1: Install dependencies

pip install -r requirements.txt

Step 2: Run main program

python main.py

Step 3: Run automated tests

python test_plasmid.py

---

## Test Case Used

Input genome: pUC19.fa  
Design file: Design_pUC19.txt  

Expected outcome:

- EcoRI site removed
- ORI correctly replaced
- Valid plasmid length maintained
- Output written to Output.Fa

---

## Automated Testing

The test_plasmid.py file verifies:

- ORI detection correctness
- EcoRI removal
- Output file generation
- Non-empty final plasmid sequence

All tests must pass before submission.

---

## Assumptions

- ORI length is approximated as 500 bp
- GC-skew minimum approximates replication origin
- markers.tab provides valid feature keys
- EcoRI removal is required for assignment test case

---

## Limitations

- ORI detection is computational approximation
- No promoter/terminator annotation refinement
- No codon-level validation
- Designed for academic bioinformatics evaluation

---

## Output

Final plasmid is written to:

Output.Fa

---

## Author

Balay Bikram Nath  
Bioinformatics Project Submission  
Universal Plasmid Maker
