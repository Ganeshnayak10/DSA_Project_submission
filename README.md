# CampusFind - DSA Mini Project

**CampusFind** is a Flask-based campus Lost and Found Management System developed as a Data Structures and Algorithms (DSA) mini project for Chanakya University.

The application helps students report lost or found items, explore reported items, search for belongings, view possible matches, and manage item claims.

## 1. Project Objectives

- Provide a simple platform to report lost and found items.
- Help users search for items using names and categories.
- Suggest possible matches between lost and found items.
- Demonstrate practical applications of Data Structures and Algorithms.
- Display basic performance comparisons of searching and sorting algorithms.

## 2. Technologies Used

- **Python** - Main programming language.
- **Flask** - Web application framework.
- **SQLite** - Database management.
- **HTML and CSS** - User interface.
- **JavaScript** - Interactive search filtering.
- **Pytest** - Automated testing.

## 3. Data Structures and Algorithms Implemented

| Requirement | Implementation |
|---|---|
| Linked List | Stores and traverses active item records. |
| Linear Search | Searches item records by name and category. |
| Hash Table | Supports lookup and category-based indexing, including collision handling. |
| Bubble Sort | Sorts item records and counts comparisons. |
| Insertion Sort | Sorts item records and counts comparisons. |
| Matching Algorithm | Finds and ranks possible lost-and-found item matches. |
| Queue | Processes pending claims using FIFO order. |
| Stack | Supports undoing the latest deletion using LIFO order. |
| Performance Analysis | Compares searching and sorting performance for different input sizes. |

## 4. Main Application Features

1. **Overview:** Displays the main dashboard and item information.
2. **Report Item:** Allows users to report lost or found belongings.
3. **Explore:** Displays available records and supports item searching.
4. **Finding Matches:** Suggests possible matches based on item names and categories, with additional location and date information.
5. **Claims:** Supports reviewing pending item claims.
6. **Insights:** Displays performance comparisons for searching and sorting algorithms.
7. **Undo Latest Deletion:** Restores the most recently deleted item while the server process is running.

## 5. Project Folder Structure

```text
campusfind/
│
├── app.py
├── database.py
├── seed_data.py
├── requirements.txt
├── README.md
├── REPORT_TEMPLATE.md
├── render.yaml
│
├── data/
│   ├── campusfind.db
│   └── sample_records.json
│
├── dsa/
│   ├── __init__.py
│   ├── linked_list.py
│   ├── searching.py
│   ├── hash_table.py
│   ├── sorting.py
│   ├── matching.py
│   ├── queue_ds.py
│   └── stack.py
│
├── static/
│   └── css/
│       └── style.css
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── matches.html
│   ├── performance.html
│   ├── report.html
│   ├── review.html
│   └── search.html
│
├── tests/
│   ├── test_dsa.py
│   └── test_web.py
│
└── screenshots/
    ├── 01_overview.png
    ├── 02_report_item.png
    ├── 03_explore.png
    ├── 04_claims.png
    ├── 05_insights.png
    ├── 06_matching.png
    ├── 07_undo.png
    └── 08_test_results.png
```

## 6. Installation and Setup

### Requirements

- Python 3.10 or above.
- pip package installer.

### Run on Windows PowerShell

Open the project folder and execute:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

## 7. Running Automated Tests

Run the following command from the project folder:

```powershell
python -m pytest -v
```

The test suite checks:

- Linked list insertion and traversal.
- Hash table collision handling and updates.
- Linear search with existing, duplicate, and missing records.
- Bubble Sort and Insertion Sort.
- Stack LIFO operations.
- Queue FIFO operations.
- Category-based item matching.
- Web application report and edit pages.

**Test result:** 8 tests passed in the verified test run.

## 8. Performance Analysis

The application includes a Performance Insights page.

It compares:

- Linear Search.
- Hash Table lookup.
- Bubble Sort.
- Insertion Sort.

The performance page uses synthetic input sizes of 50, 100, and 500 records.

The results include execution time and comparison counts where applicable. Actual performance values depend on the computer and execution environment.

## 9. Important Project Notes

- The application uses SQLite for item storage.
- Pending claims are stored and processed in FIFO order.
- The undo stack is maintained in server memory and is cleared when the server restarts.
- Performance values are generated from synthetic records.
- The application is intended as an academic demonstration project.
- Authentication and additional security measures should be implemented before public production use.

## 10. Deployment

The project includes a `render.yaml` configuration.

The Gunicorn start command is:

```powershell
gunicorn app:app
```

For hosted deployment, configure persistent storage or a suitable hosted database for SQLite data. Change the Flask secret key before deployment.

## 11. Screenshots

The `screenshots` folder contains application screenshots demonstrating:

1. Overview Dashboard
2. Report Item Page
3. Explore Page
4. Claims Page
5. Performance Insights
6. Finding Matches
7. Undo Latest Deletion
8. Automated Test Results

## 12. GitHub Upload



```powershell
git init
git add .
git commit -m "Build CampusFind DSA mini project"
git branch -M main
git remote add origin YOUR_REPOSITORY_URL
git push -u origin main
```

Replace `YOUR_REPOSITORY_URL` with your actual GitHub repository URL.

---
**Student name:**Ganesh Nayak
**Project Name:** CampusFind  
**Project Type:** DSA Mini Project  
**Framework:** Python Flask  
**Database:** SQLite  
**University:** Chanakya University
