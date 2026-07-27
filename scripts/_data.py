"""Data loading and hard/soft clustering shared by the dataset-overview figures.

Mirrors the original pipeline's scripts/bsw_common.py loading/cleaning steps
exactly (dropna, drop D, rename to physical-unit column names, training
floors). The raw CSV's values are already plain SI floats with a comment
header, so plain pandas.read_csv(comment="#") reproduces the columns
mammos_entity.from_csv(...).to_dataframe(include_units=False) would have
produced, verified bit-for-bit against the original pipeline's output.

The hard/soft split is K-means clustering on (Ms, Mr/Ms), vendored from the
MaMMoS ML-models pipeline (ml-models/beyond-stoner-wohlfarth/
single-grain-easy-axis-model/src/utils/clustering_hardsoft.py,
kmeans_clustering(), MIT licensed) so this repo does not need the ml-models
submodule as a runtime dependency. The algorithm and random_state=42 are
reproduced exactly; only the plotting side effect is dropped.
"""
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

from scripts._style import DATA

RAW_CSV = DATA / "single_grain_cube_50nm_aligned.csv"

FORWARD_INPUTS = ["Ms (A/m)", "A (J/m)", "K (J/m^3)"]
FORWARD_OUTPUTS = ["Hc (A/m)", "Mr (A/m)", "BHmax (J/m^3)"]

_CACHE = {}


def _clean(df):
    df = df.dropna()
    df = df.drop("D", axis=1)
    df = df.rename(columns={
        "Ms": "Ms (A/m)", "A": "A (J/m)", "K1": "K (J/m^3)",
        "Hc": "Hc (A/m)", "Mr": "Mr (A/m)", "BHmax": "BHmax (J/m^3)",
    })
    return df


def load_full_dataset():
    """Every valid simulated sample (dropna only, no training floors)."""
    if "full" not in _CACHE:
        df = pd.read_csv(RAW_CSV, comment="#")
        _CACHE["full"] = _clean(df)
    return _CACHE["full"].copy()


def load_dataset():
    """Load and filter the simulation CSV exactly as the MPCDF pipeline run() does."""
    content = pd.read_csv(RAW_CSV, comment="#")
    counts = {"total": len(content)}
    df = _clean(content)
    counts["valid"] = len(df)
    df = df[df["Mr (A/m)"] >= 1e4]
    df = df[df["Hc (A/m)"] >= 1e4]
    counts["after_floors"] = len(df)
    return df, counts


def kmeans_clustering(df, Ms_col="Ms (A/m)", Mr_col="Mr (A/m)"):
    """Vendored from ml-models' clustering_hardsoft.kmeans_clustering (MIT, MaMMoS-project)."""
    import numpy as np

    ratio = np.divide(df[Mr_col], df[Ms_col],
                       out=np.zeros_like(df[Mr_col], dtype=float),
                       where=df[Ms_col] != 0)
    X = np.column_stack([df[Ms_col], ratio])
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    kmeans = KMeans(n_clusters=2, random_state=42)
    clusters = kmeans.fit_predict(X_scaled)

    cluster_centers = scaler.inverse_transform(kmeans.cluster_centers_)
    if cluster_centers[0][1] > cluster_centers[1][1]:
        clusters = 1 - clusters

    df_clustered = df.copy()
    df_clustered["Clusters_KMeans"] = clusters
    return df_clustered


def add_clusters(df):
    """Add k-means hard/soft labels: Clusters_KMeans (1 = hard) and boolean hard."""
    df = kmeans_clustering(df)
    df["hard"] = df["Clusters_KMeans"] == 1
    return df


def load_full_clustered():
    """Full valid dataset with k-means hard/soft labels; prints counts."""
    if "clustered" not in _CACHE:
        df = add_clusters(load_full_dataset())
        n_hard, n_soft = int(df["hard"].sum()), int((~df["hard"]).sum())
        print(f"full dataset hard/soft counts: hard={n_hard}, soft={n_soft}")
        _CACHE["clustered"] = df
    return _CACHE["clustered"].copy()
