
# **Tutorial: Git Integration for SQL Scripts**

## **1. Introduction to Git**

**Git** is a **version control system** that tracks changes in your files over time. It is widely used by developers to manage source code and collaborate on projects.

**Why Git for SQL scripts?**

* Track changes to your database scripts.
* Collaborate with others without losing previous versions.
* Rollback to previous versions if mistakes happen.
* Keep your scripts organized and safe on GitHub.

**Real-world example:**
Imagine you wrote a script to create a `Students` table. Later, you want to add `Courses` and `Enrollments`. Git allows you to:

* Save the initial script.
* Add new scripts.
* Compare changes.
* Push everything to GitHub.

---

## **2. Basic Git Commands for SQL Scripts**

### **Step 1: Initialize a Git Repository**

```bash
cd path/to/your/project
git init
```

* Creates a local repository in your project folder.

### **Step 2: Check Status**

```bash
git status
```

* Shows new, modified, or untracked files.

### **Step 3: Add Files to Staging Area**

```bash
git add filename.sql
# or add all files
git add .
```

### **Step 4: Commit Changes**

```bash
git commit -m "Initial commit: Added create tables script"
```

* `-m` allows you to add a commit message describing your changes.

### **Step 5: Connect to GitHub**

1. Create a repository on GitHub (e.g., `sql-scripts`).
2. Copy the HTTPS URL of the repo.

```bash
git remote add origin https://github.com/yourusername/sql-scripts.git
```

### **Step 6: Push Changes to GitHub**

```bash
git push -u origin main
```

* `-u` sets `origin/main` as the default remote for future pushes.

---

## **3. Organizing SQL Scripts**

**Folder structure example:**

```
sql-scripts/
│
├─ create_tables.sql
├─ insert_sample_data.sql
├─ queries.sql
└─ README.md
```

* `create_tables.sql` → table definitions (CREATE TABLE statements)
* `insert_sample_data.sql` → sample INSERT statements
* `queries.sql` → sample SELECT, JOIN queries

---

## **4. Mini Assignment: SQL Scripts with Git Integration**

**Goal:** Create 2–3 tables with sample data and push your scripts to GitHub.

### **Step 1: Create Tables**

```sql
-- create_tables.sql
CREATE TABLE Departments (
    DepartmentID INTEGER PRIMARY KEY,
    DepartmentName TEXT NOT NULL
);

CREATE TABLE Employees (
    EmployeeID INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    Email TEXT UNIQUE,
    Age INTEGER,
    DepartmentID INTEGER,
    FOREIGN KEY (DepartmentID) REFERENCES Departments(DepartmentID)
);

CREATE TABLE Projects (
    ProjectID INTEGER PRIMARY KEY,
    ProjectName TEXT NOT NULL,
    DepartmentID INTEGER,
    FOREIGN KEY (DepartmentID) REFERENCES Departments(DepartmentID)
);
```

### **Step 2: Insert Sample Data**

```sql
-- insert_sample_data.sql
INSERT INTO Departments VALUES (101, 'IT');
INSERT INTO Departments VALUES (102, 'HR');

INSERT INTO Employees VALUES (1, 'Alice', 'alice@example.com', 30, 101);
INSERT INTO Employees VALUES (2, 'Bob', 'bob@example.com', 25, 102);
INSERT INTO Employees VALUES (3, 'Charlie', 'charlie@example.com', 28, 101);

INSERT INTO Projects VALUES (1001, 'Website Revamp', 101);
INSERT INTO Projects VALUES (1002, 'Recruitment Drive', 102);
```

### **Step 3: Commit and Push to GitHub**

1. Initialize Git:

```bash
git init
```

2. Add files:

```bash
git add create_tables.sql insert_sample_data.sql
```

3. Commit changes:

```bash
git commit -m "Added tables and sample data scripts"
```

4. Add remote and push:

```bash
git remote add origin https://github.com/yourusername/sql-scripts.git
git push -u origin main
```

---

## **5. ASCII Diagram: SQL Scripts with Git**

```
Local Project Folder
+---------------------------+
| create_tables.sql         |
| insert_sample_data.sql    |
| queries.sql               |
+---------------------------+
        |
        | git add & commit
        v
Git Repository (local)
        |
        | git push
        v
GitHub Repository (remote)
```

* Local changes → commit → push → GitHub → version control & backup.

---

## **6. Best Practices**

* Write meaningful commit messages.
* Keep one script per logical task (e.g., table creation, data insertion, queries).
* Regularly push changes to GitHub.
* Use branches if experimenting with new features.

---

## **7. Exercises for Students**

**Exercise 1:**
Create a `Students` table with `StudentID`, `Name`, `Age`, and `Email`. Add a `Courses` table. Insert 3–5 sample records each. Push your scripts to GitHub.

**Exercise 2:**
Create a `Teachers` table and link it with `Courses` using a foreign key. Commit and push to GitHub.

**Exercise 3:**
Write a query script `queries.sql` that retrieves students with their course names. Push it to GitHub.

**Exercise 4:**
Experiment with updating a record and committing the change. Check your commit history with:

```bash
git log
```

**Exercise 5:**
Try cloning your GitHub repository in a new folder and running the scripts in SQLite to verify all tables and data are intact.

---

✅ This tutorial covers **Git integration for SQL scripts, version control workflow, and hands-on mini assignment**.

