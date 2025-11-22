# Q3: Sorting Algorithms Package

## Overview
A Python package implementing various sorting algorithms with a unified interface, comprehensive testing, and input/output handling.

## File Structure
```
Q3/
└── Sorting_Package/
    ├── src/
    │   ├── __init__.py
    │   ├── base.py              # Abstract base class for sorting
    │   ├── bubble_sort.py       # Bubble sort implementation
    │   ├── selection_sort.py    # Selection sort implementation
    │   ├── quick_sort.py        # Quick sort implementation
    │   ├── merge_sort.py        # Merge sort implementation
    │   ├── sorter.py            # Algorithm dispatcher class
    │   └── main.py              # Main execution script
    ├── test/
    │   ├── __init__.py
    │   └── test_algorithms.py   # Unit tests for all algorithms
    ├── reports/                 # Reports directory
    └── input.txt                # Input file for sorting
```

## Features
- **4 Sorting Algorithms**: Bubble Sort, Selection Sort, Quick Sort, Merge Sort
- **Abstract Base Class**: All algorithms inherit from `SortingAlgorithm`
- **Parameterized Sorting**: Algorithm selection, ascending/descending order
- **Input Validation**: Integer-only, size limits (< 200,000), INT32 range
- **Comprehensive Testing**: Unit tests for correctness
- **Git Versioned**: 10 git tags tracking development milestones

## How to Run

### Run the Main Program
```cmd
cd Sorting_Package
python -m src.main
```

### Redirect Output to File
```cmd
cd Sorting_Package
python -m src.main > output.txt
```

### Run Tests
```cmd
cd Sorting_Package
python -m pytest test/test_algorithms.py -v
```

## Input File Format (`input.txt`)
```
<algorithm_name>
<ascending|descending>
<size>
<space-separated integers>
```

**Example:**
```
quick
ascending
5
5 1 4 2 3
```

**Supported Algorithms:**
- `bubble` - Bubble Sort
- `selection` - Selection Sort
- `quick` - Quick Sort
- `merge` - Merge Sort

## Requirements
- Python 3.x
- pytest (for testing)

## Git Tags
The project uses git tags to mark development milestones:
- v0.1-project-setup
- v0.2-base-class
- v0.3-bubble-sort
- v0.4-selection-sort
- v0.5-quick-sort
- v0.6-merge-sort
- v0.7-sorter-class
- v0.8-main
- v0.9-tests
- v1.0-final-release

View tags: `git tag`
View commit history: `git log --oneline --decorate`
