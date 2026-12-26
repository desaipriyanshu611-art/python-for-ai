import requests
from datetime import datetime ,timedelta
import pandas as pd
today=datetime.now()
#%%
week=today - timedelta(days=7)
print(week)
end_date=today.strftime("%Y-%m-%d")
start_date=week.strftime("%Y-%m-%d")
latitude=input("enter the latitude:")
longitude=input("enter the longitude:")

url=f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&daily=temperature_2m_max,temperature_2m_min&start_date={start_date}&end_date={end_date}&timezone=Asia/Kolkata"
response=requests.get(url)
data=response.json()
daily=data["daily"]
#%%
df=pd.DataFrame({
    "Dates":daily["time"],
    "Max_temp":daily["temperature_2m_max"],
    "Min_temp":daily["temperature_2m_min"]
})
#%%
print(data)
print(df)