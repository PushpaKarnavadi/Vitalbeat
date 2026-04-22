from django.shortcuts import render
from django.http import HttpResponse
import sys
import warnings
from .data_provider import GetStandardScalarForHeart
from .data_provider import GetAllClassifiersForHeart

sys.getdefaultencoding()

flag = False  # Use a boolean flag instead of 0
query = ""
warnings.filterwarnings("ignore")


# Create your views here.
def openHome(request):
    return render(request, "heart_disease_prediction.html")


def predict(request):
    # predicted = False
    # predictions = {}

    # features = [
    #     [
    #         request.POST["txtAge"],
    #         request.POST["selGender"],
    #         request.POST["selChestPainType"],
    #         request.POST["txtBP"],
    #         request.POST["txtCholesterol"],
    #         request.POST["selFBS"],
    #         request.POST["selECG"],
    #         request.POST["txtHeartRate"],
    #         request.POST["selExercise"],
    #         float(request.POST["selSTDepression"]),
    #         request.POST["selSlopeST"],
    #         request.POST["selVessels"],
    #         request.POST["selThallium"],
    #     ]
    # ]
    # standard_scalar = GetStandardScalarForHeart()
    # features = standard_scalar.transform(features)
    # (KNNClassifier,) = GetAllClassifiersForHeart()

    # predictions = {
    #     "KNN": str(KNNClassifier.predict(features)[0]),
    # }

    predicted = False
    predictions = {}

    features = [
        [
            request.POST["txtAge"],
            request.POST["selGender"],
            request.POST["selChestPainType"],
            request.POST["txtBP"],
            request.POST["txtCholesterol"],
            request.POST["selFBS"],
            request.POST["selECG"],
            request.POST["txtHeartRate"],
            request.POST["selExercise"],
            float(request.POST["selSTDepression"]),
            request.POST["selSlopeST"],
            request.POST["selVessels"],
            request.POST["selThallium"],
        ]
    ]

    # Assuming 'standard_scalar' is your StandardScaler instance and 'GetAllClassifiersForHeart' gets all classifiers
    standard_scalar = GetStandardScalarForHeart()
    features = standard_scalar.transform(features)
    (KNNClassifier,) = GetAllClassifiersForHeart()

    heart_disease_prediction = KNNClassifier.predict(features)[
        0
    ]  # Prediction for heart disease
    mortality_rate_prediction = (
        0.10 if heart_disease_prediction == 1 else 0
    )  # Set mortality rate based on heart disease prediction

    predictions = {
        "Heart Disease": str(heart_disease_prediction),
        "Mortality Rate": str(mortality_rate_prediction),
    }

    print(predictions)

    return HttpResponse(predictions)
