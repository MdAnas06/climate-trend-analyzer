import pandas as pd

def preprocess_data(df):
    print("\n🔧 Starting preprocessing...")

    # Convert date column
    df['date'] = pd.to_datetime(df['date'])

    # Sort by date
    df = df.sort_values('date')

    # Reset index
    df = df.reset_index(drop=True)

    # ✅ FIX IS HERE — MUST HAVE ()
    df = df.ffill()

    print("✅ Preprocessing completed")

    return df