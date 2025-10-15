
# **Database Normalization – 1NF, 2NF, 3NF**

---

## **1. Introduction to Normalization**

**Normalization** is the process of **organizing data in a database to reduce redundancy and avoid anomalies**.
It ensures **data integrity** and makes databases easier to maintain.

**Why it matters (real-world example):**
Imagine a **school database** storing student info:

| StudentID | Name  | Class | Teacher   | Subject |
| --------- | ----- | ----- | --------- | ------- |
| 1         | Alice | 5A    | Mr. Smith | Math    |
| 2         | Bob   | 5A    | Mr. Smith | Science |
| 3         | Alice | 5A    | Mr. Smith | Science |

**Problems in unnormalized table:**

* **Redundancy:** Alice and Mr. Smith info repeated.
* **Update anomalies:** Changing teacher’s name requires multiple updates.
* **Insertion anomalies:** Adding a new subject without a student may be impossible.
* **Deletion anomalies:** Deleting a student may remove info about a teacher.

Normalization solves these problems by dividing data into **multiple related tables**.

---

## **2. First Normal Form (1NF)**

**Goal:** Ensure that **each column contains atomic values**, and each row is unique.

**Rules for 1NF:**

1. Each column must contain **only one value** (no lists or sets).
2. Each row must be **unique** (usually enforced by a primary key).

**Example: Unnormalized Table**

```
Students
+-----------+--------+----------------+
| StudentID | Name   | Subjects       |
+-----------+--------+----------------+
| 1         | Alice  | Math, Science  |
| 2         | Bob    | Science        |
+-----------+--------+----------------+
```

**Problem:** `Subjects` column contains multiple values.

**Convert to 1NF (atomic values):**

```
StudentSubjects
+-----------+--------+--------+
| StudentID | Name   | Subject|
+-----------+--------+--------+
| 1         | Alice  | Math   |
| 1         | Alice  | Science|
| 2         | Bob    | Science|
+-----------+--------+--------+
```

✅ **Now each column has a single, atomic value.**

---

## **3. Second Normal Form (2NF)**

**Goal:** Remove **partial dependency**.

* Table must be in **1NF**.
* **Every non-key column must depend on the whole primary key**, not part of it.

**Real-world example:** Course Enrollment

**1NF Table:**

```
Enrollment
+----------+----------+--------+----------+
| StudentID| CourseID | Name   | Teacher  |
+----------+----------+--------+----------+
| 1        | 101      | Alice  | Mr. Smith|
| 2        | 101      | Bob    | Mr. Smith|
+----------+----------+--------+----------+
```

**Problem:** `Name` depends only on `StudentID`, not the combination `(StudentID, CourseID)`.

**Convert to 2NF: Split into two tables**

**Students Table**

```
+----------+--------+
| StudentID| Name   |
+----------+--------+
| 1        | Alice  |
| 2        | Bob    |
+----------+--------+
```

**Enrollments Table**

```
+----------+----------+----------+
| StudentID| CourseID | Teacher  |
+----------+----------+----------+
| 1        | 101      | Mr. Smith|
| 2        | 101      | Mr. Smith|
+----------+----------+----------+
```

✅ **Now all non-key columns depend on the whole primary key.**

---

## **4. Third Normal Form (3NF)**

**Goal:** Remove **transitive dependency**.

* Table must be in **2NF**.
* **Non-key columns must not depend on other non-key columns.**

**Example: Enrollment Table from 2NF**

```
+----------+----------+----------+
| StudentID| CourseID | Teacher  |
+----------+----------+----------+
| 1        | 101      | Mr. Smith|
| 2        | 101      | Mr. Smith|
+----------+----------+----------+
```

**Problem:** `Teacher` depends on `CourseID`, not the full primary key `(StudentID, CourseID)` → **transitive dependency**.

**Convert to 3NF: Create Courses Table**

```
Courses Table
+----------+---------+
| CourseID | Teacher |
+----------+---------+
| 101      | Mr. Smith|
+----------+---------+
```

**Enrollments Table**

```
+----------+----------+
| StudentID| CourseID |
+----------+----------+
| 1        | 101      |
| 2        | 101      |
+----------+----------+
```

✅ **Now every non-key column depends only on the primary key.**

**Final ER Diagram:**

```
Students
+----------+------+
| StudentID| Name |
+----------+------+

Courses
+---------+--------+
| CourseID| Teacher|
+---------+--------+

Enrollments
+----------+---------+
| StudentID| CourseID|
+----------+---------+
```

---

## **5. Summary Table of Normal Forms**

| Normal Form | Goal                       | Example Action                  |
| ----------- | -------------------------- | ------------------------------- |
| 1NF         | Atomic values, unique rows | Split multi-valued columns      |
| 2NF         | No partial dependency      | Split tables for composite keys |
| 3NF         | No transitive dependency   | Separate dependent columns      |

**Key Benefits of Normalization:**

* Reduces **data redundancy**
* Prevents **update, insert, delete anomalies**
* Makes database **more maintainable and efficient**

---

## **6. Hands-On Exercises**

**Exercise 1:**
Given a table:

```
Orders
+---------+---------+----------------+---------+
| OrderID | Customer| Products       | Price   |
+---------+---------+----------------+---------+
| 1       | Alice   | Pen, Notebook  | 20      |
| 2       | Bob     | Pencil         | 5       |
```

* Convert it to **1NF**.

**Exercise 2:**
Given a table:

```
Sales
+--------+--------+---------+----------+
| SaleID | ProdID | ProdName| Customer |
+--------+--------+---------+----------+
```

* Identify partial dependencies and convert to **2NF**.

**Exercise 3:**
Given a table:

```
EmployeeDept
+----------+--------+----------+
| EmpID    | DeptID | DeptName |
+----------+--------+----------+
```

* Identify transitive dependencies and convert to **3NF**.

**Exercise 4:**
Design a **Library Database** for Books, Authors, and Borrowers. Apply **1NF → 3NF** step by step. Draw ASCII ER diagrams.

**Exercise 5:**
Explain in your own words why **3NF prevents anomalies**, using a real-world example (like blog posts or school database).

---

## **7. Visual Workflow – Normalization Example (ASCII)**

```
Unnormalized Table (Redundant)
+----+--------+----------+----------+
|ID  | Name   | Course   | Teacher  |
+----+--------+----------+----------+
| 1  | Alice  | Math     | Mr. S   |
| 2  | Bob    | Math     | Mr. S   |
+----+--------+----------+----------+

1NF: Atomic values
+----+--------+--------+--------+
|ID  | Name   | Course | Teacher|
+----+--------+--------+--------+

2NF: Remove partial dependency
Students Table        Enrollments Table
+----+------+        +----+--------+
|ID  | Name |        |ID  | Course |
+----+------+        +----+--------+

3NF: Remove transitive dependency
Courses Table
+--------+--------+
|Course  | Teacher|
+--------+--------+
```

---

✅ **This tutorial covers database normalization (1NF, 2NF, 3NF), explains how to avoid redundancy and anomalies, includes ASCII diagrams, real-world examples, and exercises**, fully aligned with your teaching prompt.

