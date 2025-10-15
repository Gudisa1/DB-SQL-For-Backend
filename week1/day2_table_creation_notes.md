

# **Tables, Rows, Columns, Keys, and Constraints in Relational Databases**

## **1. Understanding Tables, Rows, and Columns**

In a **relational database**, data is organized into **tables**. Think of a table as a spreadsheet:

```
+-----------------+-----------+-------+
| Column Name     | DataType  | Notes |
+-----------------+-----------+-------+
| EmployeeID      | INTEGER   | PK    |
| Name            | TEXT      |       |
| Age             | INTEGER   |       |
| DepartmentID    | INTEGER   | FK    |
+-----------------+-----------+-------+
```

* **Table**: The entire structure holding related data.
* **Row (Tuple)**: A single record. Example: `1, Alice, 30, 101`
* **Column (Attribute)**: A single field of data, e.g., `Name` or `Age`.

**Example Table: Employees**

| EmployeeID | Name    | Age | DepartmentID |
| ---------- | ------- | --- | ------------ |
| 1          | Alice   | 30  | 101          |
| 2          | Bob     | 25  | 102          |
| 3          | Charlie | 28  | 101          |

---

## **2. Primary Keys (PK)**

A **Primary Key** is a column (or set of columns) that **uniquely identifies each row** in a table.

**Rules:**

* Must be unique for each row.
* Cannot be NULL.
* Usually numeric (like IDs) but can be text.

**Example:**

```sql
CREATE TABLE Employees (
    EmployeeID INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    Age INTEGER,
    DepartmentID INTEGER
);
```

**Why PK?**
It ensures no two employees share the same `EmployeeID`.

---

## **3. Foreign Keys (FK)**

A **Foreign Key** is a column in one table that **refers to the primary key in another table**.

* Establishes a relationship between tables.
* Helps maintain **referential integrity**.

**Example: Departments Table**

| DepartmentID | DepartmentName |
| ------------ | -------------- |
| 101          | IT             |
| 102          | HR             |

**Employees table has FK to Departments:**

```
Employees.DepartmentID ---> Departments.DepartmentID
```

SQL:

```sql
CREATE TABLE Departments (
    DepartmentID INTEGER PRIMARY KEY,
    DepartmentName TEXT NOT NULL
);

CREATE TABLE Employees (
    EmployeeID INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    Age INTEGER,
    DepartmentID INTEGER,
    FOREIGN KEY (DepartmentID) REFERENCES Departments(DepartmentID)
);
```

---

## **4. Unique Constraints**

A **Unique Constraint** ensures that all values in a column (or combination of columns) are **unique across rows**.

**Example:**

* Email addresses in an `Employees` table must be unique:

```sql
CREATE TABLE Employees (
    EmployeeID INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    Email TEXT UNIQUE,
    Age INTEGER,
    DepartmentID INTEGER,
    FOREIGN KEY (DepartmentID) REFERENCES Departments(DepartmentID)
);
```

* Now, no two employees can have the same email.

---

## **5. ASCII Diagram of Tables and Relationships**

```
Departments Table
+--------------+----------------+
| DepartmentID | DepartmentName |
+--------------+----------------+
| 101          | IT             |
| 102          | HR             |
+--------------+----------------+

Employees Table
+-----------+---------+-----+--------------+
| EmployeeID| Name    | Age | DepartmentID |
+-----------+---------+-----+--------------+
| 1         | Alice   | 30  | 101          |
| 2         | Bob     | 25  | 102          |
| 3         | Charlie | 28  | 101          |
+-----------+---------+-----+--------------+

Relationship:
Employees.DepartmentID -> Departments.DepartmentID (Foreign Key)
```

---

## **6. Hands-On: Create Simple Tables in SQLite**

### **Step 1: Open SQLite**

```bash
sqlite3 company.db
```

### **Step 2: Create Tables with PK, FK, and Unique Constraint**

```sql
-- Departments table
CREATE TABLE Departments (
    DepartmentID INTEGER PRIMARY KEY,
    DepartmentName TEXT NOT NULL
);

-- Employees table
CREATE TABLE Employees (
    EmployeeID INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    Email TEXT UNIQUE,
    Age INTEGER,
    DepartmentID INTEGER,
    FOREIGN KEY (DepartmentID) REFERENCES Departments(DepartmentID)
);
```

### **Step 3: Insert Sample Data**

```sql
-- Insert departments
INSERT INTO Departments VALUES (101, 'IT');
INSERT INTO Departments VALUES (102, 'HR');

-- Insert employees
INSERT INTO Employees VALUES (1, 'Alice', 'alice@example.com', 30, 101);
INSERT INTO Employees VALUES (2, 'Bob', 'bob@example.com', 25, 102);
INSERT INTO Employees VALUES (3, 'Charlie', 'charlie@example.com', 28, 101);
```

### **Step 4: Query the Tables**

```sql
-- See all employees
SELECT * FROM Employees;

-- Join to get department names
SELECT e.Name, e.Email, d.DepartmentName
FROM Employees e
JOIN Departments d ON e.DepartmentID = d.DepartmentID;
```

**Expected Output:**

```
Name     | Email             | DepartmentName
---------+------------------+---------------
Alice    | alice@example.com | IT
Bob      | bob@example.com   | HR
Charlie  | charlie@example.com| IT
```

---

## **7. Key Points Recap**

| Concept            | Description                                       |
| ------------------ | ------------------------------------------------- |
| Table              | Collection of rows and columns                    |
| Row (Tuple)        | Single record in a table                          |
| Column (Attribute) | Field within a table, e.g., Name, Age             |
| Primary Key (PK)   | Unique identifier for a row, cannot be NULL       |
| Foreign Key (FK)   | Column linking to another table’s PK              |
| Unique Constraint  | Ensures values in a column are unique across rows |

---

## **8. Exercises for Students**

**Exercise 1:**
Create a `Students` table and a `Courses` table. Include PK and FK constraints. Insert 3–5 sample records in each.

**Exercise 2:**
Add a `StudentEmail` column to `Students` and enforce a unique constraint. Try inserting duplicate emails and observe the error.

**Exercise 3:**
Write a SQL query to join `Students` and `Courses` to display the student names with their course names.

**Exercise 4:**
Add a new `Professors` table. Make a foreign key in `Courses` to `Professors`. Insert sample data and query course names along with professor names.

**Exercise 5:**
Experiment with deleting a department that has employees. Observe the effect on foreign key constraints.

---

This tutorial **covers tables, rows, columns, PKs, FKs, unique constraints, and hands-on SQLite practice**, giving students a solid foundation for relational databases.

