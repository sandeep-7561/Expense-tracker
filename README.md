# Expense Tracker

A simple and interactive **Expense Tracker** built with **Python and Streamlit**.
This project allows users to record their income and expenses, track their current balance, filter transactions, and manage their transaction history.

## Features

* Add **Income** transactions
* Add **Expense** transactions
* Automatically calculate **current balance**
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
* Uses **Streamlit Session State** to maintain data during the session
* View the complete Streamlit session state using an expandable section

## Tech Stack

* **Python**
* **Streamlit**
* **Datetime**
* **Streamlit Session State**

## Project Structure

```text
Expense-Tracker/
│
├── app.py
├── README.md
└── requirements.txt
```

## How It Works

### 1. Add Transaction

The user selects:

* Transaction type
* Category
* Amount
* Description

After clicking **Add Transaction**, the transaction is stored in Streamlit's session state.

### 2. Balance Calculation

For an **Income**:

```text
Balance = Balance + Amount
```

For an **Expense**:

```text
Balance = Balance - Amount
```

### 3. Filter Transactions

Transactions can be filtered using the transaction type:

```text
All
Income
Expense
```

### 4. Delete Transaction

The **Delete Last Transaction** button removes the most recently added transaction and automatically adjusts the balance.

### 5. Reset Data

The **Reset All** button clears:

* All transactions
* Current balance
* Previous session data

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/expense-tracker.git
```

Move into the project directory:

```bash
cd expense-tracker
```

Install the required dependencies:

```bash
pip install streamlit
```

Or, if you have a `requirements.txt` file:

```bash
pip install -r requirements.txt
```

## Run the Application

Run the following command:

```bash
streamlit run app.py
```

The application will open in your browser.

##  Screenshot

```markdown
![Expense Tracker Screenshot](screenshorts\image.png)
```

## Concepts Practiced

This project was created to practice important Python and Streamlit concepts:

* Variables
* Lists
* Dictionaries
* Conditional statements
* Loops
* Functions / Streamlit components
* Session State
* User input handling
* Data validation
* Date and time handling
* Dynamic UI updates
* Basic CRUD-style operations

## Future Improvements

Possible improvements for future versions:

* Save transactions permanently using **SQLite**
* Add expense charts and analytics
* Filter transactions by date
* Export transactions to CSV
* Edit existing transactions
* Add user authentication
* Add dark/light theme customization
* Add monthly and yearly expense reports
* Add multiple payment methods
* Deploy the application online

##  Author

**Sandeep**

Built as a Python + Streamlit learning project.

---

If you find this project useful, consider giving the repository a star!
