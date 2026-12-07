<<<<<<< HEAD

# study-time-tracker

# Menu-driven Python application to track weekly study sessions in CSV, compute statistics with NumPy and Pandas, and visualize trends with Matplotlib.

# Weekly Study Time Tracker

## 1. Program Plan

- **Fields:** `day` (1–7), `subject` (text), `minutes` (positive integer)
- **Structure:** `StudySession` class for records, `csv` module for `study_log.csv`, `NumPy` & `Pandas` for statistics/grouping, `Matplotlib` for charts, and a `while` loop menu (`1–5`).

## 2. Setup & Run Instructions

1. Install libraries: `pip install numpy pandas matplotlib`
2. Run the app: `python tracker.py`
3. Use menu options `1–5` to add sessions, view rows, see summaries, and generate charts.

## 3. Test Results

- **Valid entry:** Input `7`, `Python`, `60` -> Saved to `study_log.csv` and displayed in option `2`.
- **Invalid minutes:** Input `-10` or `abc` -> Handled by `try/except` with a clear error message without crashing.
- **Missing CSV file:** Temporarily renamed `study_log.csv` and ran option `3` -> Handled by `FileNotFoundError` with a clear message.

## 4. Chart Observations

1. **By Subject (Bar Chart):** Math had the highest total study time (215 minutes), followed by Cyber Security (195 minutes) and Python (190 minutes).
2. **By Day (Line Chart):** Day 6 (Saturday) had the highest daily study total (125 minutes), while Day 3 had the lowest (75 minutes).
   > > > > > > > df8e151 (Complete Weekly Study Time Tracker capstone)
