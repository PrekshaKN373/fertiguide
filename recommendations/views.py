from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.conf import settings
from .crop_details import crops
from .models import Agriculturist, Testimonial
from .forms import AgriculturistForm
import requests
import pickle
import pandas as pd









# -------------------------
# Load ML Model Files
# -------------------------
import os
import pickle
import pandas as pd
from django.conf import settings

# Load ML files
MODEL_PATH = os.path.join(settings.BASE_DIR, 'ml_models')

model = pickle.load(open(os.path.join(MODEL_PATH, 'fertilizer_model.pkl'), 'rb'))
scaler = pickle.load(open(os.path.join(MODEL_PATH, 'scaler.pkl'), 'rb'))
encoders = pickle.load(open(os.path.join(MODEL_PATH, 'encoders.pkl'), 'rb'))


# -------------------------
# Home Page
# -------------------------
def home(request):
    testimonials = Testimonial.objects.all().order_by('-created_at')
    return render(request, 'recommendations/home.html', {
        'testimonials': testimonials
    })


# -------------------------
# Recommendation Page
# -------------------------
# -------------------------
# Recommendation Page
# -------------------------
def fertilizer_recommendation(request):
    if request.method == "POST":
        try:
            sample_input = {
                  "Soil_Type": request.POST.get("Soil_Type"),
    "Soil_pH": float(request.POST.get("Soil_pH")),
    "Soil_Moisture": float(request.POST.get("Soil_Moisture")),
    "Organic_Carbon": float(request.POST.get("Organic_Carbon")),
    "Electrical_Conductivity": float(request.POST.get("Electrical_Conductivity")),
    "Nitrogen_Level": float(request.POST.get("Nitrogen_Level")),
    "Phosphorus_Level": float(request.POST.get("Phosphorus_Level")),
    "Potassium_Level": float(request.POST.get("Potassium_Level")),
    "Temperature": float(request.POST.get("Temperature")),
    "Humidity": float(request.POST.get("Humidity")),
    "Rainfall": float(request.POST.get("Rainfall")),
    "Crop_Type": request.POST.get("Crop_Type"),
    "Crop_Growth_Stage": request.POST.get("Crop_Growth_Stage"),
    "Season": request.POST.get("Season"),
    "Irrigation_Type": request.POST.get("Irrigation_Type"),
    "Previous_Crop": request.POST.get("Previous_Crop"),
    "Region": request.POST.get("Region"),
    "Fertilizer_Used_Last_Season": float(request.POST.get("Fertilizer_Used_Last_Season")),
    "Yield_Last_Season": float(request.POST.get("Yield_Last_Season")),
            }

            # Convert to DataFrame
            input_df = pd.DataFrame([sample_input])

            # ---------------------------
            # SAFE ENCODING
            # ---------------------------
            for col in input_df.columns:
                if col in encoders and col != "Recommended_Fertilizer":
                    value = input_df[col].iloc[0]

                    if value in encoders[col].classes_:
                        input_df[col] = encoders[col].transform(input_df[col])
                    else:
                        input_df[col] = 0  # fallback if unseen value

            # ---------------------------
            # SCALE INPUT
            # ---------------------------
            input_scaled = scaler.transform(input_df)

            # ---------------------------
            # PREDICT
            # ---------------------------
            prediction = model.predict(input_scaled)

            # Decode prediction
            result = encoders["Recommended_Fertilizer"].inverse_transform(prediction)

            return render(
                request,
                "recommendations/recommendation_result.html",
                {"result": result[0]}
            )

        except Exception as e:
            return render(
                request,
                "recommendations/recommendation_result.html",
                {"result": f"Error: {str(e)}"}
            )

    return render(request, "recommendations/recommendation.html", {
    "soil_types": encoders["Soil_Type"].classes_,
    "crop_types": encoders["Crop_Type"].classes_,
    "growth_stages": encoders["Crop_Growth_Stage"].classes_,
    "seasons": encoders["Season"].classes_,
    "irrigations": encoders["Irrigation_Type"].classes_,
    "previous_crops": encoders["Previous_Crop"].classes_,
    "regions": encoders["Region"].classes_,
})


# -------------------------
# Season Wise Page
# -------------------------
def season_wise(request):
    return render(request, "recommendations/season_wise.html")


# -------------------------
# Crop Guide
# -------------------------
@login_required
def crop_guide(request):
    crop_types = ["Vegetable", "Fruit", "Flower"]
    return render(request, 'recommendations/crop_guide.html', {
        'crops': crops,
        'crop_types': crop_types
    })


# -------------------------
# Weather
# -------------------------
def weather_view(request):
    city = request.GET.get('city', 'Bangalore')
    API_KEY = settings.OPENWEATHER_API_KEY
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    weather_data = None
    error = None

    try:
        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            weather_data = {
                'city': data['name'],
                'temperature': data['main']['temp'],
                'description': data['weather'][0]['description'].title(),
                'icon': data['weather'][0]['icon'],
                'humidity': data['main']['humidity'],
                'wind_speed': data['wind']['speed'],
            }
        else:
            error = data.get('message', 'City not found or API error.')

    except Exception as e:
        error = "Error fetching weather data: " + str(e)

    return render(request, 'recommendations/weather.html', {
        'weather': weather_data,
        'error': error
    })


# -------------------------
# Agriculturists
# -------------------------
def agriculturists_view(request):
    agriculturists = Agriculturist.objects.order_by('-date_joined')

    if request.method == 'POST':
        form = AgriculturistForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('agriculturists')
    else:
        form = AgriculturistForm()

    return render(request, 'recommendations/agriculturists.html', {
        'agriculturists': agriculturists,
        'form': form
    })


from .models import MandiPrice

def mandi_prices_view(request):
    prices = MandiPrice.objects.order_by('-created_at')[:50]
    return render(request, "recommendations/mandi_prices.html", {
        "prices": prices
    })


import requests
from django.shortcuts import render   # Make sure this is already imported
from django.shortcuts import render
import requests

def vegetable_prices(request):

    API_KEY = "579b464db66ec23bdd0000018b6c1e2ad9c14c9a578778ca8cc2532f"
    RESOURCE_ID = "9ef84268-d588-465a-a308-a864a43d0070"

    url = f"https://api.data.gov.in/resource/{RESOURCE_ID}?api-key={API_KEY}&format=json&limit=50"

    response = requests.get(url)
    data = response.json()

    records = data.get("records", [])

    return render(request, "recommendations/vegetable_prices.html", {
        "prices": records
    })



