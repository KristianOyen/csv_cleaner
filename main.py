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

def clean_number(df, column):
    df[column] = (
        df[column]
        .str.replace("$", "", regex=False)
            


def save_csv(df, path):
    df.to_csv(path, index=False)

df = load_csv("messy_sales.csv")
df = clean_headers(df)
save_csv(df, "clean_sales.csv")

print(df)
