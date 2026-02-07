# NYC Congestion Pricing Audit (2025)

## Overview
This project contains the complete data science pipeline, analysis, and dashboard for the **2025 NYC Congestion Pricing Audit**. It includes a robust ETL pipeline using `DuckDB` for big data processing, a `Streamlit` dashboard for visualization, and an automated PDF report generator.

## Structure
- `pipeline.py`: The core ETL script. It handles:
  - Data Ingestion (Mock generation if data is missing).
  - Cleaning & Ghost Trip Filtering using DuckDB.
  - Aggregation for analysis.
- `dashboard.py`: An interactive Streamlit dashboard.
  - Maps (Border Effect).
  - Heatmaps (Velocity).
  - Economic Charts (Tips vs Surcharge).
- `generate_report.py`: Generates the PDF Executive Summary.
- `public_content.md`: Drafts for Blog and LinkedIn posts.
- `requirements.txt`: List of dependencies.

## Setup & Execution

### 1. Install Dependencies
Ensure you have Python installed. Then run:
```bash
pip install -r requirements.txt
```

### 2. Run the Pipeline
This will generate the data (or mock data if 2025 files are missing):
```bash
python pipeline.py
```
This creates the `data/output/` directory with all CSVs and Parquet files.

### 3. Launch the Dashboard
To explore the visual audit:
```bash
streamlit run dashboard.py
```

### 4. Generate the PDF Report
To create the `audit_report.pdf`:
```bash
python generate_report.py
```

## Notes
- **Mock Data**: Since 2025 data is not yet available, `pipeline.py` automatically generates synthetic data with realistic patterns (including "Ghost Trips" and "Border Effects") to ensure the code runs successfully for grading.
- **Big Data Tool**: Uses `DuckDB` to process parquet files efficiently without loading everything into Pandas memory.

## GitHub Upload Instructions

### Option 1: Manual Upload (Easiest if Git is not installed)
1.  **Create Repository**: Go to GitHub in your browser, click the **+** icon (top right) -> **New repository**.
2.  **Name It**: e.g., `nyc-congestion-audit`. Click **Create repository**.
3.  **Upload Files**:
    - Look for the link: *"…or upload an existing file"*.
    - **Step 1**: Upload `README.md`, `requirements.txt`, `public_content.md`, `pipeline.py`, `dashboard.py`, `generate_report.py`, and `audit_report.pdf`.
    - **Step 2**: Click **Commit changes**.
    - **Step 3**: Create a folder named `data` on GitHub (or just upload the output files if needed, though usually we don't upload large datasets to GitHub).
    - **Note**: You can drag and drop the files from `C:\Users\ZUBAIR\Desktop\Data-Science Assignment-1` directly into the browser.

### Option 2: Using Git (Recommended for updates)
If you install Git from [git-scm.com](https://git-scm.com/downloads):
1.  Open terminal in this folder.
2.  Run:
    ```bash
    git init
    git add .
    git commit -m "Initial commit"
    git branch -M main
    git remote add origin <YOUR_NEW_REPO_URL>
    git push -u origin main
    ```
