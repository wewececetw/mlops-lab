import mlflow
from sklearn.metrics import accuracy_score
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris

iris = load_iris()

X = iris.data
y = iris.target

X_train, X_test, y_train, y_test=  train_test_split(
    X,y,test_size=0.2 ,random_state=42
)
model = DecisionTreeClassifier()
model.fit(X_train,y_train)
with mlflow.start_run():
    mlflow.log_param("algo","demo")
   
    acc = accuracy_score(y_test,model.predict(X_test))
    mlflow.log_metric("accuracy",acc)