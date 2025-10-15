
# **Basic SQL – SELECT Queries and Filtering**

## **1. Introduction to SQL**

**SQL (Structured Query Language)** is the standard language used to **communicate with relational databases**.
It allows you to:

* Retrieve data
* Insert, update, and delete records
* Create and manage tables

**Real-world example:**
A library wants to find all books written by a certain author. SQL allows you to query the database quickly:

```sql
SELECT * FROM Books WHERE Author = 'J.K. Rowling';
```

---

## **2. The SELECT Statement**

The **SELECT** statement is used to **retrieve data from a table**.

### **Basic Syntax**

```sql
SELECT column1, column2, ...
FROM table_name;
```

* `column1, column2` – the columns you want to retrieve
* `table_name` – the table you are querying

### **Example Table: Employees**

| EmployeeID | Name    | Age | DepartmentID |
| ---------- | ------- | --- | ------------ |
| 1          | Alice   | 30  | 101          |
| 2          | Bob     | 25  | 102          |
| 3          | Charlie | 28  | 101          |

**Query:**

```sql
SELECT Name, Age FROM Employees;
```

**Result:**

```
Name     | Age
---------+----
Alice    | 30
Bob      | 25
Charlie  | 28
```

---

## **3. SELECT All Columns**

To retrieve all columns, use `*`:

```sql
SELECT * FROM Employees;
```

**Result:**

```
EmployeeID | Name    | Age | DepartmentID
-----------+---------+-----+--------------
1          | Alice   | 30  | 101
2          | Bob     | 25  | 102
3          | Charlie | 28  | 101
```

---

## **4. Filtering Data with WHERE**

The **WHERE clause** filters rows based on a condition.

### **Syntax**

```sql
SELECT column1, column2
FROM table_name
WHERE condition;
```

**Operators:**

* `=` Equal
* `>` Greater than
* `<` Less than
* `>=` Greater or equal
* `<=` Less or equal
* `!=` Not equal
* `AND`, `OR` Combine multiple conditions

---

### **Examples**

**1. Filter by exact match**

```sql
SELECT Name, Age FROM Employees WHERE DepartmentID = 101;
```

**Result:**

```
Name     | Age
---------+----
Alice    | 30
Charlie  | 28
```

**2. Filter by age**

```sql
SELECT Name, Age FROM Employees WHERE Age > 25;
```

**Result:**

```
Name     | Age
---------+----
Alice    | 30
Charlie  | 28
```

**3. Combine conditions**

```sql
SELECT Name, Age FROM Employees WHERE Age > 25 AND DepartmentID = 101;
```

**Result:**

```
Name     | Age
---------+----
Alice    | 30
Charlie  | 28
```

---

## **5. Using LIKE for Pattern Matching**

The `LIKE` operator allows you to filter rows based on patterns.

* `%` – any sequence of characters
* `_` – any single character

**Example:**

```sql
SELECT Name FROM Employees WHERE Name LIKE 'A%';
```

**Result:**

```
Name
-----
Alice
```

---

## **6. Sorting Results with ORDER BY**

`ORDER BY` arranges query results in **ascending (ASC)** or **descending (DESC)** order.

**Example:**

```sql
SELECT Name, Age FROM Employees ORDER BY Age DESC;
```

**Result:**

```
Name     | Age
---------+----
Alice    | 30
Charlie  | 28
Bob      | 25
```

---

## **7. Limit the Number of Results**

`LIMIT` restricts the number of rows returned.

```sql
SELECT * FROM Employees ORDER BY Age ASC LIMIT 2;
```

**Result:**

```
EmployeeID | Name | Age | DepartmentID
-----------+------+-----+--------------
2          | Bob  | 25  | 102
3          | Charlie | 28 | 101
```

---

## **8. Hands-On Exercises**

**Exercise 1:**
Retrieve all columns from the `Employees` table.

**Exercise 2:**
Select only the `Name` and `DepartmentID` columns from `Employees`.

**Exercise 3:**
List all employees who are older than 27.

**Exercise 4:**
Find employees in department 101 whose age is less than 30.

**Exercise 5:**
Use `LIKE` to find employees whose names start with “C”.

**Exercise 6:**
Sort all employees by age in descending order.

**Exercise 7:**
Select the first 2 employees with the lowest age.

---

## **9. Quick ASCII Diagram for SELECT and WHERE**

```
Employees Table
+-----------+---------+-----+--------------+
| EmployeeID| Name    | Age | DepartmentID |
+-----------+---------+-----+--------------+
| 1         | Alice   | 30  | 101          |
| 2         | Bob     | 25  | 102          |
| 3         | Charlie | 28  | 101          |
+-----------+---------+-----+--------------+

Query: SELECT Name, Age FROM Employees WHERE Age > 25;

Result:
+---------+-----+
| Name    | Age |
+---------+-----+
| Alice   | 30  |
| Charlie | 28  |
+---------+-----+
```

---

This tutorial covers **SELECT queries, filtering with WHERE, pattern matching, sorting, and limiting results**, along with **hands-on exercises** for practice.
