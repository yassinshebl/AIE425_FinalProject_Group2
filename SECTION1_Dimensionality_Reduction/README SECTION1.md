# Section 1: Dimensionality Reduction for Collaborative Filtering

This section implements **PCA-based Collaborative Filtering** for movie recommendations using the MovieLens dataset. It explores two covariance estimation strategies and SVD-based matrix factorization.

---

## 📁 Folder Structure

```
SECTION1_Dimensionality_Reduction/
├── code/
│   ├── utils.ipynb              # Shared utility functions
│   ├── data_preprocessing.ipynb # Data loading and preparation
│   ├── pca_mean_filling.ipynb   # Part 1: Mean-Filling PCA
│   ├── pca_mle.ipynb            # Part 2: MLE-PCA (Pairwise-Complete)
│   └── svd_analysis.ipynb       # Part 3: SVD Analysis
├── data/
│   ├── movies.csv               # Movie metadata
│   └── ratings.csv              # User-movie ratings
└── results/                     # All generated outputs
```

---

## 🔬 Notebooks Overview

### 1. `data_preprocessing.ipynb`
Prepares the dataset for analysis:
- Loads MovieLens ratings and movies data
- Filters users and items based on activity thresholds
- Selects target items (I1, I2) and target users for prediction
- Saves prepared data to `SECTION1_DATA.pkl`

### 2. `pca_mean_filling.ipynb` (Part 1)
Implements **Mean-Filling PCA** for collaborative filtering:

| Step | Description |
|------|-------------|
| 1 | Build user-item rating matrix, fill missing values with item means |
| 2 | Center the matrix and compute item-item covariance Σ |
| 3 | Select Top-5 and Top-10 peer items based on covariance |
| 4 | Perform PCA (eigen-decomposition) on Σ |
| 5 | Project users into 5D and 10D latent spaces |
| 6 | Predict ratings using KNN in PCA space |
| 7 | Compare Top-5 vs Top-10 predictions |

**Key Outputs:**
- Covariance matrix with mean-filled data
- PCA projections (5D, 10D)
- Rating predictions for target users/items

### 3. `pca_mle.ipynb` (Part 2)
Implements **MLE-PCA** using pairwise-complete covariance estimation:

| Step | Description |
|------|-------------|
| 1 | Build MLE covariance matrix using only co-rated pairs |
| 2 | Select Top-5 and Top-10 peers from Σ |
| 3 | PCA on MLE covariance (handles indefinite matrices) |
| 4 | User projection into latent space |
| 5-6 | Rating prediction (5D vs 10D) |
| 7 | Compare Part 1 vs Part 2 results |

**Key Difference from Part 1:**
- No imputation bias (uses real co-ratings only)
- More realistic covariance magnitudes
- Sensitive to sparse overlaps

### 4. `svd_analysis.ipynb` (Part 3)
Implements **SVD-based Matrix Factorization**:

| Step | Description |
|------|-------------|
| 1 | Prepare rating matrix for SVD |
| 2 | Full SVD decomposition (U, Σ, Vᵀ) |
| 3 | Analyze singular values and variance explained |
| 4 | Truncated SVD with k components |
| 5 | Reconstruct ratings and predict |
| 6 | Compare with Assignment 1 baseline |

---

## 📊 Output Files

### Data Files
| File | Description |
|------|-------------|
| `SECTION1_DATA.pkl` | Prepared dataset (ratings, target items/users) |
| `FINAL_DATASET_sec1_assign2.csv` | Final filtered dataset |
| `FINAL_RATINGS_1to5.csv` | Ratings normalized to 1-5 scale |
| `TARGET_ITEMS_section1.csv` | Target items (I1, I2) |
| `TARGET_USERS_section1.csv` | Target users for prediction |

### Part 2 (MLE-PCA) Outputs
| File | Description |
|------|-------------|
| `SEC1_P2_STEP1_MLE_COV.pkl` | MLE covariance matrix data |
| `SEC1_P2_STEP1_MLE_COV_MATRIX.csv` | Covariance matrix (CSV) |
| `SEC1_P2_STEP2_PEERS.pkl` | Top-K peer items |
| `SEC1_P2_STEP3_PCA_TOP5.pkl` | PCA results (Top-5) |
| `SEC1_P2_STEP4_PREDICTIONS_TOP5.pkl` | Predictions using 5D space |
| `SEC1_P2_STEP5_PCA_TOP10.pkl` | PCA results (Top-10) |
| `SEC1_P2_STEP6_PREDICTIONS_TOP10.pkl` | Predictions using 10D space |
| `SEC1_P2_STEP7_COMPARISON*.csv/pkl` | Top-5 vs Top-10 comparison |

### Part 3 (SVD) Outputs
| File | Description |
|------|-------------|
| `PART3_STEP1_SVD_DATA.pkl` | Prepared SVD data |
| `PART3_fullSVD_USV.pkl` | Full SVD matrices (U, Σ, V) |
| `PART3_fullSVD_eigen_sigma.csv` | Singular values |
| `PART3_fullSVD_variance_explained.csv` | Variance explained per component |
| `PART3_truncatedSVD_results.csv` | Truncated SVD results |
| `PART3_truncatedSVD_predictions.csv` | Rating predictions |
| `PART3_compare_with_A1.csv` | Comparison with Assignment 1 |

---

## 🚀 How to Run

1. **Run notebooks in order:**
   ```
   1. data_preprocessing.ipynb
   2. pca_mean_filling.ipynb (Part 1)
   3. pca_mle.ipynb (Part 2)
   4. svd_analysis.ipynb (Part 3)
   ```

2. **Install Dependencies:**
   ```bash
   pip install -r ../requirements.txt
   ```
   
   Required packages:
   | Package | Version | Usage |
   |---------|---------|-------|
   | numpy | >=1.21.0 | Array operations, linear algebra |
   | pandas | >=1.3.0 | DataFrames, data manipulation |
   | matplotlib | >=3.4.0 | Plotting, visualizations |
   | scikit-learn | >=1.0.0 | PCA, metrics (optional) |

3. **Note:** Run `utils.ipynb` first (it's loaded via `%run` in other notebooks)

---

## 📈 Key Comparisons

| Aspect | Mean-Filling PCA | MLE-PCA | SVD |
|--------|-----------------|---------|-----|
| Missing Data | Filled with item means | Pairwise-complete | Mean-filled |
| Covariance | Dense, stable | Sparse, realistic | Via Σ² |
| Bias | High (artificial structure) | Low | Medium |
| Stability | High | Overlap-dependent | High |

---

## 📝 References

- MovieLens Dataset: https://grouplens.org/datasets/movielens/
- PCA for Collaborative Filtering
- SVD-based Matrix Factorization (Funk SVD)
