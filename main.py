import pandas as pd
def load_csv(path):
    return df = pd.read_csv(path, sep=None, engine="python", dtype=str)

def clean_headers(df):
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
)
    return df

def save_csv():
    df.to_csv(path, index=False)
