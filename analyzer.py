import pandas as pd

def analyze_data(file_path):
    df = pd.read_csv(file_path)

    print(df.info())
    print(df.isnull().sum())

    # Convert columns that are mostly numeric but were read as text
    for col in df.columns:
        if col == "id" or pd.api.types.is_numeric_dtype(df[col]):
            continue

        converted = pd.to_numeric(df[col], errors="coerce")
        if converted.notna().sum() > 0 and converted.notna().sum() >= len(df) * 0.8:
            df[col] = converted

    # Fill missing IDs with their row index
    df["id"] = df["id"].fillna(pd.Series(df.index, index=df.index))

    # Fill missing numeric values (except id)
    numeric_columns = df.select_dtypes(include="number").columns.drop("id")
    df[numeric_columns] = df[numeric_columns].fillna(df[numeric_columns].median())

    # Fill missing object values with the mode of each column
    object_columns = df.select_dtypes(include="object").columns
    for col in object_columns:
        df[col] = df[col].fillna(df[col].mode()[0])

    # Remove duplicate rows
    df.drop_duplicates(inplace=True)

    print(df.info())
    print(df.describe())

    return df