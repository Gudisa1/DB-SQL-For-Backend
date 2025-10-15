

# **Subqueries, Nested Queries, and Filtering Aggregated Data in SQL**

---

## **1. Introduction to Subqueries**

A **subquery** (or nested query) is a **query inside another SQL query**.
It allows you to **use the result of one query in another query**.

**Real-world analogy:**

* Imagine you ask your manager:

  > “Which employees earn more than the average salary?”
* First, you calculate the average salary (inner query), then find employees earning more than that (outer query).

**Benefits of subqueries:**

* Helps break complex queries into simpler steps.
* Can be used in `SELECT`, `WHERE`, and `FROM` clauses.

---

## **2. Example Tables**

### **Employees Table**

| EmployeeID | Name    | Age | Salary | DepartmentID |
| ---------- | ------- | --- | ------ | ------------ |
| 1          | Alice   | 30  | 5000   | 101          |
| 2          | Bob     | 25  | 4000   | 102          |
| 3          | Charlie | 28  | 4500   | 101          |
| 4          | Diana   | 35  | 6000   | 103          |
| 5          | Edward  | 40  | 7000   | 101          |

---

## **3. Subqueries in the WHERE Clause**

### **3.1 Example: Employees earning more than average salary**

**Step 1:** Find average salary:

```sql
SELECT AVG(Salary) AS AvgSalary FROM Employees;
```

* Result: 5300

**Step 2:** Use subquery to filter employees:

```sql
SELECT Name, Salary
FROM Employees
WHERE Salary > (SELECT AVG(Salary) FROM Employees);
```

**Result:**

```
Name    | Salary
--------+-------
Diana   | 6000
Edward  | 7000
```

**Explanation:**

* The inner query `(SELECT AVG(Salary)...)` calculates 5300.
* Outer query selects employees earning more than 5300.

---

### **3.2 Example: Employees in the department with the highest average salary**

```sql
SELECT Name, DepartmentID
FROM Employees
WHERE DepartmentID = (
    SELECT DepartmentID
    FROM Employees
    GROUP BY DepartmentID
    ORDER BY AVG(Salary) DESC
    LIMIT 1
);
```

**Explanation:**

* Inner query finds the department with the highest average salary.
* Outer query lists employees in that department.

---

## **4. Subqueries in the FROM Clause**

You can use a subquery as a **temporary table**.

```sql
SELECT DeptAvg.DepartmentID, DeptAvg.AvgSalary
FROM (
    SELECT DepartmentID, AVG(Salary) AS AvgSalary
    FROM Employees
    GROUP BY DepartmentID
) AS DeptAvg
WHERE DeptAvg.AvgSalary > 5000;
```

**Explanation:**

* Inner query calculates average salary per department.
* Outer query filters departments with average salary > 5000.

**ASCII Diagram of FROM Subquery:**

```
Employees Table
+-----------+--------+-----+--------+--------------+
| EmployeeID| Name   | Age | Salary | DepartmentID |
+-----------+--------+-----+--------+--------------+
| 1         | Alice  | 30  | 5000   | 101          |
| 2         | Bob    | 25  | 4000   | 102          |
| 3         | Charlie| 28  | 4500   | 101          |
| 4         | Diana  | 35  | 6000   | 103          |
| 5         | Edward | 40  | 7000   | 101          |
+-----------+--------+-----+--------+--------------+

Step 1: Compute average salary per department
DeptAvg
+-------------+----------+
| DepartmentID| AvgSalary|
+-------------+----------+
| 101         | 5500     |
| 102         | 4000     |
| 103         | 6000     |
+-------------+----------+

Step 2: Filter departments with AvgSalary > 5000
Result: Department 101 and 103
```

---

## **5. Filtering Aggregated Data with HAVING**

Sometimes you need to **filter results after aggregation**.

**Example: Departments with more than 2 employees**

```sql
SELECT DepartmentID, COUNT(*) AS NumEmployees
FROM Employees
GROUP BY DepartmentID
HAVING COUNT(*) > 2;
```

**Result:**

```
DepartmentID | NumEmployees
-------------+-------------
101          | 3
```

**Explanation:**

* `GROUP BY` groups employees by department.
* `HAVING` filters groups after aggregation.

---

### **Combining Subqueries and HAVING**

**Example:** Departments where **average salary exceeds overall average salary**

```sql
SELECT DepartmentID, AVG(Salary) AS AvgDeptSalary
FROM Employees
GROUP BY DepartmentID
HAVING AVG(Salary) > (SELECT AVG(Salary) FROM Employees);
```

**Result:**

```
DepartmentID | AvgDeptSalary
-------------+--------------
101          | 5500
103          | 6000
```

**Explanation:**

* Inner query: calculates overall average salary.
* Outer query: filters departments exceeding that average.

---

## **6. Hands-On Exercises**

**Exercise 1:**
Write a subquery to find employees younger than the **average age**.

**Exercise 2:**
Find the employee(s) with the **highest salary** using a subquery.

**Exercise 3:**
List departments where the total salary exceeds 10,000.

**Exercise 4:**
Use a subquery in the `FROM` clause to calculate the **average salary per department**, then display departments with `AvgSalary > 5000`.

**Exercise 5:**
Combine `HAVING` and subqueries: find departments where the number of employees is greater than the **average number of employees per department**.

---

## **7. Quick Reference ASCII Diagram**

```
Employees Table
+-----------+--------+-----+--------+--------------+
| EmployeeID| Name   | Age | Salary | DepartmentID |
+-----------+--------+-----+--------+--------------+
| 1         | Alice  | 30  | 5000   | 101          |
| 2         | Bob    | 25  | 4000   | 102          |
| 3         | Charlie| 28  | 4500   | 101          |
| 4         | Diana  | 35  | 6000   | 103          |
| 5         | Edward | 40  | 7000   | 101          |
+-----------+--------+-----+--------+--------------+

Subquery Example: Employees earning more than average
1. Compute AVG(Salary) → 5300
2. Filter: Salary > 5300
Result: Diana, Edward
```

---

✅ This tutorial covers **subqueries, nested queries, and filtering aggregated data** with **step-by-step explanations, ASCII diagrams, real-world context, and exercises**, fully aligned with your detailed teaching prompt.

