import pandas as pd

def load_data():
    train = pd.read_csv(r"C:\Users\d04iv\OneDrive\Desktop\retail\data\train.csv", parse_dates=["date"])
    test = pd.read_csv(r"C:\Users\d04iv\OneDrive\Desktop\retail\data\test.csv", parse_dates=["date"])
    stores = pd.read_csv(r"C:\Users\d04iv\OneDrive\Desktop\retail\data\stores.csv")
    oil = pd.read_csv(r"C:\Users\d04iv\OneDrive\Desktop\retail\data\oil.csv", parse_dates=["date"])
    holidays = pd.read_csv(r"C:\Users\d04iv\OneDrive\Desktop\retail\data\holidays_events.csv", parse_dates=["date"])

    return train, test, stores, oil, holidays