from django.shortcuts import render
from django.http import HttpResponse
from django.http import JsonResponse
from app.models import Register

import sys
import os
import pickle
import warnings
import pandas as pd
import joblib
from django.conf import settings

sys.getdefaultencoding()

flag = False  # Use a boolean flag instead of 0
query = ""
warnings.filterwarnings("ignore")


# Create your views here.
def openHome(request):
    return render(request, "index.html")


def openHome1(request):
    return render(request, "index1.html")


def signin(request):
    return render(request, "signin.html")


def signup(request):
    return render(request, "signup.html")

def webLogin(request):
    if Register.objects.filter(
        rg_email=request.POST["txtEmail"],
        rg_password=request.POST["txtPassword"],
    ).count():
        request.session["web_email"] = request.POST["txtEmail"]
        return HttpResponse("1")
    else:
        return HttpResponse("0")

def webLogout(request):
    del request.session["web_email"]
    return render(request, "web/index.html")

def newRegister(request):
    if Register.objects.filter(
        rg_email=request.POST["txtEmail"], rg_mobile=request.POST["txtMobileNo"]
    ).count():
        return HttpResponse("10")
    else:
        lclID = Register.objects.count()
        status = "0"
        lclNewID = lclID + 1

        Register.objects.create(
            rg_id=lclNewID,
            rg_name=request.POST["txtName"],
            rg_mobile=request.POST["txtMobileNo"],
            rg_email=request.POST["txtEmail"],
            rg_password=request.POST["txtPassword"],
        )

        return HttpResponse("0")


def predict(request):
    print("HI")
    # try:
    data = {
        "age": [int(request.POST["txtAge"])],
        "sex": [int(request.POST["selGender"])],
        "cp": [int(request.POST["selChestPainType"])],
        "trestbps": [int(request.POST["txtBP"])],
        "chol": [int(request.POST["txtCholesterol"])],
        "fbs": [int(request.POST["selFBS"])],
        "restecg": [int(request.POST["selECG"])],
        "thalach": [int(request.POST["txtHeartRate"])],
        "exang": [int(request.POST["selExercise"])],
        "oldpeak": [float(request.POST["selSTDepression"])],
        "slope": [int(request.POST["selSlopeST"])],
        "ca": [int(request.POST["selVessels"])],
        "thal": [int(request.POST["selThallium"])],
        "num": [1],
    }

    test_data = pd.DataFrame(data)

    # Load the trained models
    model_path1 = os.path.join(settings.STATICFILES_DIRS[0], "rf_regressor_model.pkl")
    rf_regressor = joblib.load(model_path1)
    model_path2 = os.path.join(settings.STATICFILES_DIRS[0], "rf_classifier_model.pkl")
    rf_classifier = joblib.load(model_path2)

    if hasattr(rf_classifier, "feature_names_in_"):
        expected_features = list(rf_classifier.feature_names_in_)
    else:
        expected_features = [
            "age", "sex", "cp", "trestbps", "chol", "fbs",
            "restecg", "thalach", "exang", "oldpeak", "slope",
            "ca", "thal", "num",
        ]

    test_data = test_data.reindex(columns=expected_features, fill_value=0)

    for col in test_data.columns:
        try:
            test_data[col] = pd.to_numeric(test_data[col])
        except Exception:
            pass

    predicted_mortality_rate = rf_regressor.predict(test_data)
    predicted_classification_raw = rf_classifier.predict(test_data)

    classification_mapping = {
        0: "No Heart Disease",
        1: "Coronary Artery Disease",
        2: "Heart Failure",
        3: "Arrhythmias",
        4: "Valvular Heart Disease",
        5: "Cardiomyopathy",
        6: "Congenital Heart Disease",
        7: "Pericarditis",
        8: "Myocarditis",
        9: "Hypertensive Heart Disease",
        10: "Rheumatic Heart Disease",
    }
    predicted_classification = [
        classification_mapping.get(int(cls), str(cls)) for cls in predicted_classification_raw
    ]

    out = test_data.copy()
    if "age" not in out.columns:
        out["age"] = pd.Series([int(request.POST["txtAge"])])
    out["predicted_mortality_rate"] = predicted_mortality_rate
    out["predicted_classification"] = predicted_classification

    result_data = out[["age", "predicted_mortality_rate", "predicted_classification"]]
    result_json = result_data.to_dict(orient="records")
    return JsonResponse(result_json, safe=False)

    # except Exception as ex:
    #     print("Error")