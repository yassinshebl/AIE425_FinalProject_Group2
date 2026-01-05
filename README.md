# AIE425 Final Project - Group 2

## Intelligent Recommender Systems

This project implements dimensionality reduction techniques and domain-specific recommender systems.

### Repository Structure

```
AIE425_FinalProject_Group2/
├── README.md
├── requirements.txt
├── SECTION1_Dimensionality_Reduction/
│   ├── data/
│   ├── code/
│   │   ├── data_preprocessing.ipynb
│   │   ├── pca_mean_filling.ipynb
│   │   ├── pca_mle.ipynb
│   │   ├── svd_analysis.ipynb
│   │   └── utils.ipynb
│   ├── results/
│   ├── plots/
│   └── README_SECTION1.md
├── SECTION2_DomainRecommender/
│   ├── data/
│   ├── code/
│   │   ├── data_preprocessing.ipynb
│   │   ├── content_based.ipynb
│   │   ├── collaborative_and_hybrid.ipynb
│   │   ├── demo.py
│   │   └── utils.ipynb
│   ├── results/
│   └── README_SECTION2.md
└── AIE425_FinalProject_Group2_Report.pdf
```

### Section 1: Dimensionality Reduction
- PCA with Mean Filling
- PCA with MLE
- SVD Analysis
- MovieLens dataset

### Section 2: Domain Recommender (CiteULike)
- Content-Based Filtering (TF-IDF)
- Item-based Collaborative Filtering
- Implicit SVD
- Hybrid Recommender
- Cold-Start Handling

### Setup

```bash
pip install -r requirements.txt
```

### Data
Data files are not included due to size limits. Please download:
- **Section 1**: MovieLens dataset
- **Section 2**: CiteULike-A dataset

Place the data files in their respective `data/` folders.

### Team
- Group 2
