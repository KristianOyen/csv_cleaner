import pandas as pd
def load_csv(path):
    return pd.read_csv(path, sep=None, engine="python", dtype=str)

def clean_headers(df):
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )
    return df

def clean_text(df, column):
    df[column] = (
        df[column]
        .str.split()
        .str.join(" ")
        .str.title()
    )
    return df

def clean_numbers(df, column):
    df[column] = (
        df[column]
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
    )
    df[column] = pd.to_numeric(df[column], errors="coerce")
    return df


def clean_dates(df, column):
    df[column] = (
        df[column]
        .str.strip()
        .str.replace(r"(\d{4})-(\d{2})-(\d{2})", r"\3/\2/\1", regex=True) #english calender
    )
    df[column] = pd.to_datetime(df[column], format= "%d/%m/%Y", errors="coerce")
    return df

def save_csv(df, path):
    df.to_csv(path, index=False)


df = load_csv("messy_sales.csv")
df = clean_headers(df)
df = clean_text(df, "customer_name")
df = clean_text(df, "country")
df = clean_numbers(df, "amount")
df = clean_dates(df, "order_date")
df = df.drop_duplicates()
save_csv(df, "clean_sales.csv")
print(df)
