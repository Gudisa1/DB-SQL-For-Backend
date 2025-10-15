# **Sorting, Ordering, and Aliases in SQL**

## **1. Sorting and Ordering Data**

When retrieving data from a database, it’s often necessary to **arrange it in a specific order**. SQL provides the `ORDER BY` clause for this purpose.

### **Syntax**

```sql
SELECT column1, column2, ...
FROM table_name
ORDER BY column1 [ASC|DESC], column2 [ASC|DESC];
```

* `ASC` – Ascending order (default)
* `DESC` – Descending order

---

### **Example Table: Employees**

| EmployeeID | Name    | Age | DepartmentID |
| ---------- | ------- | --- | ------------ |
| 1          | Alice   | 30  | 101          |
| 2          | Bob     | 25  | 102          |
| 3          | Charlie | 28  | 101          |
| 4          | Diana   | 35  | 103          |

---

### **Example 1: Sort by Age (Ascending)**

```sql
SELECT Name, Age FROM Employees ORDER BY Age ASC;
```

**Result:**

```
Name     | Age
---------+----
Bob      | 25
Charlie  | 28
Alice    | 30
Diana    | 35
```

### **Example 2: Sort by Age (Descending)**

```sql
SELECT Name, Age FROM Employees ORDER BY Age DESC;
```

**Result:**

```
Name     | Age
---------+----
Diana    | 35
Alice    | 30
Charlie  | 28
Bob      | 25
```

### **Example 3: Sort by Multiple Columns**

```sql
SELECT Name, Age, DepartmentID 
FROM Employees 
ORDER BY DepartmentID ASC, Age DESC;
```

**Explanation:**

* First, sort by `DepartmentID` ascending.
* Within the same department, sort by `Age` descending.

**Result:**

```
Name     | Age | DepartmentID
---------+-----+--------------
Alice    | 30  | 101
Charlie  | 28  | 101
Bob      | 25  | 102
Diana    | 35  | 103
```

---

## **2. Aliases for Columns and Tables**

**Aliases** are temporary names given to **columns or tables** to make queries more readable.

### **2.1 Column Aliases**

Use the `AS` keyword (optional) to rename a column in the result.

```sql
SELECT Name AS EmployeeName, Age AS EmployeeAge FROM Employees;
```

**Result:**

```
EmployeeName | EmployeeAge
-------------+------------
Alice        | 30
Bob          | 25
Charlie      | 28
Diana        | 35
```

**Without AS (works the same):**

```sql
SELECT Name EmployeeName, Age EmployeeAge FROM Employees;
```

---

### **2.2 Table Aliases**

Table aliases simplify queries, especially **joins**:

```sql
SELECT e.Name, d.DepartmentName
FROM Employees e
JOIN Departments d ON e.DepartmentID = d.DepartmentID;
```

* `e` is an alias for `Employees`
* `d` is an alias for `Departments`

**Result:**

```
Name     | DepartmentName
---------+---------------
Alice    | IT
Charlie  | IT
Bob      | HR
Diana    | Finance
```

---

## **3. Hands-On Exercises**

**Exercise 1:**
Retrieve all employees’ names and ages and sort them by `Name` in ascending order.

**Exercise 2:**
Sort employees by `DepartmentID` ascending and `Age` descending.

**Exercise 3:**
Use column aliases to rename `Name` to `EmployeeName` and `Age` to `EmployeeAge`.

**Exercise 4:**
Create a `Departments` table with `DepartmentID` and `DepartmentName`. Assign table aliases and join it with `Employees` to display employee names and department names.

**Exercise 5:**
Sort the result of Exercise 4 by `DepartmentName` in ascending order.

---

## **4. ASCII Diagram: Sorting and Aliases**

```
Employees Table
+-----------+---------+-----+--------------+
| EmployeeID| Name    | Age | DepartmentID |
+-----------+---------+-----+--------------+
| 1         | Alice   | 30  | 101          |
| 2         | Bob     | 25  | 102          |
| 3         | Charlie | 28  | 101          |
| 4         | Diana   | 35  | 103          |
+-----------+---------+-----+--------------+

Query: SELECT Name AS EmployeeName, Age AS EmployeeAge FROM Employees ORDER BY Age DESC;

Result:
+--------------+-------------+
| EmployeeName | EmployeeAge |
+--------------+-------------+
| Diana        | 35          |
| Alice        | 30          |
| Charlie      | 28          |
| Bob          | 25          |
+--------------+-------------+
```

---

✅ This tutorial covers **ORDER BY for sorting, column and table aliases, and hands-on exercises** to practice reading and formatting query results.

