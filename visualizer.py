import pandas as pd
import matplotlib.pyplot as plt


def create_charts(df):
    df = df.copy()

    for col in ["weekly_self_study_hours", "absence_days"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
            df[col] = df[col].fillna(df[col].median())

    # -------------------------------
    # 1. Gender Distribution (Pie Chart)
    # -------------------------------
    plt.figure(figsize=(6, 6))

    df["gender"].value_counts().plot(
        kind="pie",
        colors=["skyblue", "lightcoral"],
        autopct="%1.1f%%",
        startangle=90,
        shadow=True
    )

    plt.title("Gender Distribution", fontsize=16)
    plt.ylabel("")
    plt.legend(title="Gender", loc="upper right")
    plt.tight_layout()
    plt.savefig("charts/gender_pie_chart.png")
    plt.close()

    # -------------------------------
    # 2. Average Weekly Study Hours by Gender (Bar Chart)
    # -------------------------------
    avg_hours = df.groupby("gender")["weekly_self_study_hours"].mean()

    plt.figure(figsize=(7, 5))

    avg_hours.plot(
        kind="bar",
        color=["skyblue", "lightcoral"],
        width=0.6
    )

    plt.title("Average Weekly Study Hours by Gender", fontsize=15)
    plt.xlabel("Gender")
    plt.ylabel("Average Study Hours")
    plt.grid(axis="y")
    plt.tight_layout()
    plt.savefig("charts/study_hours_by_gender.png")
    plt.close()

    # -------------------------------
    # 3. Weekly Study Hours Distribution (Histogram)
    # -------------------------------
    plt.figure(figsize=(7, 5))

    plt.hist(
        df["weekly_self_study_hours"],
        bins=10,
        color="green",
        edgecolor="black"
    )

    plt.title("Weekly Study Hours Distribution")
    plt.xlabel("Weekly Study Hours")
    plt.ylabel("Number of Students")
    plt.grid(axis="y")
    plt.tight_layout()
    plt.savefig("charts/study_hours_histogram.png")
    plt.close()

    # -------------------------------
    # 4. Study Hours vs Absence Days (Scatter Plot)
    # -------------------------------
    plt.figure(figsize=(7, 5))

    plt.scatter(
        df["weekly_self_study_hours"],
        df["absence_days"],
        color="purple",
        alpha=0.7,
        s=50
    )

    plt.title("Study Hours vs Absence Days")
    plt.xlabel("Weekly Study Hours")
    plt.ylabel("Absence Days")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("charts/study_vs_absence.png")
    plt.close()

    # -------------------------------
    # 5. Top 10 Career Aspirations (Bar Chart)
    # -------------------------------
    plt.figure(figsize=(10, 6))

    df["career_aspiration"].value_counts().head(10).plot(
        kind="bar",
        color="orange"
    )

    plt.title("Top 10 Career Aspirations")
    plt.xlabel("Career Aspiration")
    plt.ylabel("Number of Students")
    plt.xticks(rotation=45)
    plt.grid(axis="y")
    plt.tight_layout()
    plt.savefig("charts/top_career_aspirations.png")
    plt.close()

    print("All charts saved successfully in the 'charts' folder.")