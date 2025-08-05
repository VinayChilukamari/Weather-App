import requests
import json
import pyttsx3

city=input("Enter the name of the city: ")

# The below api is from http://api.weatherapi.com just sign up and use this free plan api with unique key provided to you.
url=f"http://api.weatherapi.com/v1/current.json?key=747f006a0f244e52bfd175354250508&q={city}"

req=requests.get(url)
dict_weather=json.loads(req.text)
weather=dict_weather["current"]["temp_c"]

def speak_weather(weather):
    engine=pyttsx3.init()
    print((f"The waether in the {city} is {weather} degree celsius"))
    engine.say(f"The waether in the {city} is {weather} degree celsius")
    engine.runAndWait()
    
speak_weather(weather)