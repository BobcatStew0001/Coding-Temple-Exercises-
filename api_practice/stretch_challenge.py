import requests
from typing import Optional, Dict
import openmeteo_requests
import pandas as pd
import requests_cache
from retry_requests import retry

httpbin_url = "https://httpbin.org"
h_endpoints = "/image/png"
full_httpbin = httpbin_url + h_endpoints
weather_url = "https://api.open-meteo.com/v1/forecast"
params = {
	"latitude": 32.269718,
	"longitude": -89.992447,
	"hourly": "temperature_2m",
	"current": "temperature_2m",
}
# def get_image(full_httpbin):
# 	response = requests.get(full_httpbin)
# 	with open('comic.png', 'wb') as f:
# 		f.write(response.content) 

def get_weather(weather_url, params=params):
	response = requests.get(weather_url, params = params)
	response.raise_for_status()
	weather_data = response.json()
	return weather_data
	

weather = get_weather(weather_url, params=params)
temperature = weather["current"]["temperature_2m"]
unit = weather["current_units"]["temperature_2m"]

print(f"Current temperature: {temperature}{unit}")
