# Data Preprocessing

## Typical workflow
1. Understand the target and features.
2. Inspect types, missing values, duplicates, and suspicious values.
3. Separate training and test data before fitting transformations.
4. Impute missing values using training data only.
5. Encode categorical features.
6. Scale numeric features when the model benefits from it.
7. Build a repeatable preprocessing pipeline.

## Critical concept: data leakage
Do not use information from the test set to fit preprocessing steps or select a model. Fit transformations on training data, then apply them to validation/test data.

## Practice
Take a small permitted dataset, document data quality issues, create a train/test split, and compare raw vs prepared feature summaries.
