from sklearn.tree import DecisionTreeRegressor
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

X, y = make_regression(n_samples=200, n_features=5, noise=0.1, random_state=1)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)
reg = DecisionTreeRegressor()
reg.fit(X_train, y_train)
pred = reg.predict(X_test)
print("MSE:", mean_squared_error(y_test, pred))
