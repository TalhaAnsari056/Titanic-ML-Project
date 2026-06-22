import pandas as pd


def create_features(df):

    df["FamilySize"] = (
        df["SibSp"] +
        df["Parch"] +
        1
    )

    df["IsAlone"] = (
        df["FamilySize"] == 1
    ).astype(int)

    return df