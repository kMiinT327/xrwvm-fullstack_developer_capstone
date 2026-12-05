# Uncomment the imports below before you add the function code
# import requests
import os
from dotenv import load_dotenv

load_dotenv()

backend_url = os.getenv(
    'backend_url', default="http://localhost:3030")
sentiment_analyzer_url = os.getenv(
    'sentiment_analyzer_url',
    default="http://localhost:5050/")

# def get_request(endpoint, **kwargs):
# Add code for get requests to back end

# def analyze_review_sentiments(text):
# request_url = sentiment_analyzer_url+"analyze/"+text
# Add code for retrieving sentiments

# def post_review(data_dict):
# Add code for posting review

import requests

def get_request(endpoint, **kwargs):
    url = backend_url.rstrip("/") + "/" + endpoint.lstrip("/")
    response = requests.get(url, params=kwargs, timeout=15)
    response.raise_for_status()
    return response.json()

def post_review(data_dict):
    url = backend_url.rstrip("/") + "/insert_review"
    response = requests.post(url, json=data_dict, timeout=15)
    response.raise_for_status()
    return response.json()

