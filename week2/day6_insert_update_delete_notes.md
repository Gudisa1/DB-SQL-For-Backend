

# **Data Manipulation in SQL – INSERT, UPDATE, DELETE**

---

## **1. Introduction to Data Manipulation Language (DML)**

SQL has a set of commands called **Data Manipulation Language (DML)** used to **add, modify, and remove data** in tables.

**Key DML commands:**

| Command  | Purpose                           |
| -------- | --------------------------------- |
| `INSERT` | Add new rows (records) to a table |
| `UPDATE` | Modify existing rows in a table   |
| `DELETE` | Remove rows from a table          |

**Real-world analogy:**

* Think of a database as a **digital spreadsheet**:

  * **INSERT** → adding a new row.
  * **UPDATE** → changing information in a row.
  * **DELETE** → removing a row you no longer need.

---

## **2. The INSERT Statement**

The `INSERT` command **adds new records** to a table.

### **Syntax**

```sql
INSERT INTO table_name (column1, column2, ...)
VALUES (value1, value2, ...);
```

* `table_name` → the table to insert data into
* `(column1, column2, ...)` → optional if inserting all columns in order
* `VALUES` → the actual data

---

### **Example Table: Employees**

| EmployeeID | Name | Age | DepartmentID |
| ---------- | ---- | --- | ------------ |

### **Insert a Single Row**

```sql
INSERT INTO Employees (EmployeeID, Name, Age, DepartmentID)
VALUES (1, 'Alice', 30, 101);
```

### **Insert Multiple Rows**

```sql
INSERT INTO Employees (EmployeeID, Name, Age, DepartmentID)
VALUES 
(2, 'Bob', 25, 102),
(3, 'Charlie', 28, 101);
```

**ASCII Diagram:**

```
Employees Table after INSERT
+-----------+---------+-----+--------------+
| EmployeeID| Name    | Age | DepartmentID |
+-----------+---------+-----+--------------+
| 1         | Alice   | 30  | 101          |
| 2         | Bob     | 25  | 102          |
| 3         | Charlie | 28  | 101          |
+-----------+---------+-----+--------------+
```

---

## **3. The UPDATE Statement**

The `UPDATE` command **modifies existing records**.

### **Syntax**

```sql
UPDATE table_name
SET column1 = value1, column2 = value2, ...
WHERE condition;
```

* **Important:** Always include a `WHERE` clause to avoid updating all rows accidentally.

---

### **Example: Update Age of a Specific Employee**

```sql
UPDATE Employees
SET Age = 29
WHERE Name = 'Charlie';
```

**Result:**

| EmployeeID | Name    | Age | DepartmentID |
| ---------- | ------- | --- | ------------ |
| 1          | Alice   | 30  | 101          |
| 2          | Bob     | 25  | 102          |
| 3          | Charlie | 29  | 101          |

**Updating Multiple Columns:**

```sql
UPDATE Employees
SET Age = 26, DepartmentID = 101
WHERE Name = 'Bob';
```

**Result:**

```
Bob now moved to Department 101 and age updated to 26.
```

---

## **4. The DELETE Statement**

The `DELETE` command **removes rows from a table**.

### **Syntax**

```sql
DELETE FROM table_name
WHERE condition;
```

* Always use `WHERE` to avoid deleting all rows accidentally.
* To delete all rows (rarely used):

```sql
DELETE FROM Employees;
```

---

### **Example: Delete a Specific Employee**

```sql
DELETE FROM Employees
WHERE Name = 'Alice';
```

**Employees Table After Deletion:**

| EmployeeID | Name    | Age | DepartmentID |
| ---------- | ------- | --- | ------------ |
| 2          | Bob     | 26  | 101          |
| 3          | Charlie | 29  | 101          |

---

## **5. Hands-On: Populate Tables with Sample Data**

### **Step 1: Create Departments Table**

```sql
CREATE TABLE Departments (
    DepartmentID INTEGER PRIMARY KEY,
    DepartmentName TEXT NOT NULL
);
```

### **Step 2: Create Employees Table**

```sql
CREATE TABLE Employees (
    EmployeeID INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    Age INTEGER,
    DepartmentID INTEGER,
    FOREIGN KEY (DepartmentID) REFERENCES Departments(DepartmentID)
);
```

### **Step 3: Insert Sample Data**

```sql
-- Departments
INSERT INTO Departments VALUES (101, 'IT');
INSERT INTO Departments VALUES (102, 'HR');

-- Employees
INSERT INTO Employees VALUES (1, 'Alice', 30, 101);
INSERT INTO Employees VALUES (2, 'Bob', 25, 102);
INSERT INTO Employees VALUES (3, 'Charlie', 28, 101);
```

### **Step 4: Update a Record**

```sql
UPDATE Employees
SET Age = 26, DepartmentID = 101
WHERE Name = 'Bob';
```

### **Step 5: Delete a Record**

```sql
DELETE FROM Employees
WHERE Name = 'Alice';
```

### **Step 6: Verify Data**

```sql
SELECT * FROM Employees;
```

**Result:**

```
EmployeeID | Name    | Age | DepartmentID
-----------+---------+-----+--------------
2          | Bob     | 26  | 101
3          | Charlie | 28  | 101
```

---

## **6. ASCII Diagram: DML Operations**

```
Initial Employees Table
+-----------+---------+-----+--------------+
| EmployeeID| Name    | Age | DepartmentID |
+-----------+---------+-----+--------------+
| 1         | Alice   | 30  | 101          |
| 2         | Bob     | 25  | 102          |
| 3         | Charlie | 28  | 101          |
+-----------+---------+-----+--------------+

UPDATE Bob's Age & Department
+-----------+---------+-----+--------------+
| EmployeeID| Name    | Age | DepartmentID |
+-----------+---------+-----+--------------+
| 1         | Alice   | 30  | 101          |
| 2         | Bob     | 26  | 101          |
| 3         | Charlie | 28  | 101          |
+-----------+---------+-----+--------------+

DELETE Alice
+-----------+---------+-----+--------------+
| EmployeeID| Name    | Age | DepartmentID |
+-----------+---------+-----+--------------+
| 2         | Bob     | 26  | 101          |
| 3         | Charlie | 28  | 101          |
+-----------+---------+-----+--------------+
```

---

## **7. Exercises for Students**

**Exercise 1:**
Create a table `Courses` with columns `CourseID`, `CourseName`, and `Credits`. Insert 3–5 sample records.

**Exercise 2:**
Update the `Credits` of a course where `CourseName = 'Math'`.

**Exercise 3:**
Delete a course where `CourseName = 'History'`.

**Exercise 4:**
Create a `Students` table with `StudentID`, `Name`, `Age`, `CourseID`. Populate with sample data.

**Exercise 5:**
Update the `CourseID` of a student and verify the change.

**Exercise 6:**
Delete a student record and use `SELECT` to confirm deletion.

---

✅ This tutorial provides a **deep, step-by-step explanation of INSERT, UPDATE, DELETE operations**, along with **hands-on examples, ASCII diagrams, and practice exercises** in line with your detailed teaching prompt.

