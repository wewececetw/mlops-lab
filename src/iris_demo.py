from sklearn.metrics import accuracy_score
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris
import joblib



iris = load_iris()

X = iris.data
y = iris.target

X_train, X_test, y_train, y_test=  train_test_split(
    X,y,test_size=0.2 ,random_state=42
)
model = DecisionTreeClassifier()
model.fit(X_train,y_train)
print(accuracy_score(y_test,model.predict(X_test)))
joblib.dump(model, "models/iris.joblib")