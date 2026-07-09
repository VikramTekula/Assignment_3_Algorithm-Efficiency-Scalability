# Algorithm Efficiency and Scalability

## Overview

This project evaluates the efficiency and scalability of Randomized Quicksort and Hashing with Chaining.

## Files

randomized_quicksort_analysis.py

Contains:
- Randomized Quicksort
- Deterministic Quicksort
- Runtime comparison
- Performance visualization


hashing_with_chaining.py

Contains:
- Hash table implementation
- Insert
- Search
- Delete
- Load factor calculation


## Running the Project

Install dependencies:

pip install -r requirements.txt


Run Quicksort analysis:

python randomized_quicksort_analysis.py


Run Hash Table implementation:

python hashing_with_chaining.py


## Findings

Randomized Quicksort achieves average O(n log n) complexity because random pivot selection reduces the probability of consistently unbalanced partitions.

Deterministic Quicksort performs poorly on already sorted or reverse sorted data because selecting the first element as pivot creates highly unbalanced partitions.

Hash tables with chaining provide expected O(1) insertion, deletion, and search performance when the load factor remains low.
