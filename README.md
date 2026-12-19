# Add Student App

A simple web app built with Python, [Streamlit](https://streamlit.io/), and [Pandas](https://pandas.pydata.org/) to add new student records and save them to a local CSV file (`student.csv`).

## Features

- Clean Streamlit form with inputs for:
  - **Student name** (required)
  - **Student address** (optional)
  - **Student email** (required)
  - **Student phone number** (required, stored as text via `dtype=str`)
- Safely loads `student.csv` via `load_students()` — returns an empty DataFrame if the file is missing or empty, and creates `student.csv` on the first submission.
- Validates required fields (`name`, `email`, and `phone`) before saving, trimming leading/trailing whitespace.
- Displays success/error feedback and renders the updated student table with `st.dataframe`.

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
