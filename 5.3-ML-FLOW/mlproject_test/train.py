import argparse
import mlflow.sklearn
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

parser = argparse.ArgumentParser()
parser.add_argument("--n_estimators", type=int, default=100)
args = parser.parse_args()

mlflow.sklearn.autolog()

X, y = load_iris(return_X_y=True)
clf = RandomForestClassifier(n_estimators=args.n_estimators)
clf.fit(X, y)