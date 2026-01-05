# Section 2: Domain-Based Recommender System

This section implements a **Content-Based and Hybrid Recommender System** for academic paper recommendations using the CiteULike-A dataset.

---

## 📁 Folder Structure

```
SECTION2_DomainRecommender/
├── code/
│   ├── utils.ipynb              # Shared utility functions
│   ├── data_preprocessing.ipynb # Dataset parsing and preparation
│   ├── section2_p2.ipynb        # Part 2: Content-Based & KNN Recommendations
│   ├── section2_p3.ipynb        # Part 3: SVD-Based Recommendations
│   └── demo.py                  # Demo script
├── data/                        # Raw CiteULike-A dataset
└── results/                     # All generated outputs
```

---

## 🔬 Notebooks Overview

### 1. `data_preprocessing.ipynb`
Parses and combines the CiteULike-A dataset:
- Reads raw citation data files
- Combines user-item interactions with paper metadata
- Creates unified dataset format
- Saves to `citeulikeA_combined.csv`

### 2. `section2_p2.ipynb` (Part 2)
Implements **Content-Based Filtering** and **KNN-based Recommendations**:

| Step | Description |
|------|-------------|
| 1 | Load and explore CiteULike-A dataset |
| 2 | Stratified sampling to create subset (800 items) |
| 3 | Build TF-IDF vectors from paper abstracts/titles |
| 4 | Compute item-item cosine similarity |
| 5 | Content-based recommendations using TF-IDF |
| 6 | User-based KNN collaborative filtering |
| 7 | Item-based KNN collaborative filtering |
| 8 | Hybrid recommendations (content + CF) |
| 9 | Demo: Single user recommendations |
| 10 | Evaluation metrics (Precision, Recall, NDCG) |
| 11 | Baseline comparison |

**Key Features:**
- TF-IDF vectorization for content similarity
- Cosine similarity for item-item relationships
- KNN for collaborative filtering
- Hybrid approach combining content and CF

### 3. `section2_p3.ipynb` (Part 3)
Implements **SVD-Based Matrix Factorization** for recommendations:

| Step | Description |
|------|-------------|
| 1 | Load subset data from Part 2 |
| 2 | Build user-item interaction matrix |
| 3 | Apply mean centering |
| 4 | Full SVD decomposition |
| 5 | Analyze singular values and variance |
| 6 | Truncated SVD with k components |
| 7 | User/Item latent representations |
| 8 | Rating prediction via matrix reconstruction |
| 9 | Top-N recommendations |
| 10 | Evaluation and comparison with Part 2 |

---

## 📊 Output Files

### Data Files
| File | Description |
|------|-------------|
| `citeulikeA_combined.csv` | Combined CiteULike-A dataset |
| `citeulikeA_subset_stratpop_items800_bins5_seed42.csv` | Stratified subset (800 items) |

### Part 2 Outputs
| File | Description |
|------|-------------|
| `SEC2_P2_df_small_800.pkl` | Processed subset dataframe |
| `SEC2_STEP9_DEMO.pkl` | Single user demo results |
| `SEC2_STEP9_MULTI_DEMO.pkl` | Multi-user demo results |
| `SEC2_STEP11_BASELINE_METRICS.pkl` | Baseline evaluation metrics |

### Part 3 (SVD) Outputs
| File | Description |
|------|-------------|
| `SEC2_P3_SVD_full_USV_subset800.pkl` | Full SVD matrices (U, Σ, V) |
| `SEC2_P3_SVD_recs_subset800.pkl` | SVD-based recommendations |

---

## 🚀 How to Run

1. **Run notebooks in order:**
   ```
   1. data_preprocessing.ipynb  (prepare dataset)
   2. section2_p2.ipynb         (content-based & KNN)
   3. section2_p3.ipynb         (SVD-based)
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
   | scikit-learn | >=1.0.0 | TfidfVectorizer, cosine_similarity |
   | scipy | >=1.7.0 | Sparse matrices (csr_matrix) |

3. **Note:** Run `utils.ipynb` first (loaded via `%run` in other notebooks)

---

## 🔍 Dataset: CiteULike-A

CiteULike-A is a benchmark dataset for academic paper recommendation:

| Statistic | Value |
|-----------|-------|
| Users | ~5,000+ |
| Papers | ~17,000+ |
| Interactions | ~200,000+ |
| Content | Titles, abstracts, tags |

**Subset Used:** 800 items (stratified by popularity)

---

## 📈 Recommendation Approaches

### Content-Based Filtering
- **Input:** Paper titles and abstracts
- **Method:** TF-IDF vectorization + cosine similarity
- **Output:** Similar papers based on text content

### Collaborative Filtering (KNN)
- **User-Based:** Find similar users, recommend their papers
- **Item-Based:** Find similar items to user's history
- **Similarity:** Cosine similarity in interaction space

### SVD-Based
- **Method:** Matrix factorization via SVD
- **Latent Factors:** Capture user/item hidden preferences
- **Prediction:** Reconstruct ratings from low-rank approximation

### Hybrid
- Combines content similarity with collaborative signals
- Weighted combination of scores

---

## 📊 Evaluation Metrics

| Metric | Description |
|--------|-------------|
| **Precision@K** | Fraction of recommended items that are relevant |
| **Recall@K** | Fraction of relevant items that are recommended |
| **NDCG@K** | Normalized Discounted Cumulative Gain (ranking quality) |
| **Hit Rate** | Fraction of users with at least one hit |
| **Coverage** | Fraction of items that can be recommended |

---

## 🎯 Key Comparisons (Part 2 vs Part 3)

| Aspect | Content-Based/KNN | SVD |
|--------|-------------------|-----|
| Cold Start | Handles via content | Requires interactions |
| Scalability | Item similarity precomputed | Matrix factorization |
| Interpretability | High (similar items) | Low (latent factors) |
| Accuracy | Good for content-rich | Good for dense data |

---

## 📝 References

- CiteULike-A Dataset: https://github.com/js05212/citeulike-a
- TF-IDF for Text Similarity
- SVD for Collaborative Filtering (Funk SVD)
- Hybrid Recommender Systems
