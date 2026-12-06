# Student Performance Data Analysis

## Project objective
Analyze student marks using Python, NumPy, Pandas and Matplotlib. The program reads a CSV file, checks missing values, calculates totals and averages, assigns grades, creates charts and saves a summary.

## Files
- `main.py` — main Python program
- `students.csv` — sample student dataset
- `requirements.txt` — required Python libraries
- `output/` — created automatically after running the program

## Requirements
- Python 3.9 or newer
- Pandas
- NumPy
- Matplotlib

## How to run
1. Download and extract this project folder.
2. Open the folder in VS Code, or upload the files to Google Colab.
3. Install libraries in a terminal:

   `pip install -r requirements.txt`

4. Run:

   `python main.py`

5. Open the `output` folder to see charts, analyzed results and summary.

## Grade scale used
- A+: 90–100
- A: 80–89.99
- B: 70–79.99
- C: 60–69.99
- D: 50–59.99
- F: below 50

## Missing data
Any missing subject mark is replaced with the average mark for that subject. This is a simple demonstration choice; mention it in your project explanation.

## Customization
You can replace the sample rows in `students.csv` with your own sample dataset. Keep the column names `Student_ID`, `Name`, `Math`, `Science`, `English`, and `Computer` unchanged unless you also update `main.py`.

## Note
This is a sample implementation. Understand the code and customize the dataset, colors, chart titles or analysis before submitting it as your own internship work.
