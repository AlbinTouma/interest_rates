import requests 
import pandas as pd


URL = "https://finansportalen.compricer.se/sparande/ajax?fp-client-id=1654193356.1768568975&fp-session-id=s1768568975&fp-cookie-consent=1%2C2%2C3"
headers = {
        "Accept-Content": "application/json"
        }
multipart_form_data = [   
    ('calculate', (None, 'false')),
    ('debug', (None, '')),
    ('domain', (None, 'finansportalen.compricer.se')),
    ('maxbindtime', (None, '60')),
    ('minbindtime', (None, '0')),
    ('requesttype', (None, 'savings_service')),
    ('sortorder', (None, 'rate')),  # First instance
    ('timetype', (None, 'upto')),
    ('bindtime', (None, '0months')),
    ('sortorder', (None, 'rate')),  # Duplicate instance from curl
    ('show', (None, 'subscriptions')),
    ('mode', (None, 'list'))
]
r = requests.post(URL, files=multipart_form_data)
if not r.status_code == 200:
    print("Erorr")

r = r.json()
r: list[dict] = r.get("Data", {}).get("Result", {}).get("Ok", [])

"""
Parsing dict and saving to df
Goal: Out goal is to clean the array of providers, select only the keys of interest to us.
"""

providers = []
fields = [
        "ProviderId", 
        "ShopId",
        "ProviderName", 
        "SubscriptionName", 
        "RateRange", 
        "RateBindTimeName",
        "NumberOfFreeWithdrawals",
        "DepositGuaranteeInfo",
       
        ]

providers = [
            {k: v[k] for k in fields}
            for v in r 
            if any(k in v for k in fields)
            ]


df = pd.DataFrame.from_records(providers)
df.to_csv('text.csv')

"""
Data Cleaning:
"""
df['RateRange'] = df['RateRange'].apply(lambda x: x.strip("%"))
print(df.head())


#df.to_csv('text.csv')


