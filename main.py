import os
import requests
from dotenv import load_dotenv
from datetime import datetime
import locale

locale.setlocale(locale.LC_TIME, 'ru_RU.UTF-8')

load_dotenv()

API_KEY = os.getenv('API_KEY')
BASE_URL = 'https://calendarific.com/api/v2/holidays'

params = {
    'api_key': API_KEY,
    'country': 'US',
    'year': 2025
}

response = requests.get(BASE_URL, params=params)
holidays_data = response.json()

holidays_list = holidays_data['response']['holidays']
for holiday in holidays_list:
    iso_date = holiday['date']['iso']
    date_obj = datetime.strptime(iso_date, '%Y-%m-%d')
    formatted_date = date_obj.strftime('%-d %B')
    name = holiday['name']
    description = holiday['description']
    print(f"Дата: {formatted_date}\nНазвание праздника: {name}\nОписание: {description}\n" + "-" * 50)