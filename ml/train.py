import sys

import mlflow
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

C = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0

X, y = load_iris(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=0)
mlflow.set_tracking_uri("http://127.0.0.1:5000")
mlflow.set_experiment("capstone")
with mlflow.start_run(run_name=f"logreg-C{C}"):
    clf = LogisticRegression(C=C, max_iter=200).fit(Xtr, ytr)
    mlflow.log_param("model", "logreg")
    mlflow.log_param("C", C)
    mlflow.log_metric("accuracy", clf.score(Xte, yte))
