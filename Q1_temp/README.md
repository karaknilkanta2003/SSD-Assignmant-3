# Code Similarity Analysis - VidyaVichar Project

## Overview

This project performs comprehensive code similarity analysis across multiple independent implementations of the VidyaVichar MERN-stack application. The analysis employs multiple techniques ranging from syntactic (textual) comparison to semantic (meaning-based) similarity analysis.

## File Structure

```
Q1/
├── similarity_analysis.ipynb   # Main Jupyter notebook with documented code
├── preprocessing.py            # Code preprocessing module
├── summarization.py            # Project statistics module
├── similarity_textual.py       # Textual similarity analysis
├── similarity_structural.py    # Structural similarity analysis
├── similarity_semantic.py      # Semantic similarity analysis
├── run_analysis.py             # Script to run complete analysis
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── projects/                   # Cloned repositories (17 teams)
│   ├── Team_03/
│   ├── Team_05/
│   ├── Team_06/
│   └── ... (other teams)
└── results/                    # Analysis results and outputs
    ├── preprocessing_summary.csv
    ├── preprocessing_summary.json
    ├── textual_similarity_matrix.csv
    ├── structural_similarity_matrix.csv
    ├── semantic_similarity_matrix.csv
    ├── combined_similarity_matrix.csv
    ├── average_similarity.csv
    ├── similarity_pairs.csv
    ├── similarity_statistics.csv
    ├── *.png                   # Visualization plots
    └── report.pdf              # Final analytical report
```

## Requirements

### System Requirements
- Python 3.8 or higher
- At least 5GB free disk space
- 8GB RAM recommended (for semantic analysis)
- Jupyter Notebook or Jupyter Lab

### Python Dependencies

All required packages are listed in `requirements.txt`:
- `pandas` - Data manipulation and analysis
- `numpy` - Numerical computing
- `matplotlib` - Plotting and visualization
- `seaborn` - Statistical data visualization
- `scikit-learn` - Machine learning utilities (TF-IDF, cosine similarity)
- `networkx` - Network graph creation
- `sentence-transformers` - Semantic embeddings
- `torch` - PyTorch for semantic models
- `jupyter` - Jupyter notebook support
- `tqdm` - Progress bars

## How to Run from Scratch

### Step 1: Set Up Python Environment

Create and activate a virtual environment (recommended):

**Windows:**
```cmd
python -m venv .venv
.venv\Scripts\activate
```

**Linux/Mac:**
```bash
python -m venv .venv
source .venv/bin/activate
```

### Step 2: Install Dependencies

```cmd
pip install -r requirements.txt
```

### Step 3: Run the Analysis

**Option A: Using Jupyter Notebook (Recommended)**

```cmd
jupyter notebook similarity_analysis.ipynb
```

Then execute all cells sequentially (Cell → Run All).

**Option B: Using Python Script**

```cmd
python run_analysis.py
```

This will:

This will:
1. Load all project directories from `projects/` folder
2. Preprocess and normalize the code
3. Compute textual, structural, and semantic similarities
4. Generate similarity matrices and visualizations
5. Save all results to `results/` folder

**Estimated runtime:** 30-60 minutes (depending on hardware)

### Step 4: View Results

All outputs will be saved in the `results/` directory:
- **CSV files**: Similarity matrices and statistics
- **JSON files**: Preprocessing summaries
- **PNG files**: Heatmaps, network graphs, and plots
- **report.pdf**: Final analytical report

## Analysis Methodology

## Analysis Methodology

### Part A: Preprocessing & Data Understanding

1. **Comment Removal**: Strips JavaScript/CSS comments
2. **Normalization**: Standardizes indentation and spacing
3. **File Identification**: Identifies comparable file types (.js, .jsx, .json, .css)
4. **Summarization**: Counts LOC, files, React components, Express routes, Mongoose models

### Part B: Similarity Computation

#### 1. Textual Similarity (30% weight)
- **difflib.SequenceMatcher**: Character-level matching
- **Levenshtein Distance**: Edit distance calculation
- **TF-IDF + Cosine Similarity**: Token frequency analysis

#### 2. Structural Similarity (40% weight)
- **AST Comparison**: Function signatures, imports
- **Route Matching**: Express API endpoint comparison
- **Schema Analysis**: Mongoose model structure
- **Component Analysis**: React component extraction

#### 3. Semantic Similarity (30% weight)
- **Code Embeddings**: Using SentenceTransformers (all-MiniLM-L6-v2)
- **Cosine Similarity**: Comparing embedding vectors
- **Chunking Strategy**: Handles large codebases efficiently

### Part C: Visualization

1. **Heatmaps**: Visual representation of similarity matrices
2. **Network Graphs**: Clustering of similar projects (threshold-based)
3. **Bar Charts**: Average similarity per project
4. **Distribution Plots**: Statistical distribution of similarity scores

## Deliverables

1. **similarity_analysis.ipynb**: Fully documented Jupyter notebook with all analysis code
2. **results/**: Folder containing:
   - Preprocessing summaries (CSV/JSON)
   - Similarity matrices (CSV)
   - Visualizations (PNG)
   - Statistical summaries (CSV)
3. **report.pdf**: Comprehensive analytical write-up with findings and conclusions
4. **README.md**: This documentation file

## Assumptions and Limitations

### Assumptions:
1. All repositories follow standard MERN stack conventions
2. Code is written in JavaScript/TypeScript (ES6+)
3. Projects use standard file extensions (.js, .jsx, .json, .css)
4. Projects are already cloned in the `projects/` directory

### Limitations:
1. **Binary Files**: Images, fonts, and compiled files are excluded
2. **External Dependencies**: node_modules are not analyzed
3. **Code Quality**: Analysis measures similarity, not code quality
4. **Semantic Analysis**: Requires significant computational resources

## Troubleshooting

### Issue: ImportError for sentence-transformers
**Solution**: Install using `pip install sentence-transformers torch` or the analysis will use fallback TF-IDF method

### Issue: Out of memory during semantic analysis
**Solution**: Restart kernel and ensure other applications are closed to free memory

### Issue: Jupyter kernel dies
**Solution**: Restart kernel and run cells incrementally, or use the Python script instead

### Issue: Missing projects/ folder
**Solution**: Ensure the `projects/` folder contains team directories with their code

## Notes

- The analysis has been completed on 17 team projects
- Results are already available in the `results/` folder
- The report.pdf contains detailed findings and conclusions
- Rerunning the analysis will overwrite existing results

---

**Assignment**: Q1 - Code Similarity Analysis  
**Course**: Software Systems Development  
**Date**: November 2025
