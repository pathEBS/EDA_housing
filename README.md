# Housing Data Analysis Project

This project analyzes housing data using exploratory data analysis (EDA) techniques with Python, pandas, and matplotlib. The analysis is provided in both a standalone script and a Jupyter notebook format with self-evaluation.

## Project Contents

- **housing.csv** - Housing dataset with features like location, property characteristics, and median house values
- **housing.py** - Standalone Python script that performs data analysis and creates visualizations
- **PAIVD26D_KK_Mevlut.ipynb** - Jupyter notebook with detailed analysis, visualizations, and self-evaluation
- **requirements.txt** - Python package dependencies

## Environment Setup

### Option 1: Using Virtual Environment (Recommended)

1. Create a virtual environment:
```powershell
python -m venv .venv
```

2. Activate the virtual environment:
```powershell
.venv\Scripts\Activate.ps1
```

3. Install required packages:
```powershell
python -m pip install -r requirements.txt
```

### Option 2: Using System Python

If you prefer not to use a virtual environment, install packages globally:
```powershell
python -m pip install pandas matplotlib nbformat nbclient
```

## Running the Analysis

### Run the Python Script
```powershell
python housing.py
```

This will:
- Load the housing dataset
- Display the first 10 rows and missing values summary
- Create visualizations (histogram, bar charts)
- Display analysis of house prices by income group and ocean proximity

### Open the Jupyter Notebook
```powershell
jupyter notebook PAIVD26D_KK_Mevlut.ipynb
```

The notebook contains:
- Data loading and exploration
- Statistical analysis with groupby operations
- Visualizations (histograms, bar charts)
- Self-evaluation of the analysis

## Requirements

- Python 3.12+
- pandas (3.0.3+)
- matplotlib (3.11.0+)
- jupyter (for notebook support)
- nbformat, nbclient (for notebook execution)

## Notes

- The analysis focuses on understanding house price distributions across different geographic locations and income groups
- All visualizations open in separate windows during execution
- The notebook includes pre-executed cells with outputs for reference

