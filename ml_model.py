import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from database import get_connection

def load_data():
    conn = get_connection()
    df = pd.read_sql("SELECT year, department FROM students", conn)
    conn.close()

    # Encode department
    df["department"] = df["department"].astype("category").cat.codes

    # Fake target for demo (0 = low risk, 1 = high risk)
    df["risk"] = df["year"].apply(lambda x: 1 if x <= 2 else 0)

    return df

def train_model():
    df = load_data()
    X = df[["year", "department"]]
    y = df["risk"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

    model = DecisionTreeClassifier()
    model.fit(X_train, y_train)

    acc = model.score(X_test, y_test)
    print(f"\n🤖 ML Model Accuracy: {acc * 100:.2f}%")

    return model
