# Expense Tracker

A simple and interactive Expense Tracker built with Python and Streamlit.

This project allows users to record income and expenses, track their current balance, filter transactions, and manage transaction history using Streamlit Session State.

## Features

* Add Income transactions
* Add Expense transactions
* Automatically calculate current balance
* Categorize transactions
* Add transaction descriptions
* Store transaction date and time
* Filter transactions by:

  * All
  * Income
  * Expense
* Delete the last transaction
* Reset all transactions
* View complete transaction history
* Maintain transaction data using Streamlit Session State
* View the complete Streamlit session state

## Tech Stack

* Python
* Streamlit
* uv
* datetime
* Streamlit Session State

## Project Structure

```text
exp. tracker/
│
├── .venv/
├── screenshots/
│   └── image.png
│
├── .gitignore
├── .python-version
├── app.py
├── pyproject.toml
├── README.md
└── uv.lock
```

### File and Folder Description

| File / Folder     | Description                                       |
| ----------------- | ------------------------------------------------- |
| `app.py`          | Main Streamlit application                        |
| `screenshots/`    | Project screenshots                               |
| `.gitignore`      | Specifies files that should not be tracked by Git |
| `.python-version` | Defines the Python version used by the project    |
| `pyproject.toml`  | Project configuration and dependency information  |
| `uv.lock`         | Locks the exact project dependencies and versions |
| `.venv/`          | Local virtual environment                         |
| `README.md`       | Project documentation                             |

## How It Works

### 1. Add Transaction

The user provides:

* Transaction type
* Category
* Amount
* Description

After clicking the `Add Transaction` button, the transaction is stored in Streamlit Session State.

Each transaction contains:

* Date and time
* Transaction type
* Category
* Amount
* Description

### 2. Balance Calculation

When an Income transaction is added:

```text
Balance = Balance + Amount
```

When an Expense transaction is added:

```text
Balance = Balance - Amount
```

The current balance is automatically updated after every transaction.

### 3. Filter Transactions

Transactions can be filtered using the transaction type:

```text
All
Income
Expense
```

The application displays only the transactions matching the selected filter.

### 4. Delete Last Transaction

The `Delete Last Transaction` button removes the most recently added transaction.

The balance is also automatically adjusted according to the deleted transaction.

### 5. Reset All

The `Reset All` button clears:

* All transactions
* Current balance
* Last action

The application then returns to its initial state.

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/sandeep-7561/Expense-tracker.git
```

### 2. Move Into the Project Directory

```bash
cd Expense-tracker
```

### 3. Install Dependencies

This project uses `uv` for Python project and dependency management.

Install the project dependencies using:

```bash
uv sync
```

The `uv.lock` file ensures that the project uses the locked dependency versions.

## Run the Application

Run the Streamlit application with:

```bash
uv run streamlit run app.py
```

The application will start locally and can be opened in your web browser.

## Screenshot

![Expense Tracker Screenshot](screenshots/image.png)

## Concepts Practiced

This project was created to practice the following Python and Streamlit concepts:

* Variables
* Lists
* Dictionaries
* Conditional statements
* Loops
* User input handling
* Data validation
* Date and time handling
* Streamlit UI components
* Streamlit Session State
* Dynamic UI updates
* Basic transaction management
* Git and GitHub
* Python project and dependency management with uv

## Future Improvements

Possible improvements for future versions:

* Store transactions permanently using SQLite
* Add expense charts and analytics
* Add date-based transaction filtering
* Export transactions to CSV
* Edit existing transactions
* Add user authentication
* Add monthly and yearly expense reports
* Add multiple payment methods
* Add a database for persistent storage
* Deploy the application online

## Author

**Sandeep**

Built as a Python and Streamlit learning project.
