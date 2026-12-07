import csv
import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

FILENAME = "study_log.csv"


class StudySession:
    def __init__(self, day, subject, minutes):
        self.day = int(day)
        self.subject = subject.strip()
        self.minutes = int(minutes)

    def to_row(self):
        return [self.day, self.subject, self.minutes]


def add_session():
    try:
        day = int(input("Enter day (1=Mon to 7=Sun): "))
        if day < 1 or day > 7:
            print("Error: Day must be a number between 1 and 7.")
            return

        subject = input("Enter subject: ").strip()
        if not subject:
            print("Error: Subject cannot be empty.")
            return

        minutes = int(input("Enter minutes studied (positive whole number): "))
        if minutes <= 0:
            print("Error: Minutes studied must be a positive whole number.")
            return

        session = StudySession(day, subject, minutes)
        file_exists = os.path.isfile(FILENAME)

        with open(FILENAME, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if not file_exists:
                writer.writerow(["day", "subject", "minutes"])
            writer.writerow(session.to_row())

        print("Study session added successfully!")

    except ValueError:
        print("Error: Invalid input. Please enter whole numbers for day and minutes.")


def view_sessions():
    try:
        with open(FILENAME, mode="r", encoding="utf-8") as file:
            reader = csv.reader(file)
            rows = list(reader)

        if len(rows) <= 1:
            print("No saved study sessions found.")
            return

        print("\n--- Saved Study Sessions ---")
        for i, row in enumerate(rows):
            if len(row) < 3:
                continue
            if i == 0:
                print(f"{row[0]:<5} | {row[1]:<18} | {row[2]:<8}")
                print("-" * 38)
            else:
                print(f"{row[0]:<5} | {row[1]:<18} | {row[2]:<8}")

    except FileNotFoundError:
        print(f"Error: '{FILENAME}' was not found. Please add a session or check the file.")


def show_summary():
    try:
        df = pd.read_csv(FILENAME)
        if df.empty or len(df) == 0:
            print("No data available in CSV to summarize.")
            return

        df["minutes"] = pd.to_numeric(df["minutes"], errors="coerce")
        df = df.dropna(subset=["minutes"])
        if df.empty:
            print("No valid minutes data found.")
            return

        minutes_arr = df["minutes"].to_numpy()
        total_mins = np.sum(minutes_arr)
        avg_mins = np.mean(minutes_arr)
        max_mins = np.max(minutes_arr)

        print("\n--- Study Time Analysis ---")
        print(f"Total Study Time : {total_mins} minutes")
        print(f"Average Session  : {avg_mins:.2f} minutes")
        print(f"Longest Session  : {max_mins} minutes")

        print("\nTotal Minutes by Subject:")
        by_subject = df.groupby("subject")["minutes"].sum()
        print(by_subject.to_string())

        print("\nTotal Minutes by Day:")
        by_day = df.groupby("day")["minutes"].sum().sort_index()
        print(by_day.to_string())

    except FileNotFoundError:
        print(f"Error: '{FILENAME}' was not found. Cannot generate summary.")


def display_charts():
    try:
        df = pd.read_csv(FILENAME)
        if df.empty or len(df) == 0:
            print("No data available in CSV to plot charts.")
            return

        df["minutes"] = pd.to_numeric(df["minutes"], errors="coerce")
        df["day"] = pd.to_numeric(df["day"], errors="coerce")
        df = df.dropna(subset=["minutes", "day"])
        if df.empty:
            print("No valid numeric data found for plotting.")
            return

        # Chart 1: Bar chart of total minutes by subject
        by_subject = df.groupby("subject")["minutes"].sum()
        plt.figure(figsize=(8, 5))
        plt.bar(by_subject.index, by_subject.values, color="skyblue", edgecolor="navy")
        plt.title("Total Study Minutes by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Total Minutes")
        plt.xticks(rotation=15)
        plt.tight_layout()
        plt.savefig("subject_bar_chart.png")
        plt.show()

        # Chart 2: Line chart of total minutes by day (in day order)
        by_day = df.groupby("day")["minutes"].sum().sort_index()
        plt.figure(figsize=(8, 5))
        plt.plot(by_day.index, by_day.values, marker="o", color="green", linewidth=2)
        plt.title("Total Study Minutes by Day")
        plt.xlabel("Day of Week (1 = Mon, 7 = Sun)")
        plt.ylabel("Total Minutes")
        plt.xticks(by_day.index)
        plt.grid(True, linestyle="--", alpha=0.5)
        plt.tight_layout()
        plt.savefig("day_line_chart.png")
        plt.show()

        print("Charts displayed and saved as 'subject_bar_chart.png' and 'day_line_chart.png'.")

    except FileNotFoundError:
        print(f"Error: '{FILENAME}' was not found. Cannot display charts.")


def main():
    while True:
        print("\n=== Weekly Study Time Tracker ===")
        print("1. Add a session")
        print("2. View saved sessions")
        print("3. Show summary")
        print("4. Display charts")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            display_charts()
        elif choice == "5":
            print("Exiting Weekly Study Time Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()