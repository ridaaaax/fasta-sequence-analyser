# FASTA Sequence Analyzer

A beginner-friendly Python program for reading and analyzing DNA sequences stored in FASTA format.

This project was created to practice Python programming while working with a common biological sequence format.

## Features

The analyzer can:

- Read DNA sequences from a FASTA file
- Handle sequences split across multiple lines
- Store sequence IDs and sequences using a Python dictionary
- Validate DNA sequences using the bases A, T, G, and C
- Calculate sequence length
- Count individual nucleotides (A, G, T, C)
- Calculate GC content
- Calculate the average GC content of valid sequences
- Identify the longest valid sequence
- Detect and skip invalid DNA sequences

## Input Format

The program reads sequences from `sequence.fasta`.

Example:

```text
>gene_A
ATGCGATACGATCGATCGATCG
>gene_B
GGCTAACCGGTTACCGGTTA
>gene_C
ATATGCGCGTAA
```

FASTA files contain a sequence identifier beginning with `>` followed by the biological sequence.

## What the Program Does

For each valid DNA sequence, the program reports:

- Sequence length
- Number of A bases
- Number of G bases
- Number of T bases
- Number of C bases
- GC content

It also calculates:

- Average GC content across valid sequences
- Longest valid sequence

Sequences containing characters other than A, T, G, or C are reported as invalid and skipped.

## GC Content

GC content is the percentage of bases in a DNA sequence that are either guanine (G) or cytosine (C).

It is calculated as:

```text
(G + C) / sequence length × 100
```

## Project Structure

```text
fasta-sequence-analyser/
│
├── main.py
├── sequence.fasta
└── README.md
```

## Requirements

- Python 3
- No external Python packages are required.

## How to Run

Run the program from the project directory:

```bash
python main.py
```

## What I Learned

Through this project, I practiced:

- Python functions
- For loops
- Conditional statements
- Dictionaries
- String methods
- File handling
- Input validation
- Working with FASTA sequence data
- Basic Git and GitHub workflow

## Future Improvements

Possible future improvements include:

- Command-line arguments for selecting FASTA files
- Motif and pattern searching
- DNA-to-protein translation
- Unit testing with pytest
- Support for larger biological datasets

## Author

Rida Naaz