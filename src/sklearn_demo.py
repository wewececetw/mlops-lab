from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

X: list[list[float]] = [[1.4,0.2],[1.3,0.2],[4.5,1.5],[1.2,0.2],[1.1,0.2],[4.6,1.5],[1.7,0.1],[1.9,0.3],[3.5,1.7]] #特徵
y = ["setosa","setosa","other","setosa","setosa","other","setosa","setosa","other"] #答案

X_train, X_test, y_train, y_test = train_test_split(
    X,y,test_size=0.25,random_state= 42
)

model = DecisionTreeClassifier()
model.fit(X_train,y_train)
print(model.predict(X_test))
print(y_test)
print(accuracy_score(y_test,model.predict(X_test)))