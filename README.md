# INFO 5100 — Lab 8: Data Visualization using Python Libraries

Data visualization of the **Breast Cancer Wisconsin (Diagnostic)** dataset using **Pandas**,
**Matplotlib** and **Seaborn**.

**Dataset source:** UC Irvine Machine Learning Repository —
<https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic>

---

## Repository contents

| Path | Description |
|------|-------------|
| `Lab8_DataVisualization.ipynb` | Main Jupyter notebook with all analysis and 7 visualizations |
| `generate_charts.py` | Standalone script that regenerates every chart as a PNG |
| `download_data.py` | Rebuilds `data/breast_cancer.csv` from the UCI dataset |
| `data/breast_cancer.csv` | The dataset (569 samples, 30 features, 2 classes) |
| `charts/` | Exported chart images (PNG) |
| `requirements.txt` | Python package dependencies |

---

## Dataset

Features are computed from digitised images of a fine needle aspirate (FNA) of a breast mass. Each
image contains several cell nuclei, and ten characteristics of each nucleus are measured:

`radius`, `texture`, `perimeter`, `area`, `smoothness`, `compactness`, `concavity`,
`concave points`, `symmetry`, `fractal dimension`

For each characteristic the dataset records three statistics across the nuclei in the image — the
**mean**, the **standard error**, and the **"worst"** value (average of the three largest). That
gives 10 × 3 = **30 numeric features** across **569 samples**.

| Column pattern | Count | Example |
|----------------|-------|---------|
| `mean_*` | 10 | `mean_radius`, `mean_concave_points` |
| `*_error` | 10 | `radius_error`, `texture_error` |
| `worst_*` | 10 | `worst_area`, `worst_concave_points` |
| `diagnosis` | 1 | Benign or Malignant |

No missing values. Classes are **imbalanced**: 357 benign (62.7%) / 212 malignant (37.3%).

---

## Setup

```bash
# 1. Create and activate the virtual environment
conda create --name info5100 python=3.11
conda activate info5100

# 2. Install the required packages
pip install pandas matplotlib seaborn jupyter scikit-learn

# 3. Launch the notebook
jupyter notebook Lab8_DataVisualization.ipynb
```

To regenerate every chart image without opening Jupyter:

```bash
python generate_charts.py
```

To rebuild the CSV from the original UCI source:

```bash
python download_data.py
```

---

## Visualizations

Seven charts were produced — three with Matplotlib and four with Seaborn. Each is exported as a PNG
in the `charts/` folder and embedded below.

| # | Chart | Library | Type | File |
|---|-------|---------|------|------|
| 1 | [Mean cell-shape features](#1-grouped-bar-chart--matplotlib) | Matplotlib | Grouped bar | `01_matplotlib_bar_shape_features.png` |
| 2 | [Mean radius distribution](#2-histogram--matplotlib) | Matplotlib | Histogram | `02_matplotlib_histogram_mean_radius.png` |
| 3 | [Radius vs concave points](#3-scatter-plot--matplotlib) | Matplotlib | Scatter | `03_matplotlib_scatter_radius_concave_points.png` |
| 4 | [Worst area spread](#4-box-plot--seaborn) | Seaborn | Box + strip | `04_seaborn_boxplot_worst_area.png` |
| 5 | [Mean texture density](#5-violin-plot--seaborn) | Seaborn | Violin | `05_seaborn_violin_mean_texture.png` |
| 6 | [Feature correlations](#6-correlation-heatmap--seaborn) | Seaborn | Heatmap | `06_seaborn_heatmap_correlation.png` |
| 7 | [Pairwise relationships](#7-pair-plot--seaborn) | Seaborn | Pair plot | `07_seaborn_pairplot.png` |

---

### 1. Grouped Bar Chart — Matplotlib
Mean cell-shape features compared across the two diagnoses.

<img width="1369" height="808" alt="01_matplotlib_bar_shape_features" src="https://github.com/user-attachments/assets/e9f30525-33d9-4676-8f9d-9457f57bca0a" />


Concavity and concave points show the largest gap — malignant nuclei average more than three times
the benign value for concave points (0.088 vs 0.026). The striking result is the last pair:
**fractal dimension is effectively identical between the groups** (0.0627 vs 0.0629). It looks like a
legitimate feature in a table of means but carries almost no diagnostic signal.

### 2. Histogram — Matplotlib
Distribution of mean nucleus radius, with both classes overlaid.

<img width="1216" height="772" alt="02_matplotlib_histogram_mean_radius" src="https://github.com/user-attachments/assets/38c85e4e-39c6-4d1c-8c43-bab5a5d5c296" />


Benign samples peak tightly around 12 while malignant samples centre near 17 and spread further
right. The two **overlap between roughly 13 and 17**, where a sample of either class is plausible —
the clinically important part of the chart.

### 3. Scatter Plot — Matplotlib
Mean radius plotted against mean concave points.

<img width="1253" height="830" alt="03_matplotlib_scatter_radius_concave_points" src="https://github.com/user-attachments/assets/00d8cfbb-fe37-452b-86a5-e19a3bb4da99" />


Adding a second feature resolves most of the histogram's ambiguity. A radius of 15 was genuinely
ambiguous alone; combined with concave points below 0.04 it sits firmly benign, above 0.08 firmly
malignant. Pairing a *size* measure with a *shape* measure is what does the work.

### 4. Box Plot — Seaborn
Quartile spread of worst nucleus area, with raw observations overlaid.

<img width="1187" height="772" alt="04_seaborn_boxplot_worst_area" src="https://github.com/user-attachments/assets/95e9bc9f-2041-4f5e-8dcd-9a011700a713" />


The malignant median sits far above the benign one (means of ~1422 vs ~559) and the malignant box is
much taller — malignant cases vary far more among themselves. The benign group is tightly packed with
a cluster of high outliers above its whisker.

### 5. Violin Plot — Seaborn
Density shape of mean texture per diagnosis.

<img width="1158" height="772" alt="05_seaborn_violin_mean_texture" src="https://github.com/user-attachments/assets/15cef598-5c3f-4c91-90b3-c2db944ad684" />


A useful counterexample. The means differ (21.6 vs 17.9), which a table would present as meaningful,
but the violins overlap across most of their range — texture alone separates the classes poorly.

### 6. Correlation Heatmap — Seaborn
Pearson correlation across the ten `mean_` features.

<img width="1481" height="1219" alt="06_seaborn_heatmap_correlation" src="https://github.com/user-attachments/assets/8df08090-f4ec-4c92-98c1-6c0c32895e27" />


A deep red block appears top-left: **radius, perimeter and area correlate at r = 0.99**, with radius
vs perimeter at 0.998. This is geometry, not coincidence — all three measure the size of a roughly
circular nucleus, making them effectively duplicate columns.

### 7. Pair Plot — Seaborn
Scatter plots for every pair of the five most discriminative features.

<img width="1684" height="1532" alt="07_seaborn_pairplot" src="https://github.com/user-attachments/assets/6d61ddb4-3ec9-4089-aba9-64b4cc3f0749" />


Every diagonal density curve shows two overlapping humps, confirming no single feature splits the
classes. The off-diagonal panels do far better, especially those pairing a size feature with a shape
feature.

---

## Conclusions

1. **No single measurement separates benign from malignant** — every distribution shows an overlap
   region.
2. **Combinations of features succeed where single features fail**, especially pairing a size measure
   with a shape measure.
3. **Concave points is the most discriminative feature** — malignant nuclei average more than three
   times the benign value.
4. **Several features are redundant** — radius, perimeter and area correlate at r = 0.99 because all
   three measure nucleus size.
5. **Fractal dimension carries almost no signal** — group means differ by less than 0.3%.
6. **The classes are imbalanced**, so raw histogram counts must be read with care.
7. **Different chart types answer different questions.** Histograms show distribution shape, box and
   violin plots compare groups, scatter plots reveal joint structure, and heatmaps expose redundancy.

---

## Libraries used

- **Pandas** — loading the CSV, filtering and group-by aggregation
- **Matplotlib** — low-level plotting API (charts 1–3) and the figure/axes objects Seaborn builds on
- **Seaborn** — statistical plotting built on Matplotlib (charts 4–7)
