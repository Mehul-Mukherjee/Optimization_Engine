import pandas as pd

def export_to_csv(data, filename="results.csv"):
    df = pd.DataFrame([data])
    df.to_csv(filename, index=False)
    return filename