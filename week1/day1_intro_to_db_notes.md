

# **Introduction to Databases and Relational DB Concepts with SQLite**

## **1. What is a Database?**

A **database** is an organized collection of data that allows easy access, management, and updating. Databases are used everywhere: from banking systems, social media platforms, school management systems, to online stores.

Think of a **database** as a digital filing cabinet:

```
+-------------------+
|   DATABASE        |
+-------------------+
|  Table: Students  |
|  Table: Courses   |
|  Table: Teachers  |
+-------------------+
```

### **Key Features of a Database**

1. **Structured Data**: Data is organized in tables.
2. **Data Integrity**: Ensures accuracy and consistency.
3. **Easy Access**: Retrieve data quickly using queries.
4. **Concurrent Access**: Multiple users can access the data safely.

---

## **2. What is a Relational Database?**

A **relational database (RDB)** organizes data into **tables** (also called relations) that can be linked based on relationships.

### **Table Example**

| StudentID | Name    | Age | CourseID |
| --------- | ------- | --- | -------- |
| 1         | Alice   | 20  | 101      |
| 2         | Bob     | 22  | 102      |
| 3         | Charlie | 21  | 101      |

| CourseID | CourseName |
| -------- | ---------- |
| 101      | Math       |
| 102      | Physics    |

### **Key Concepts**

* **Table (Relation)**: Data organized in rows and columns.
* **Row (Tuple)**: A single record in a table.
* **Column (Attribute)**: A field that stores a data type.
* **Primary Key**: Unique identifier for a row (e.g., `StudentID`).
* **Foreign Key**: Column that links to another table (e.g., `CourseID` in Student table).

### **Visual Representation of Relationships**

```
Students Table               Courses Table
+-----------+                +----------+
| StudentID |                | CourseID |
| Name      |                | Name     |
| Age       |                +----------+
| CourseID  |
+-----------+
       |
       | FK (links to CourseID)
       v
+----------+
| Courses  |
+----------+
```

---

## **3. Why Use SQLite?**

**SQLite** is a lightweight, self-contained SQL database engine.

**Advantages:**

* No server installation needed.
* Ideal for learning and small applications.
* Stores the database in a single file.

**Real-world Example:**

* Mobile apps (like WhatsApp) often use SQLite to store chat history locally.
* Browsers (like Chrome, Firefox) use SQLite to store bookmarks and history.

---

## **4. Installing SQLite**

SQLite is very simple to install. Depending on your system:

### **On Windows**

1. Download SQLite from: [https://sqlite.org/download.html](https://sqlite.org/download.html)

   * Choose **sqlite-tools-win32-x86-*.zip**.
2. Extract the zip to a folder, e.g., `C:\sqlite`.
3. Add the folder to the **PATH** environment variable so you can run `sqlite3` from the command line.

### **On Linux**

```bash
sudo apt update
sudo apt install sqlite3
```

### **On macOS**

```bash
brew install sqlite
```

### **Check Installation**

```bash
sqlite3 --version
```

You should see the installed version number.

---

## **5. Exploring DBMS Hands-On with SQLite**

### **Step 1: Create a Database**

```bash
sqlite3 school.db
```

This creates a database file named `school.db`.

### **Step 2: Create Tables**

```sql
CREATE TABLE Students (
    StudentID INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    Age INTEGER,
    CourseID INTEGER
);

CREATE TABLE Courses (
    CourseID INTEGER PRIMARY KEY,
    CourseName TEXT NOT NULL
);
```

### **Step 3: Insert Data**

```sql
INSERT INTO Courses (CourseID, CourseName) VALUES (101, 'Math');
INSERT INTO Courses (CourseID, CourseName) VALUES (102, 'Physics');

INSERT INTO Students (StudentID, Name, Age, CourseID) VALUES (1, 'Alice', 20, 101);
INSERT INTO Students (StudentID, Name, Age, CourseID) VALUES (2, 'Bob', 22, 102);
INSERT INTO Students (StudentID, Name, Age, CourseID) VALUES (3, 'Charlie', 21, 101);
```

### **Step 4: Query Data**

```sql
-- Select all students
SELECT * FROM Students;

-- Select students with age > 20
SELECT Name, Age FROM Students WHERE Age > 20;

-- Join tables to see course names
SELECT Students.Name, Courses.CourseName
FROM Students
JOIN Courses ON Students.CourseID = Courses.CourseID;
```

**Expected Output (Join Query):**

```
Name     | CourseName
---------+------------
Alice    | Math
Bob      | Physics
Charlie  | Math
```

---

## **6. Understanding Basic SQL Commands**

| Command        | Purpose                   | Example                                          |
| -------------- | ------------------------- | ------------------------------------------------ |
| `CREATE TABLE` | Create a new table        | `CREATE TABLE Students(...);`                    |
| `INSERT INTO`  | Insert data into a table  | `INSERT INTO Students VALUES(...);`              |
| `SELECT`       | Retrieve data from tables | `SELECT * FROM Students;`                        |
| `UPDATE`       | Update existing data      | `UPDATE Students SET Age=21 WHERE Name='Alice';` |
| `DELETE`       | Delete data               | `DELETE FROM Students WHERE Age<21;`             |

---

## **7. Real-world Example**

Imagine a **small library system**:

* **Books Table**: Stores book info
* **Members Table**: Stores member info
* **Loans Table**: Tracks which member borrowed which book

```
Members           Loans             Books
+--------+       +---------+       +-------+
| MemID  |<----->| MemID   |       | BookID|
| Name   |       | BookID  |<----->| Title |
+--------+       +---------+       +-------+
```

You can now **track borrowed books**, find overdue items, and query member history with SQL queries.

---

## **8. ASCII Diagram of Relational DB Concept**

```
+----------------+        +-----------------+        +----------------+
| Students       |        | Courses         |        | Teachers       |
+----------------+        +-----------------+        +----------------+
| StudentID (PK) |        | CourseID (PK)   |        | TeacherID (PK) |
| Name           |        | CourseName      |        | Name           |
| Age            |        +-----------------+        +----------------+
| CourseID (FK)  |------------->FK---------------->|
+----------------+                                 |
```

---

## **9. Exercises for Students**

**Exercise 1:**
Create a database `company.db` and define tables for `Employees` and `Departments`. Insert at least 5 records in each table.

**Exercise 2:**
Write a query to list all employees older than 25 who work in the "IT" department.

**Exercise 3:**
Create a `Projects` table and a relationship between `Employees` and `Projects`. Insert sample data and query employees working on a specific project.

**Exercise 4:**
Update the age of one student in your `school.db` and then delete one course from the `Courses` table. Verify changes using SELECT queries.

**Exercise 5:**
Join the tables in your `company.db` to list employee names along with their department names.

---

This tutorial provides a **deep introduction to databases, relational concepts, SQLite installation, and hands-on exploration**.

---

