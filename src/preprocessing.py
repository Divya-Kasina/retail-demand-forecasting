def preprocess(train, test, stores, oil, holidays):
    train = train.merge(stores, on="store_nbr", how="left")
    test = test.merge(stores, on="store_nbr", how="left")

    train = train.merge(oil, on="date", how="left")
    test = test.merge(oil, on="date", how="left")

    train = train.merge(holidays, on="date", how="left")
    test = test.merge(holidays, on="date", how="left")

    train["dcoilwtico"].fillna(method="ffill", inplace=True)
    test["dcoilwtico"].fillna(method="ffill", inplace=True)

    return train, test