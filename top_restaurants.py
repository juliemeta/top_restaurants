import requests
from rich import print
from rich.markdown import Markdown

city = input("In which city would you like to know the top 3 restaurants to dine at? ")

prompt = f"Provide a list of the three best restaurants in the city of {city} and explain in one brief sentence why I should go there. One of them must be at least vegetarian or preferrably vegan. Go crazy with emojis and do not insert a paragraph before the list of restaurants! Insert a concluding paragraph. Give the list a headline of your choice"
api_key = "c2t7ea4432f52e0o6d402fd54c5bc269"
api_url = f"https://api.shecodes.io/ai/v1/generate?prompt={prompt}&key={api_key}"

response = requests.get(api_url).json()
print(Markdown(response['answer']))
