import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

ANSWER_FILE = "Answers.txt"

#Read data from answers.txt
def get_data():
    if os.path.exists(ANSWER_FILE):
        try:
            df = pd.read_csv(ANSWER_FILE, sep='\t')
            df.columns = df.columns.str.strip()
            if 'Percentage' in df.columns:
                df['Pct_Num'] = df['Percentage'].str.replace('%', '').astype(float)
            return df
        except:
            st.error("Error reading Answers.txt")
            return None
    return None

#Printing stats in the terminal also (matrix quiz result also displayed in terminal)
def print_terminal_stats(df):
    try:
        print(df.drop(columns=['Pct_Num'], errors='ignore').to_string(index=False))
    except:
        pass

    scores = df['Score']
    pct = df['Pct_Num']
    print("\n")
    print("Highest Score:", int(scores.max()))
    print("Lowest Score:", int(scores.min()))
    print("Mean Score:", round(scores.mean(), 2))
    print("Median Score:", scores.median())
    try:
        print("Mode Score:", int(scores.mode()[0]))
    except:
        print("Mode Score: -")

    print("\n")

    print("Highest Percentage:", pct.max())
    print("Lowest Percentage:", pct.min())
    print("Mean Percentage:", round(pct.mean(), 2))
    print("Median Percentage:", pct.median())
    try:
        print("Mode Percentage:", pct.mode()[0])
    except:
        print("Mode Percentage: -")
    print("\n")


st.title("Statistical Analytics")

df = get_data()

if df is not None and not df.empty:
    print_terminal_stats(df)

    #Shows 2 bar charts for total scores of each participant and percentage score
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8, 4))

    ax1.bar(df['Name'], df['Score'], color='#3498db', edgecolor='black', alpha=0.8)
    ax1.set_title("Score per Participant", fontsize=10)
    ax1.set_ylabel("Score", fontsize=9)
    ax1.set_ylim(0, 5)
    ax1.tick_params(labelsize=8)

    ax2.bar(df['Name'], df['Pct_Num'], color='#e67e22', edgecolor='black', alpha=0.8)
    ax2.set_title("Percentage Score", fontsize=10)
    ax2.set_ylabel("Percentage (%)", fontsize=9)
    ax2.set_ylim(0, 110)
    ax2.tick_params(labelsize=8)

    plt.tight_layout()
    st.pyplot(fig)

    st.divider()
    # Shows table in the GUI
    st.subheader("Statistics")
    mean_score = round(df['Score'].mean(), 2)
    median_score = df['Score'].median()
    try:
        mode_score = int(df['Score'].mode()[0])
    except:
        mode_score = "-"
    highest_score = int(df['Score'].max())
    lowest_score = int(df['Score'].min())

    mean_pct = round(df['Pct_Num'].mean(), 2)
    median_pct = df['Pct_Num'].median()
    try:
        mode_pct = df['Pct_Num'].mode()[0]
    except:
        mode_pct = "-"
    highest_pct = df['Pct_Num'].max()
    lowest_pct = df['Pct_Num'].min()

    summary_data = {
        "Metric": ["Mean", "Median", "Mode", "Highest", "Lowest"],
        "Score": [mean_score, median_score, mode_score, highest_score, lowest_score],
        "Percentage": [mean_pct, median_pct, mode_pct, highest_pct, lowest_pct]
    }

    st.dataframe(pd.DataFrame(summary_data), use_container_width=True, hide_index=True)

    #Visualization of average score
    avg = df['Score'].mean()
    fig_avg, ax = plt.subplots()
    ax.bar(df['Name'], df['Score'], color='#3498db', edgecolor='black')
    ax.axhline(avg, color='red', linestyle='--', label=f'Average = {avg:.2f}')
    ax.set_xlabel("Students")
    ax.set_ylabel("Score")
    ax.set_title("Average Score")
    ax.legend()
    st.pyplot(fig_avg)

    #Visualization of Median score
    median_score = df['Score'].median()
    fig_median, ax = plt.subplots()
    ax.bar(df['Name'], df['Score'], color="#1abc9c", edgecolor="black")
    ax.axhline(median_score, color="blue", linestyle="--", linewidth=2, label=f"Median = {median_score}")
    ax.set_title("Median Score")
    ax.set_xlabel("Students")
    ax.set_ylabel("Score")
    ax.legend()
    st.pyplot(fig_median)

    #Visualization of Mean score
    avg = df['Score'].mean()
    fig_avg2, ax = plt.subplots()
    ax.bar(df['Name'], df['Score'], color="#fd9902", edgecolor='black')
    ax.axhline(avg, color='red', linestyle='--', label=f'Average = {avg:.2f}')
    ax.set_xlabel("Students")
    ax.set_ylabel("Score")
    ax.set_title("Mean Score")
    ax.legend()
    st.pyplot(fig_avg2)

else:
    st.info("No data found in Answers.txt. Please complete the quiz first.")