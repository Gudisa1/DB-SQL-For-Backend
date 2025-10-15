
# **SQL Joins – INNER, LEFT, RIGHT**

---

## **1. Introduction to Joins**

In relational databases, data is often stored in **multiple related tables**.
**Joins** allow us to **combine rows from two or more tables** based on a related column, typically a **primary key** and a **foreign key**.

**Real-world example:**

* You have an `Employees` table and a `Departments` table.
* You want to list each employee with their department name.
* Joins let you do this efficiently.

**Key Join Types:**

| Join Type | Description                                                                 |
| --------- | --------------------------------------------------------------------------- |
| `INNER`   | Returns only rows that have matching values in both tables                  |
| `LEFT`    | Returns all rows from the left table, and matched rows from the right table |
| `RIGHT`   | Returns all rows from the right table, and matched rows from the left table |

---

## **2. Example Tables**

### **Employees Table**

| EmployeeID | Name    | DepartmentID |
| ---------- | ------- | ------------ |
| 1          | Alice   | 101          |
| 2          | Bob     | 102          |
| 3          | Charlie | 101          |
| 4          | Diana   | NULL         |

### **Departments Table**

| DepartmentID | DepartmentName |
| ------------ | -------------- |
| 101          | IT             |
| 102          | HR             |
| 103          | Finance        |

---

## **3. INNER JOIN – Only Matching Rows**

`INNER JOIN` returns rows **where there is a match** in both tables.

### **Syntax**

```sql
SELECT columns
FROM table1
INNER JOIN table2
ON table1.column = table2.column;
```

### **Example**

```sql
SELECT e.Name, d.DepartmentName
FROM Employees e
INNER JOIN Departments d
ON e.DepartmentID = d.DepartmentID;
```

**Result:**

```
Name     | DepartmentName
---------+---------------
Alice    | IT
Charlie  | IT
Bob      | HR
```

**Explanation:**

* Only employees with a valid `DepartmentID` are returned.
* Diana is excluded because her `DepartmentID` is `NULL`.

**ASCII Diagram:**

```
Employees      Departments
+------+----+  +----+--------------+
| ID   |Dept|  | ID | Name         |
+------+----+  +----+--------------+
| 1    |101 |  |101 | IT           |
| 2    |102 |  |102 | HR           |
| 3    |101 |  |103 | Finance      |
| 4    |NULL|                     |

INNER JOIN → Only matched IDs
Result: Alice-IT, Charlie-IT, Bob-HR
```

---

## **4. LEFT JOIN – All Left, Matching Right**

`LEFT JOIN` returns **all rows from the left table**, and the matched rows from the right table.

* If no match is found, `NULL` is shown for the right table.

### **Syntax**

```sql
SELECT columns
FROM table1
LEFT JOIN table2
ON table1.column = table2.column;
```

### **Example**

```sql
SELECT e.Name, d.DepartmentName
FROM Employees e
LEFT JOIN Departments d
ON e.DepartmentID = d.DepartmentID;
```

**Result:**

```
Name     | DepartmentName
---------+---------------
Alice    | IT
Charlie  | IT
Bob      | HR
Diana    | NULL
```

**Explanation:**

* Diana is included even though she has no department.

---

## **5. RIGHT JOIN – All Right, Matching Left**

`RIGHT JOIN` returns **all rows from the right table**, and the matched rows from the left table.

* If no match is found, `NULL` is shown for the left table.

### **Syntax**

```sql
SELECT columns
FROM table1
RIGHT JOIN table2
ON table1.column = table2.column;
```

### **Example**

```sql
SELECT e.Name, d.DepartmentName
FROM Employees e
RIGHT JOIN Departments d
ON e.DepartmentID = d.DepartmentID;
```

**Result:**

```
Name     | DepartmentName
---------+---------------
Alice    | IT
Charlie  | IT
Bob      | HR
NULL     | Finance
```

**Explanation:**

* All departments are shown.
* Finance has no employees yet, so `Name` is `NULL`.

---

## **6. Hands-On Exercises**

**Exercise 1:**
Use `INNER JOIN` to list all employees with their department names.

**Exercise 2:**
Use `LEFT JOIN` to list all employees with their department names, including those without departments.

**Exercise 3:**
Use `RIGHT JOIN` to list all departments and employees, including departments without employees.

**Exercise 4:**
Create a `Projects` table with `ProjectID`, `ProjectName`, `DepartmentID`.

* Use `INNER JOIN` to list projects along with department names.

**Exercise 5:**
Combine `LEFT JOIN` with `WHERE` to find employees who **do not belong to any department**.

---

## **7. Quick Reference ASCII Diagram**

```
Employees Table          Departments Table
+----+--------+----+    +----+----------------+
|ID  | Name   | Dept|    |ID  | DepartmentName|
+----+--------+----+    +----+----------------+
|1   | Alice  |101 |    |101 | IT             |
|2   | Bob    |102 |    |102 | HR             |
|3   | Charlie|101 |    |103 | Finance        |
|4   | Diana  |NULL|                     |

INNER JOIN Result
+--------+----------------+
| Name   | DepartmentName |
+--------+----------------+
| Alice  | IT             |
| Charlie| IT             |
| Bob    | HR             |

LEFT JOIN Result
+--------+----------------+
| Name   | DepartmentName |
+--------+----------------+
| Alice  | IT             |
| Charlie| IT             |
| Bob    | HR             |
| Diana  | NULL           |

RIGHT JOIN Result
+--------+----------------+
| Name   | DepartmentName |
+--------+----------------+
| Alice  | IT             |
| Charlie| IT             |
| Bob    | HR             |
| NULL   | Finance        |
```

---

✅ This tutorial covers **INNER, LEFT, RIGHT joins**, includes **step-by-step explanations, ASCII diagrams, real-world context, and hands-on exercises**, fully aligned with your teaching prompt.

