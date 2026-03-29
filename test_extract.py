# To test extract.py


# from extract import extract_data

# data = extract_data()

# print("First 2 records:")
# print(data[:2])

# To test transform.py

# from extract import extract_data
# from transform import transform_data

# data = extract_data()

# df = transform_data(data)

# print(df.head())

from extract import extract_data
from transform import transform_data
from load import load_data

data = extract_data()

df = transform_data(data)

load_data(df)