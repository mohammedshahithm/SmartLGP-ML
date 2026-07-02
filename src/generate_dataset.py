import numpy as np
import pandas as pd;
from datetime import datetime, timedelta
start_date = datetime(2026,1,1)
dataset=[]
NUM_HOUSES=100
NUM_DAYS=20
TARE_WEIGHT = 15.5
LPG_CAPACITY = 14.2
FULL_WEIGHT = TARE_WEIGHT + LPG_CAPACITY
for house in range(1, NUM_HOUSES + 1):

    house_id = f"H{house:03d}"

    family_size = np.random.randint(2, 7)

    weight = np.random.uniform(FULL_WEIGHT - 0.2, FULL_WEIGHT)
    for day in range(NUM_DAYS):
        current_date = start_date + timedelta(days=day)
        base_usage = family_size * 0.08
        daily_usage = base_usage + np.random.uniform(-0.05, 0.05)
        weight -= daily_usage
        gas_remaining = weight - TARE_WEIGHT
        if gas_remaining <= 0:
            break
        remaining_days = gas_remaining / daily_usage
        temperature = np.random.randint(28,36)
        mq2 = np.random.randint(100,150)
        dataset.append({
            "House_ID": house_id,
            "Date": current_date,
            "Family_Size": family_size,
            "Weight": round(weight, 2),
            "Gas_Remaining": round(gas_remaining, 2),
            "Daily_Usage": round(daily_usage, 2),
            "Temperature": temperature,
            "MQ2": mq2,
            "Remaining_Days": round(remaining_days, 0)
            })
df=pd.DataFrame(dataset)
df.to_csv("data/lpg_dataset.csv", index=False)
print(df.head())
print("\nDataset generated and saved to 'data/lpg_dataset.csv'.")
print(len(df))

