import joblib
import xgboost as xgb
import pandas as pd

# ✅ ADD THESE IMPORTS
from src.data_loader import load_data
from src.preprocessing import preprocess
from src.features import create_features


def train_model(X, y):
    model = xgb.XGBRegressor(
        n_estimators=1000,
        learning_rate=0.05,
        max_depth=8
    )
    model.fit(X, y)
    
    joblib.dump(model, "models/model.pkl")
    joblib.dump(X.columns.tolist(), "models/features.pkl")
    return model


# ✅ EXECUTION BLOCK
if __name__ == "__main__":
    print("🚀 Starting training pipeline...")

    train, test, stores, oil, holidays = load_data()
    print("✅ Data loaded")

    train, test = preprocess(train, test, stores, oil, holidays)
    print("✅ Preprocessing done")

    train = create_features(train)
    print("✅ Features created")

    # Drop unwanted columns + encode
    train = train.drop(columns=['locale', 'locale_name', 'description', 'transferred'], errors='ignore')
    train = pd.get_dummies(train)

    X = train.drop(["sales", "date", "id"], axis=1)
    y = train["sales"]

    print("⚙️ Training model...")
    train_model(X, y)

    print("🎉 Model saved successfully!")