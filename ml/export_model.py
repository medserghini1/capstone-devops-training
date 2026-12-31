import json

from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

iris = load_iris()
Xtr, Xte, ytr, _ = train_test_split(iris.data, iris.target, test_size=0.2, random_state=0)
clf = LogisticRegression(C=1.0, max_iter=200).fit(Xtr, ytr)
model = {
    "coef": clf.coef_.tolist(),
    "intercept": clf.intercept_.tolist(),
    "classes": iris.target_names.tolist(),
    "sample": Xte[0].tolist(),
}
with open("app/model.json", "w") as f:
    json.dump(model, f)
