from sklearn.dummy import DummyClassifier
from sklearn.ensemble import ExtraTreesClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def models():
    return {
        "prior":DummyClassifier(strategy="prior"),
        "linear":make_pipeline(StandardScaler(),LogisticRegression(C=.5,max_iter=1500)),
        "trees":ExtraTreesClassifier(n_estimators=160,random_state=731,min_samples_leaf=2,
                                      max_features="sqrt",n_jobs=2)
    }


def linear_parameters(pipe):
    scale,model=pipe
    return dict(center=scale.mean_.tolist(),scale=scale.scale_.tolist(),
                weights=model.coef_.tolist(),bias=model.intercept_.tolist())
