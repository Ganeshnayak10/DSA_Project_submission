# CampusFind – Campus Lost and Found Management System

**A Data Structures and Algorithms Mini Project**  
**Chanakya University**

---

## Live Application

**Website:** https://dsa-project-submission.ethiodeploy.app/

**GitHub Repository:** https://github.com/Ganeshnayak10/DSA_Project_submission

CampusFind is deployed online and can be accessed using the website link above.

---

## 1. Introduction

CampusFind is a web-based Lost and Found Management System developed using Python and Flask as part of a Data Structures and Algorithms mini project.

In a university campus, students may lose personal belongings such as identity cards, books, keys, water bottles, electronic devices and other accessories. Finding these belongings can be difficult when there is no centralized system to manage lost and found information.

CampusFind provides a common platform where students can report lost or found items, explore reported belongings, search for specific items and identify possible matches.

The project demonstrates the practical application of different data structures and algorithms in solving a real-world problem.

## 2. Project Objectives

- Develop a centralized Lost and Found Management System for a university campus.
- Allow users to report lost and found belongings.
- Provide searching functionality based on item names and categories.
- Identify possible matches between lost and found records.
- Manage pending item claims using appropriate data structures.
- Implement different searching and sorting algorithms.
- Compare the performance of algorithms using different input sizes.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Backend web application framework |
| SQLite | Database management |
| HTML | Structure of web pages |
| CSS | Styling and user interface |
| JavaScript | Interactive search filtering |
| Pytest | Automated testing |
| Gunicorn | Application server |
| EthioDeploy | Application hosting |

## 4. Application Features

| Feature | Description |
|---|---|
| Overview Dashboard | Displays the main dashboard and item information. |
| Report Item | Allows users to report lost or found belongings. |
| Explore Items | Displays available item records. |
| Search | Searches records using item names and categories. |
| Finding Matches | Suggests possible matches using item information. |
| Claims Management | Supports reviewing and processing pending claims. |
| Performance Insights | Displays performance comparisons of searching and sorting algorithms. |
| Undo Latest Deletion | Restores the latest deleted item using a stack while the server process is running. |

## 5. Data Structures and Algorithms Implemented

The project uses different data structures and algorithms to manage records and perform operations efficiently.

| Data Structure / Algorithm | Application |
|---|---|
| Linked List | Stores and traverses active item records. |
| Linear Search | Searches item records by name and category. |
| Hash Table | Supports item lookup and category-based indexing, including collision handling. |
| Bubble Sort | Sorts item records and counts comparisons. |
| Insertion Sort | Sorts item records and counts comparisons. |
| Matching Algorithm | Identifies and ranks possible lost-and-found matches. |
| Queue (FIFO) | Processes pending claims in first-in, first-out order. |
| Stack (LIFO) | Supports undoing the latest deletion. |

### 5.1 Complexity Analysis

The following table shows the standard theoretical time complexities of the implemented algorithms and data structures.

| Algorithm / Operation | Best Case | Average Case | Worst Case |
|---|---|---|---|
| Linear Search | O(1) | O(n) | O(n) |
| Hash Table Lookup | O(1) | O(1) | O(n) |
| Bubble Sort (optimized) | O(n) | O(n²) | O(n²) |
| Insertion Sort | O(n) | O(n²) | O(n²) |
| Stack Push / Pop | O(1) | O(1) | O(1) |
| Queue Enqueue / Dequeue | O(1) | O(1) | O(1) |

*Note: Actual performance depends on the implementation, input data and execution environment.*

## 6. Application Screenshots

The following screenshots demonstrate the main pages and functionalities of the CampusFind application.

### 6.1 Overview Dashboard

Displays the main dashboard and available item information.

### 6.2 Report Item

Allows users to submit information about lost or found belongings.

### 6.3 Explore Items

Displays reported items and provides searching functionality.

### 6.4 Claims Management

Provides functionality for reviewing pending item claims.

### 6.5 Performance Insights

Displays comparisons of searching and sorting algorithms.

### 6.6 Finding Matches

Shows possible matches between lost and found records.

### 6.7 Undo Latest Deletion

Demonstrates the undo functionality implemented using a stack.

### 6.8 Automated Test Results

Displays the results of the automated test suite.

The screenshots for all these pages are available in the `CampusFind/screenshots/` directory.

## 7. Project Folder Structure

The repository is organized into the following structure:

```text
DSA_Project_submission/
│
├── README.md
│
└── CampusFind/
    │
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

## 8. Installation and Setup

Follow the instructions below to run CampusFind on a local Windows computer.

### 8.1 Prerequisites

- Python 3.10 or above.
- pip package installer.
- Git (optional).

### 8.2 Clone the Repository

Open PowerShell and execute:

```bash
git clone https://github.com/Ganeshnayak10/DSA_Project_submission.git
```

### 8.3 Navigate to the Project Directory

```bash
cd DSA_Project_submission/CampusFind
```

### 8.4 Create a Virtual Environment

```powershell
py -m venv .venv
```

### 8.5 Activate the Virtual Environment

```powershell
.venv\Scripts\Activate.ps1
```

### 8.6 Install Required Packages

```bash
pip install -r requirements.txt
```

### 8.7 Run the Application

```bash
python app.py
```

### 8.8 Open the Application

Open a web browser and visit:

http://127.0.0.1:5000

The CampusFind application will be available locally.

## 9. Automated Testing

The project includes automated tests implemented using Pytest.

To execute the tests, run the following command from the `CampusFind` directory:

```bash
python -m pytest -v
```

### Testing Coverage

The test suite checks the following functionalities:

- Linked List insertion and traversal.
- Hash Table collision handling and updates.
- Linear Search for existing, duplicate and missing records.
- Bubble Sort and Insertion Sort.
- Stack operations using LIFO order.
- Queue operations using FIFO order.
- Category-based item matching.
- Web application report and edit pages.

**Verified Test Result: 8 tests passed.**

The test result screenshot is available in:

`CampusFind/screenshots/08_test_results.png`

## 10. Performance Analysis

CampusFind includes a Performance Insights page to compare the performance of different searching and sorting algorithms.

The implemented comparisons include:

- Linear Search.
- Hash Table Lookup.
- Bubble Sort.
- Insertion Sort.

The performance analysis uses synthetic datasets containing 50, 100 and 500 records.

The application displays execution times and comparison counts where applicable. The measured execution time may vary depending on the computer and execution environment.

## 11. Deployment Information

The CampusFind application is hosted using EthioDeploy.

**Live Website:**  
https://dsa-project-submission.ethiodeploy.app/

**GitHub Repository:**  
https://github.com/Ganeshnayak10/DSA_Project_submission

The application uses Flask as its web framework and Gunicorn as its application server.

The Gunicorn start command is:

```bash
gunicorn app:app
```

The deployment uses the `CampusFind` project directory.

For reliable hosted operation, persistent database storage should be configured where supported by the hosting platform.

## 12. Project Limitations

- The application is primarily designed for an academic campus demonstration.
- User authentication and advanced authorization are not implemented.
- Undo history is maintained in server memory and does not survive a server restart.
- Database persistence on the hosted platform depends on its storage configuration.
- Performance measurements may vary across different systems.

## 13. Future Enhancements

The following features can be considered for future development:

- Student login and registration.
- Administrator dashboard.
- Email notifications for possible item matches.
- Image-based item identification.
- Advanced filtering by date, location and category.
- Persistent claim history.
- Improvements to the matching algorithm.

## 14. Project Report

The project report is included in the repository.

**Report File:** `CampusFind/DSA Mini Project report.docx`

The report contains the project documentation, system design, data structures, algorithms, testing details and application screenshots.

## 15. Student and Project Details

| Field | Details |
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

**CampusFind – A Campus Lost and Found Management System**

Developed as a Data Structures and Algorithms Mini Project for Chanakya University.
