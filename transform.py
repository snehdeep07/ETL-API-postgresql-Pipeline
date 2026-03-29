import pandas as pd

def transform_data(data):

    # Convert API JSON to DataFrame
    df = pd.DataFrame(data)

    # Rename column for better database naming
    df.rename(columns={"userId": "user_id"}, inplace=True)

    # Remove duplicates
    df.drop_duplicates(inplace=True)

    # Handle missing values
    df.fillna("N/A", inplace=True)

    print("Data transformed successfully!")

    return df