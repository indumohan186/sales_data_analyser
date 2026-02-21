def calculate_total_sales(df):
    return df["Sales"].sum()

def calculate_average_sales(df):
    return df["Sales"].mean()

def calculate_best_month(df):
    return df.loc[df["Sales"].idxmax()]