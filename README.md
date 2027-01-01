# Learning Machine Learning

My notebooks and scripts from learning Python, data analysis and machine learning, in the order I worked through them.

## Projects

### [Tumor classification with SVM](tumor_svm_analysis/tumor_svm_analysis.ipynb)
Classifies breast tumors as malignant or benign from 30 cell measurements (scikit-learn's breast cancer dataset).
Compares a linear SVM with an RBF SVM using a validation split, 5-fold cross-validation, a confusion matrix and a grid search over C and gamma.
Result: about 97% cross-validated accuracy for both kernels, 98% for a tuned RBF SVM.

### [Titanic survival analysis](titanic_analysis/titanic-eda.ipynb)
Exploratory analysis of who survived the Titanic, with charts by sex, class, fare and age, then a logistic regression model.
Also compares feature sets with cross-validation.
Data comes from the [Kaggle Titanic competition](https://www.kaggle.com/c/titanic/data): download `train.csv` and `test.csv` into `titanic_analysis/` to run it.

### [NumPy and pandas basics](numpy_basics/)
Arrays, Series, DataFrames, indexing, concat, missing values and matplotlib basics.

## Run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install numpy pandas matplotlib seaborn scikit-learn ipykernel
```

Open a notebook in VS Code, pick the `.venv` kernel, and click **Run All**.
