import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.metrics import r2_score
from sklearn.impute import SimpleImputer
import joblib

data = pd.read_csv("HealthData.csv")

selected_features = data.columns.drop(
    ["mortality_rate", "classification"]
)[:15]

X_reg = data[selected_features]
y_reg = data["mortality_rate"]

X_clf = data[selected_features]
y_clf = data["classification"]

imputer = SimpleImputer(strategy="mean")
X_reg_imputed = imputer.fit_transform(X_reg)
X_clf_imputed = imputer.transform(X_clf)

X_reg_train, X_reg_test, y_reg_train, y_reg_test = train_test_split(
    X_reg_imputed, y_reg, test_size=0.2, random_state=42
)

rf_regressor = RandomForestRegressor(random_state=42)
rf_regressor.fit(X_reg_train, y_reg_train)

joblib.dump(rf_regressor, "rf_regressor_model.pkl")

y_reg_pred = rf_regressor.predict(X_reg_test)
r2 = r2_score(y_reg_test, y_reg_pred)

X_clf_train, X_clf_test, y_clf_train, y_clf_test = train_test_split(
    X_clf_imputed, y_clf, test_size=0.2, random_state=42, stratify=y_clf
)

rf_classifier = RandomForestClassifier(random_state=42, class_weight="balanced")
rf_classifier.fit(X_clf_train, y_clf_train)

joblib.dump(rf_classifier, "rf_classifier_model.pkl")

print(f"Accuracy: {r2 * 100:.2f}%")
