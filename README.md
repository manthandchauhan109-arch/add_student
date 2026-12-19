# Add Student App

A simple web app built with Python, [Streamlit](https://streamlit.io/), and [Pandas](https://pandas.pydata.org/) to add new student records and save them to a local CSV file (`student.csv`).

## Features

- Clean Streamlit form with inputs for:
  - **Student Name** (required)
  - **Student Address** (optional)
  - **Student Email** (required)
  - **Student Phone Number** (required, preserved as text)
- Automatically creates `student.csv` on the first submission if it does not already exist.
- Validates required fields before saving and displays clear success or error feedback.
- Displays the updated student table immediately after each submission.

## Project Structure

```text
add_student/
├── add_student.py     # Streamlit form and CSV storage logic
├── requirements.txt   # Python dependencies
├── .gitignore         # Git ignore rules
└── README.md          # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.8 or higher

### Installation & Running Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/manthandchauhan109-arch/add_student.git
   cd add_student
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Streamlit app:
   ```bash
   streamlit run add_student.py
   ```

4. Open the local URL shown in your terminal (usually `http://localhost:8501`) in a browser.

## Fixes Applied

Compared to the initial draft snippet, the following bugs were fixed so the app runs cleanly:
- Added missing commas and wrapped `"address"` in a list when constructing the `new_student` DataFrame.
- Fixed `to_csv("student.scv.", indax=False)` to `to_csv("student.csv", index=False)`.
- Handled missing `student.csv` on first run via `load_students()` and preserved phone numbers as strings (`dtype={"phone": str}`).
- Updated the confirmation message from `"customer addes successfully"` to `"Student added successfully!"`.
- Trimmed whitespace with `.strip()` during validation and submission.
