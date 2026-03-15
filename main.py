import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

cc_fraud_file_path = os.path.join(os.getenv("DATA_PATH"), "creditcard.csv")

df = pd.read_csv(cc_fraud_file_path)
print(df.shape)

print(df.head())

