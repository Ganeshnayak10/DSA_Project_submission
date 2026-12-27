 CampusFind – DSA Mini Project

CampusFind is a Flask-based Campus Lost and Found Management System developed as a Data Structures and Algorithms (DSA) mini project for Chanakya University.

 Live Website

**Visit CampusFind:  
https://dsa-project-submission.ethiodeploy.app/

The application allows students to report lost or found items, explore reported belongings, search for items, view possible matches and manage claims.

 🔗 Project Links

- **Live Website:** :-https://dsa-project-submission.ethiodeploy.app/
- **GitHub Repository:** https://github.com/Ganeshnayak10/DSA_Project_submission
- **Source Code:** Available inside the `CampusFind` folder in this repository.
- **Project Report:** `CampusFind/DSA Mini Project report.docx`

---

 1. Project Objectives

- Provide a simple platform to report lost and found items.
- Help users search for belongings using names and categories.
- Suggest possible matches between lost and found items.
- Demonstrate practical applications of Data Structures and Algorithms.
- Compare the performance of searching and sorting algorithms.

 2. Technologies Used

- **Python:** Main programming language.
- **Flask:** Web application framework.
- **SQLite:** Database management.
- **HTML and CSS:** User interface.
- **JavaScript:** Interactive search filtering.
- **Pytest:** Automated testing.
- **Gunicorn:** Python application server.

 3. Data Structures and Algorithms Implemented

| Requirement | Implementation |
|---|---|
| Linked List | Stores and traverses active item records. |
| Linear Search | Searches item records by name and category. |
| Hash Table | Supports lookup and category-based indexing, including collision handling. |
| Bubble Sort | Sorts item records and counts comparisons. |
| Insertion Sort | Sorts item records and counts comparisons. |
| Matching Algorithm | Finds and ranks possible lost-and-found matches. |
| Queue | Processes pending claims using FIFO order. |
| Stack | Supports undoing the latest deletion using LIFO order. |
| Performance Analysis | Compares searching and sorting performance. |

## 4. Main Application Features

1. **Overview:** Displays the main dashboard and item information.
2. **Report Item:** Allows users to report lost or found belongings.
3. **Explore:** Displays available records and supports item searching.
4. **Finding Matches:** Suggests possible matches using item names, categories, locations and dates.
5. **Claims:** Supports reviewing pending item claims.
6. **Insights:** Displays performance comparisons for searching and sorting algorithms.
7. **Undo Latest Deletion:** Restores the most recently deleted item while the server process is running.

## 5. Project Folder Structure

```text
DSA_Project_submission/
│
├── README.md
│
└── CampusFind/
    ├── app.py
    ├── database.py
    ├── seed_data.py
    ├── requirements.txt
    ├── render.yaml
    ├── DSA Mini Project report.docx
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

 6. Installation and Setup

 Requirements

- Python 3.10 or above.
- pip package installer.

### Run on Windows PowerShell

Open the project directory and execute:

```powershell
cd CampusFind
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open the application in your browser:

http://127.0.0.1:5000

 7. Running Automated Tests

Run the following command from the `CampusFind` directory:

```powershell
python -m pytest -v
```

The test suite checks:

- Linked list insertion and traversal.
- Hash table collision handling and updates.
- Linear search with existing, duplicate and missing records.
- Bubble Sort and Insertion Sort.
- Stack LIFO operations.
- Queue FIFO operations.
- Category-based item matching.
- Web application report and edit pages.

**Verified test result: 8 tests passed.**

## 8. Performance Analysis

The application includes a Performance Insights page.

It compares:

- Linear Search.
- Hash Table lookup.
- Bubble Sort.
- Insertion Sort.

The performance page uses synthetic input sizes of 50, 100 and 500 records.

Results include execution time and comparison counts where applicable. Actual performance values depend on the computer and execution environment.

## 9. Important Project Notes

- SQLite is used for item storage.
- Pending claims are processed using FIFO order.
- The undo stack is maintained in server memory and is cleared when the server restarts.
- Performance values are generated using synthetic records.
- The project is intended as an academic demonstration.
- Authentication and additional security measures should be implemented before production use.
- Hosted deployments should use persistent storage or a suitable hosted database to preserve records across redeployments.

## 10. Deployment

**Live deployment:**  
https://dsa-project-submission.ethiodeploy.app/

The project is deployed using EthioDeploy.

The Gunicorn application start command is:

```bash
gunicorn app:app
```

For hosted deployment, configure the application root directory as `CampusFind` and ensure the platform installs the dependencies from `requirements.txt`.

Use a secure Flask secret key and configure persistent database storage where supported.

## 11. Screenshots

The `screenshots` folder contains the following application screenshots:

1. Overview Dashboard
2. Report Item Page
3. Explore Page
4. Claims Page
5. Performance Insights
6. Finding Matches
7. Undo Latest Deletion
8. Automated Test Results

## 12. GitHub Repository

The complete project source code is available here:

https://github.com/Ganeshnayak10/DSA_Project_submission

To download the project:

1. Open the GitHub repository.
2. Click the green **Code** button.
3. Select **Download ZIP**.
4. Extract the downloaded folder.
5. Follow the installation instructions above.

---

## Project Information

| Detail | Information |
|---|---|
| Student Name | Ganesh Nayak |
| Project Name | CampusFind |
| Project Type | DSA Mini Project |
| University | Chanakya University |
| Programming Language | Python |
| Framework | Flask |
| Database | SQLite |
| Testing Framework | Pytest |
| Hosting Platform | EthioDeploy |

---
