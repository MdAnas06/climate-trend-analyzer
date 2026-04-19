def add_time_features(df):
    print("\n⚙️ Adding time-based features...")

    # Extract components
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    df['day'] = df['date'].dt.day

    print("✅ Time features added")

    return df


def add_season_feature(df):
    print("\n🌦️ Adding season feature...")

    def get_season(month):
        if month in [12, 1, 2]:
            return "Winter"
        elif month in [3, 4, 5]:
            return "Summer"
        elif month in [6, 7, 8, 9]:
            return "Monsoon"
        else:
            return "Post-Monsoon"

    df['season'] = df['month'].apply(get_season)

    print("✅ Season feature added")

    return df