"""
INFO 5100 - Lab 8: Data Visualization using Python Libraries
Dataset: Breast Cancer Wisconsin (Diagnostic)
         UC Irvine Machine Learning Repository
         https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic

Builds 7 visualizations with Matplotlib and Seaborn and exports every
one of them to the charts/ folder as a PNG image.

Run:  python generate_charts.py
"""

import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")          # write files instead of opening windows
import matplotlib.pyplot as plt
import seaborn as sns

OUT = "charts"
os.makedirs(OUT, exist_ok=True)

sns.set_theme(style="whitegrid")
PALETTE = {"Benign": "#2A7F9E", "Malignant": "#C44536"}
ORDER = ["Benign", "Malignant"]

# ----------------------------------------------------------------------
# Load the data into a pandas DataFrame
# ----------------------------------------------------------------------
df = pd.read_csv("data/breast_cancer.csv")
print("Shape:", df.shape)
print(df[["mean_radius", "mean_texture", "mean_area", "diagnosis"]].head(), "\n")
print(df["diagnosis"].value_counts(), "\n")


def save(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print("saved", path)


# ----------------------------------------------------------------------
# 1. MATPLOTLIB - grouped bar chart of the dimensionless shape features
#    These six are all ratios on a similar 0-0.2 scale, so they can
#    fairly share a single axis.
# ----------------------------------------------------------------------
shape_feats = ["mean_smoothness", "mean_compactness", "mean_concavity",
               "mean_concave_points", "mean_symmetry", "mean_fractal_dimension"]
means = df.groupby("diagnosis")[shape_feats].mean().loc[ORDER]

fig, ax = plt.subplots(figsize=(10.5, 5.5))
x = range(len(shape_feats))
width = 0.36
for i, dx in enumerate(ORDER):
    ax.bar([p + (i - 0.5) * width for p in x], means.loc[dx].values,
           width, label=dx, color=PALETTE[dx], edgecolor="white")

ax.set_xticks(list(x))
ax.set_xticklabels([f.replace("mean_", "").replace("_", " ").title() for f in shape_feats],
                   rotation=20, ha="right")
ax.set_ylabel("Mean value")
ax.set_title("Mean Cell-Shape Features by Diagnosis (Matplotlib)")
ax.legend(title="Diagnosis")
save(fig, "01_matplotlib_bar_shape_features.png")


# ----------------------------------------------------------------------
# 2. MATPLOTLIB - overlaid histogram of mean radius
# ----------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9.5, 5.5))
for dx in ORDER:
    ax.hist(df.loc[df["diagnosis"] == dx, "mean_radius"],
            bins=25, alpha=0.65, label=dx, color=PALETTE[dx], edgecolor="white")

ax.set_xlabel("Mean Nucleus Radius")
ax.set_ylabel("Number of samples")
ax.set_title("Distribution of Mean Nucleus Radius by Diagnosis (Matplotlib)")
ax.legend(title="Diagnosis")
save(fig, "02_matplotlib_histogram_mean_radius.png")


# ----------------------------------------------------------------------
# 3. MATPLOTLIB - scatter plot, mean radius vs mean concave points
# ----------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9.5, 6))
for dx in ORDER:
    sub = df[df["diagnosis"] == dx]
    ax.scatter(sub["mean_radius"], sub["mean_concave_points"],
               s=38, alpha=0.7, label=dx, color=PALETTE[dx], edgecolors="white",
               linewidths=0.4)

ax.set_xlabel("Mean Nucleus Radius")
ax.set_ylabel("Mean Concave Points")
ax.set_title("Mean Radius vs Mean Concave Points by Diagnosis (Matplotlib)")
ax.legend(title="Diagnosis")
save(fig, "03_matplotlib_scatter_radius_concave_points.png")


# ----------------------------------------------------------------------
# 4. SEABORN - box plot of worst area by diagnosis
# ----------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 5.5))
sns.boxplot(data=df, x="diagnosis", y="worst_area", order=ORDER,
            hue="diagnosis", palette=PALETTE, legend=False, ax=ax)
sns.stripplot(data=df, x="diagnosis", y="worst_area", order=ORDER,
              color="0.25", size=2.8, alpha=0.45, ax=ax)
ax.set_xlabel("Diagnosis")
ax.set_ylabel("Worst Area")
ax.set_title("Spread of Worst Nucleus Area by Diagnosis (Seaborn)")
save(fig, "04_seaborn_boxplot_worst_area.png")


# ----------------------------------------------------------------------
# 5. SEABORN - violin plot of mean texture by diagnosis
# ----------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 5.5))
sns.violinplot(data=df, x="diagnosis", y="mean_texture", order=ORDER,
               hue="diagnosis", palette=PALETTE, legend=False,
               inner="quartile", ax=ax)
ax.set_xlabel("Diagnosis")
ax.set_ylabel("Mean Texture")
ax.set_title("Mean Texture Density by Diagnosis (Seaborn)")
save(fig, "05_seaborn_violin_mean_texture.png")


# ----------------------------------------------------------------------
# 6. SEABORN - correlation heatmap of the ten "mean" features
# ----------------------------------------------------------------------
mean_feats = [c for c in df.columns if c.startswith("mean_")]
corr = df[mean_feats].corr()

fig, ax = plt.subplots(figsize=(10, 8))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm",
            vmin=-1, vmax=1, square=True, linewidths=0.5,
            annot_kws={"size": 8}, cbar_kws={"label": "Pearson r"}, ax=ax)
ax.set_title("Correlation Between the Ten Mean Features (Seaborn)")
plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
save(fig, "06_seaborn_heatmap_correlation.png")


# ----------------------------------------------------------------------
# 7. SEABORN - pair plot of the five most discriminative features
# ----------------------------------------------------------------------
key = ["mean_radius", "mean_texture", "mean_concave_points",
       "worst_area", "worst_concave_points"]
g = sns.pairplot(df[key + ["diagnosis"]], hue="diagnosis",
                 hue_order=ORDER, palette=PALETTE,
                 diag_kind="kde", height=2.0, plot_kws={"alpha": 0.6, "s": 22})
g.figure.suptitle("Pairwise Relationships of Five Key Features (Seaborn)", y=1.02)
g.figure.savefig(os.path.join(OUT, "07_seaborn_pairplot.png"),
                 dpi=150, bbox_inches="tight")
plt.close(g.figure)
print("saved", os.path.join(OUT, "07_seaborn_pairplot.png"))

print("\nDone - 7 charts written to the charts/ folder.")
