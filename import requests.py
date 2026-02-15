import pandas as pd 
import requests
from bs4 import BeautifulSoup
import csv

#
df=pd.read_csv(r"D:\my_progect for us exel\data_vd\lmerged_file.csv")
df['views'] = df['views'].astype(str)

df['views'] = df['views'].str.replace(r'\D', '', regex=True)  # يشيل أي حاجة مش رقم

df['views'] = df['views'].str[:10]  # ياخد أول 10 أرقام

df['views'] = pd.to_numeric(df['views'], errors='coerce')

print(df['views'].head(10).dtype)  # Print first 10 values to inspect
