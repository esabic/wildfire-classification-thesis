# Classification of Burned Vegetation Using Machine Learning Algorithms

Bachelor's thesis project — FESB, University of Split, Computing (120 ECTS track)

## Project Description

This project develops a machine learning pipeline for classifying burned vegetation
before and after a wildfire event, using multispectral satellite imagery from the
Copernicus Sentinel-2 mission. Burned area reference data from the Copernicus EFFIS
(European Forest Fire Information System) is used as ground truth for supervised
classification. Three machine learning algorithms — Decision Tree, Random Forest,
and Support Vector Machine — are trained and compared using three different input
feature sets: spectral bands only, spectral indices only, and a combined set. The
best-performing model is further validated on a second, independent wildfire event
to assess its ability to generalize beyond the training scene.

## Case Study (Training and Primary Evaluation)

| | |
|---|---|
| **Fire event** | Tučepi / Podgora, at the foot of Biokovo Nature Park, Split-Dalmatia County, Croatia |
| **Date** | 30 July – 2 August 2024 |
| **Burned area** | ~1259 ha (Sentinel-2-based EFFIS mapping) |
| **Pre-fire scene** | Sentinel-2 L2A, 27 July 2024, Tile T33TXH |
| **Post-fire scene** | Sentinel-2 L2A, 9 August 2024, Tile T33TXH |

## Independent Validation Case

To assess the model's ability to generalize beyond the training scene, the
best-performing model (Random Forest, bands_only) was additionally tested — without
any retraining — on a second, independent wildfire event:

| | |
|---|---|
| **Fire event** | Šibenik / Vodice / Zaton, Šibenik-Knin County, Croatia |
| **Date** | 13–14 July 2022 |
| **Burned area** | ~2909 ha (Sentinel-2-based EFFIS mapping) |
| **Pre-fire scene** | Sentinel-2 L2A, 1 July 2022, Tile T33TWJ |
| **Post-fire scene** | Sentinel-2 L2A, 16 July 2022, Tile T33TWJ |

Unlike the primary case study, this fire occurred in a different year, a different
county, and was never used during model training — providing a genuine test of
generalization rather than an in-sample evaluation.

## Objectives

- Study Sentinel-2 satellite products and multispectral image processing principles.
- Analyze methods for burned area detection and classification, with emphasis on
  machine learning approaches.
- Prepare and process satellite data: band resampling, cloud/shadow masking, and
  spectral index computation (NDVI, NBR, dNBR, EVI, NDMI).
- Build a labeled pixel-level training dataset using EFFIS burnt area polygons.
- Train and evaluate three classification models using standard metrics: accuracy,
  precision, recall, F1-score, and Kappa coefficient.
- Visualize results through thematic maps and compare the effect of algorithm choice
  and input feature selection on classification quality.
- Validate the best-performing model on an independent wildfire event to assess
  real-world generalization.

## Key Results

### Model Comparison (Primary Case Study — Tučepi)

| Model | Feature Set | Accuracy | F1 | Kappa |
|---|---|---|---|---|
| **Random Forest** | **bands_only** | **0.9849** | **0.9848** | **0.9698** |
| SVM | bands_only | 0.9848 | 0.9848 | 0.9697 |
| Random Forest | combined | 0.9839 | 0.9839 | 0.9679 |
| SVM | combined | 0.9831 | 0.9830 | 0.9662 |
| Decision Tree | bands_only | 0.9756 | 0.9756 | 0.9512 |

*(full results for all 9 model × feature-set combinations in `results/tables/model_comparison_results.csv`)*

### Training Scene vs. Independent Test (Šibenik)

| Test Case | Accuracy | Precision | Recall | F1-score | Kappa |
|---|---|---|---|---|---|
| Tučepi (train/test split, same scene) | 0.9849 | 0.9876 | 0.9821 | 0.9848 | 0.9698 |
| Šibenik (independent test) | 0.9635 | 0.0577 | 0.9130 | 0.1085 | 0.1044 |

*(full comparison in `results/tables/tucepi_vs_sibenik_comparison.csv`)*

- **Best performing combination:** Random Forest trained on raw spectral bands alone,
  slightly outperforming the combined feature set — suggesting the spectral indices
  add limited additional information beyond the raw bands they are derived from.
- **Feature importance** analysis identified pre-fire NIR (B08) and post-fire SWIR
  (B11/B12) as the most influential features, consistent with established
  burn-detection theory.
- **Full-scene classification** on the primary case study revealed a known
  limitation of the undersampling approach: overestimation of the burned class
  outside the balanced training distribution, with false positives concentrated
  along mountain ridgelines.
- **Independent validation** on the Šibenik fire confirmed a substantial
  generalization gap: while recall remained high (0.913), precision dropped
  sharply (0.058), and Kappa fell from 0.970 to 0.104 — indicating that strong
  in-sample performance does not guarantee reliable performance on unseen wildfire
  events. False positives were again concentrated along mountain ridgelines in
  both test cases, suggesting the model may be partly responding to topographic
  characteristics (shadows, exposed karst terrain) rather than purely
  fire-related spectral signatures.

## Data Sources

- **Sentinel-2 L2A imagery** — [Copernicus Data Space Ecosystem](https://dataspace.copernicus.eu/)
- **Burned area reference polygons** — [Copernicus EFFIS](https://effis.jrc.ec.europa.eu/), obtained via the EFFIS Data Request Form

Raw satellite data is not stored in this repository due to file size (see
`data/raw/README.md` for download instructions). Only processed, lightweight
derivatives — spectral index rasters, the final training dataset, the trained
model, and result figures/tables — are versioned here.

## Repository Structure

wildfire-classification-thesis/
├── data/
│ ├── raw/ # Raw downloaded data (not tracked in git — see data/raw/README.md)
│ │ ├── effis_burned_area/ # EFFIS perimeter for the Tučepi fire (training)
│ │ └── effis_burned_area_vodice/ # EFFIS perimeter for the Šibenik fire (independent test)
│ └── processed/ # Masked bands, spectral indices, and the training dataset
├── notebooks/ # Jupyter notebooks, one per pipeline stage (run in numeric order)
├── src/ # Shared Python functions (utils.py)
├── qgis/ # QGIS project file for final map layouts
├── results/
│ ├── figures/ # Charts and maps used in the thesis
│ ├── tables/ # Model comparison and validation result tables
│ └── models/ # Trained model (best_model_rf_bands.pkl)
└── docs/ # Thesis PDF and supporting documents

## Tools & Technologies

| Tool | Purpose |
|---|---|
| Python 3.14 | Main programming language |
| rasterio | Reading/writing/processing raster (GeoTIFF) satellite data |
| geopandas | Handling vector data (EFFIS burned area polygons) |
| numpy / pandas | Array operations and tabular dataset construction |
| scikit-learn | Machine learning models and evaluation metrics |
| joblib | Saving/loading the trained model |
| matplotlib | Plotting and visualization |
| QGIS | Final cartographic map production |
| Copernicus Data Space Ecosystem | Sentinel-2 data access |
| EFFIS | Burned area reference data |

## How to Run

```bash
# 1. Clone the repository
git clone <repo-url>
cd wildfire-classification-thesis

# 2. Create a virtual environment and install dependencies
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 3. Download the Sentinel-2 scenes and EFFIS data (see data/raw/README.md)
#    and place them in the corresponding data/raw/ subfolders

# 4. Run the notebooks in numeric order
notebooks/01_download_explore.ipynb → 07_independent_test_validation.ipynb
```

## Notebook Pipeline

| Notebook | Description |
|---|---|
| `01_download_explore.ipynb` | Loads and validates Sentinel-2 bands and the EFFIS polygon (CRS check, visual overlay) |
| `02_preprocessing.ipynb` | Resamples 20m bands to 10m; applies cloud/shadow masking via the SCL band |
| `03_spectral_indices.ipynb` | Computes NDVI, NBR, dNBR, EVI, and NDMI for both scenes |
| `04_dataset_creation.ipynb` | Rasterizes the EFFIS label; builds and balances the pixel-level training table |
| `05_ml_training.ipynb` | Trains and compares Decision Tree, Random Forest, and SVM across three feature sets; saves the best model |
| `06_evaluation_visualization.ipynb` | Produces comparison charts, confusion matrix, feature importance, and the full-scene classification map |
| `07_independent_test_validation.ipynb` | Applies the trained model to a second, independent wildfire (Šibenik) to evaluate generalization |

## Author

- **Author:** Ena Šabić
- **Institution:** Faculty of Electrical Engineering, Mechanical Engineering and Naval Architecture (FESB), University of Split — Computing, 120 ECTS
- **Mentor:** prof. dr. sc. Ljiljana Šerić
- **Year:** 2026