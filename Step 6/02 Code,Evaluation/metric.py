
import pandas as pd


def calculate_metrics(results):

    df = pd.DataFrame(results)

    total_games = len(df)

    if total_games == 0:
        print("No results available.")
        return

    average_score = df["Score"].mean()
    maximum_score = df["Score"].max()
    average_steps = df["Steps"].mean()

    completed_games = (
        df["Reason"] == "board_completed"
    ).sum()

    win_rate = (completed_games / total_games) * 100

    print("\n========== SNAKE AI EVALUATION ==========")

    print("Total Games:", total_games)
    print("Average Score:", round(average_score, 2))
    print("Maximum Score:", maximum_score)
    print("Average Survival Steps:", round(average_steps, 2))
    print("Win Rate:", round(win_rate, 2), "%")

    print("\nGame End Reasons:")
    print(df["Reason"].value_counts())

    print("\n=========================================")

    return {
        "Average Score": average_score,
        "Maximum Score": maximum_score,
        "Average Steps": average_steps,
        "Win Rate": win_rate
    }
