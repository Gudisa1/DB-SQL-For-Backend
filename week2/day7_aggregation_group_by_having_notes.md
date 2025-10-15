

# **Aggregation Functions, GROUP BY, and HAVING in SQL**

---

## **1. Introduction to Aggregation Functions**

**Aggregation functions** allow you to **summarize or calculate values over multiple rows** in a table.

**Common aggregation functions:**

| Function  | Purpose                              |
| --------- | ------------------------------------ |
| `COUNT()` | Counts the number of rows            |
| `SUM()`   | Calculates the total sum of a column |
| `AVG()`   | Calculates the average value         |
| `MIN()`   | Returns the minimum value            |
| `MAX()`   | Returns the maximum value            |

**Real-world example:**
Imagine you have an `Employees` table and want to know:

* How many employees are in each department?
* What is the average salary in IT?
* Who is the oldest employee?

Aggregation functions help answer these questions efficiently.

---

## **2. Example Table: Employees**

| EmployeeID | Name    | Age | Salary | DepartmentID |
| ---------- | ------- | --- | ------ | ------------ |
| 1          | Alice   | 30  | 5000   | 101          |
| 2          | Bob     | 25  | 4000   | 102          |
| 3          | Charlie | 28  | 4500   | 101          |
| 4          | Diana   | 35  | 6000   | 103          |
| 5          | Edward  | 40  | 7000   | 101          |

---

## **3. Using Aggregation Functions**

### **3.1 COUNT() – Count Rows**

```sql
SELECT COUNT(*) AS TotalEmployees FROM Employees;
```

**Result:**

```
TotalEmployees
--------------
5
```

### **3.2 SUM() – Total Salary**

```sql
SELECT SUM(Salary) AS TotalSalary FROM Employees;
```

**Result:**

```
TotalSalary
-----------
26500
```

### **3.3 AVG() – Average Salary**

```sql
SELECT AVG(Salary) AS AvgSalary FROM Employees;
```

**Result:**

```
AvgSalary
----------
5300
```

### **3.4 MIN() – Minimum Salary**

```sql
SELECT MIN(Salary) AS MinSalary FROM Employees;
```

**Result:**

```
MinSalary
---------
4000
```

### **3.5 MAX() – Maximum Salary**

```sql
SELECT MAX(Salary) AS MaxSalary FROM Employees;
```

**Result:**

```
MaxSalary
---------
7000
```

---

## **4. GROUP BY – Aggregate Data by Category**

`GROUP BY` allows you to **group rows by one or more columns** and apply aggregation functions to each group.

**Example:** Count employees per department:

```sql
SELECT DepartmentID, COUNT(*) AS NumEmployees
FROM Employees
GROUP BY DepartmentID;
```

**Result:**

```
DepartmentID | NumEmployees
-------------+-------------
101          | 3
102          | 1
103          | 1
```

**Example:** Average salary per department:

```sql
SELECT DepartmentID, AVG(Salary) AS AvgSalary
FROM Employees
GROUP BY DepartmentID;
```

**Result:**

```
DepartmentID | AvgSalary
-------------+----------
101          | 5500
102          | 4000
103          | 6000
```

**ASCII Diagram of GROUP BY:**

```
Employees Table
+-----------+--------+-----+--------+--------------+
| EmployeeID| Name   | Age | Salary | DepartmentID |
+-----------+--------+-----+--------+--------------+
| 1         | Alice  | 30  | 5000   | 101          |
| 3         | Charlie| 28  | 4500   | 101          |
| 5         | Edward | 40  | 7000   | 101          |
| 2         | Bob    | 25  | 4000   | 102          |
| 4         | Diana  | 35  | 6000   | 103          |
+-----------+--------+-----+--------+--------------+

GROUP BY DepartmentID → COUNT(*) or AVG(Salary) per department
```

---

## **5. HAVING – Filter Groups**

`HAVING` works like `WHERE` but **filters after grouping**.

* `WHERE` filters rows **before aggregation**.
* `HAVING` filters groups **after aggregation**.

**Example:** Departments with more than 1 employee:

```sql
SELECT DepartmentID, COUNT(*) AS NumEmployees
FROM Employees
GROUP BY DepartmentID
HAVING COUNT(*) > 1;
```

**Result:**

```
DepartmentID | NumEmployees
-------------+-------------
101          | 3
```

**Example:** Departments with average salary greater than 5000:

```sql
SELECT DepartmentID, AVG(Salary) AS AvgSalary
FROM Employees
GROUP BY DepartmentID
HAVING AVG(Salary) > 5000;
```

**Result:**

```
DepartmentID | AvgSalary
-------------+----------
101          | 5500
103          | 6000
```

---

## **6. Hands-On Exercises**

**Exercise 1:**
Count the total number of employees in the company using `COUNT()`.

**Exercise 2:**
Calculate the total and average salary of all employees using `SUM()` and `AVG()`.

**Exercise 3:**
Find the highest and lowest salary using `MAX()` and `MIN()`.

**Exercise 4:**
Group employees by `DepartmentID` and count the number of employees per department.

**Exercise 5:**
Group employees by `DepartmentID` and find the average salary per department.

**Exercise 6:**
Use `HAVING` to find departments with more than 2 employees.

**Exercise 7:**
Use `HAVING` to find departments where the average salary exceeds 5000.

---

## **7. Quick Reference ASCII Diagram**

```
Employees Table
+-----------+--------+-----+--------+--------------+
| EmployeeID| Name   | Age | Salary | DepartmentID |
+-----------+--------+-----+--------+--------------+
| 1         | Alice  | 30  | 5000   | 101          |
| 3         | Charlie| 28  | 4500   | 101          |
| 5         | Edward | 40  | 7000   | 101          |
| 2         | Bob    | 25  | 4000   | 102          |
| 4         | Diana  | 35  | 6000   | 103          |
+-----------+--------+-----+--------+--------------+

GROUP BY DepartmentID → COUNT(*)
+-------------+-------------
| DepartmentID| NumEmployees|
+-------------+-------------
| 101         | 3           |
| 102         | 1           |
| 103         | 1           |
+-------------+-------------
```

---

✅ This tutorial covers **aggregation functions, GROUP BY, and HAVING** with **step-by-step examples, ASCII diagrams, real-world context, and exercises**, perfectly aligned with your prompt.

---

