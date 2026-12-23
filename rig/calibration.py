import numpy as np
from scipy.special import softmax
from scipy.optimize import minimize_scalar
from sklearn.metrics import log_loss


def temperature(logits,y):
    def objective(t):
        return log_loss(y,softmax(logits/t,axis=1),labels=np.arange(logits.shape[1]))
    result=minimize_scalar(objective,bounds=(.25,5),method='bounded')
    return float(result.x) if result.success and result.fun<objective(1) else 1.
