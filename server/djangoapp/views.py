# Uncomment the required imports before adding the code

# from django.shortcuts import render
# from django.http import HttpResponseRedirect, HttpResponse
# from django.contrib.auth.models import User
# from django.shortcuts import get_object_or_404, render, redirect
# from django.contrib.auth import logout
# from django.contrib import messages
# from datetime import datetime

from django.http import JsonResponse
from django.contrib.auth import login, authenticate
import logging
import json
from django.views.decorators.csrf import csrf_exempt
# from .populate import initiate


# Get an instance of a logger
logger = logging.getLogger(__name__)


# Create your views here.

# Create a `login_request` view to handle sign in request
@csrf_exempt
def login_user(request):
    # Get username and password from request.POST dictionary
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']
    # Try to check if provide credential can be authenticated
    user = authenticate(username=username, password=password)
    data = {"userName": username}
    if user is not None:
        # If user is valid, call login method to login current user
        login(request, user)
        data = {"userName": username, "status": "Authenticated"}
    return JsonResponse(data)

# Create a `logout_request` view to handle sign out request
# def logout_request(request):
# ...

# Create a `registration` view to handle sign up request
# @csrf_exempt
# def registration(request):
# ...

# # Update the `get_dealerships` view to render the index page with
# a list of dealerships
# def get_dealerships(request):
# ...

# Create a `get_dealer_reviews` view to render the reviews of a dealer
# def get_dealer_reviews(request,dealer_id):
# ...

# Create a `get_dealer_details` view to render the dealer details
# def get_dealer_details(request, dealer_id):
# ...

# Create a `add_review` view to submit a review
# def add_review(request):
# ...

from django.contrib.auth import logout

def logout_request(request):
    if request.user.is_authenticated:
        username = request.user.username
        logout(request)
        return JsonResponse({
            "userName": username,
            "status": "Logged out"
        })
    return JsonResponse({
        "status": "Not authenticated"
    }, status=401)

from .restapis import get_request
import requests

def get_dealer_reviews(request, dealer_id):
    try:
        reviews = get_request(
            f"/fetchReviews/dealer/{dealer_id}"
        )
        return JsonResponse({
            "status": 200,
            "reviews": reviews
        })
    except requests.RequestException:
        return JsonResponse({
            "status": 502,
            "error": "Unable to fetch dealer reviews"
        }, status=502)

def get_dealerships(request):
    try:
        dealerships = get_request("/fetchDealers")
        return JsonResponse({
            "status": 200,
            "dealers": dealerships
        })
    except requests.RequestException:
        return JsonResponse({
            "status": 502,
            "error": "Unable to fetch dealerships"
        }, status=502)

def get_dealer_details(request, dealer_id):
    try:
        dealer = get_request(f"/fetchDealer/{dealer_id}")
        return JsonResponse({
            "status": 200,
            "dealer": dealer
        })
    except requests.RequestException:
        return JsonResponse({
            "status": 502,
            "error": "Unable to fetch dealer details"
        }, status=502)

def get_dealerships_by_state(request, state):
    try:
        dealerships = get_request(f"/fetchDealers/{state}")
        return JsonResponse({
            "status": 200,
            "dealers": dealerships
        })
    except requests.RequestException:
        return JsonResponse({
            "status": 502,
            "error": "Unable to fetch dealerships by state"
        }, status=502)

from .models import CarMake, CarModel

def get_cars(request):
    cars = []

    for car in CarModel.objects.select_related("car_make").all():
        cars.append({
            "id": car.id,
            "CarMake": car.car_make.name,
            "CarModel": car.name,
            "CarType": car.type,
            "CarYear": car.year
        })

    return JsonResponse({
        "status": 200,
        "CarModels": cars
    })

from .restapis import post_review

def add_review(request):
    if request.method != "POST":
        return JsonResponse({"status": 405}, status=405)

    if not request.user.is_authenticated:
        return JsonResponse({"status": 401}, status=401)

    try:
        data = json.loads(request.body)
        data["name"] = request.user.get_full_name() or request.user.username
        result = post_review(data)
        return JsonResponse({"status": 200, "review": result})
    except (ValueError, requests.RequestException):
        return JsonResponse({"status": 400}, status=400)

