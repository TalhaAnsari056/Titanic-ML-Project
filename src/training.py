from sklearn.ensemble import RandomForestClassifier


def train_random_forest(
        X_train,
        y_train):

    rf = RandomForestClassifier(
        n_estimators=500,
        max_depth=10,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42
    )

    rf.fit(
        X_train,
        y_train
    )

    return rf