from sklearn.linear_model import LinearRegression
import numpy as np

def predict_growth(scores):
    X = np.arange(len(scores)).reshape(-1,1)
    y = scores
    model = LinearRegression().fit(X,y)
    return model.predict([[len(scores)+1]])[0]
