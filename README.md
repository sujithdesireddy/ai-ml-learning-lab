# AI & ML Learning Lab 🤖

A structured workspace for studying Artificial Intelligence, Machine Learning, data analysis, and practical experiments. The material moves from data foundations to classical ML and introductory neural networks.

This is a learning roadmap and starter lab. Topics are not marked complete until they have been studied, implemented, and reviewed.

## Learning path

| Stage | Topic | Focus |
|---|---|---|
| 01 | Python for AI | NumPy, Pandas, notebooks, environments |
| 02 | Mathematics | linear algebra, statistics, probability, derivatives |
| 03 | NumPy | arrays, shapes, vectorisation |
| 04 | Pandas | loading, cleaning, grouping, missing values |
| 05 | Visualisation | Matplotlib, charts, exploratory analysis |
| 06 | Data preparation | features, encoding, scaling, train/test split |
| 07 | Supervised learning | regression, classification, baseline models |
| 08 | Unsupervised learning | clustering, dimensionality reduction concepts |
| 09 | Evaluation | metrics, cross-validation, overfitting, leakage |
| 10 | Deep learning | neurons, layers, loss, optimisation |
| 11 | Projects | reproducible end-to-end experiments |

## Repository structure

```text
ai-ml-learning-lab/
├── python-for-ai/
├── mathematics/
├── numpy/
├── pandas/
├── visualisation/
├── data-preprocessing/
├── machine-learning/
├── deep-learning/
├── datasets/
├── notebooks/
├── mini-projects/
├── requirements.txt
└── STUDY_TRACKER.md
```

## Setup

Use a dedicated Python environment. Install only the packages needed for the current stage. The starter dependency list is in `requirements.txt`; package versions may change, so pin versions when reproducibility is important.

```bash
python -m venv .venv
python -m pip install -r requirements.txt
```

For Jupyter:
```bash
python -m pip install jupyter
jupyter notebook
```

## Working principles
- Understand the mathematical idea before relying on an API.
- Start with a simple baseline before complex models.
- Split data before fitting preprocessing steps to avoid data leakage.
- Keep experiments reproducible with recorded random seeds and dataset sources.
- Never commit private, personal, or licensed data without permission.
- Explain results and limitations; do not claim a model is accurate without evaluation.
- Update the study tracker only after implementing and understanding a topic.

## Related repositories
- [Python Practice](https://github.com/sujithdesireddy/python-practice) — programming fundamentals.
- [Python Development Lab](https://github.com/sujithdesireddy/python-development-lab) — practical engineering workflows.
