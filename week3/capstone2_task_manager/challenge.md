# **Capstone Project 2 – Advanced Task Manager Database**

### **Project Goals:**

1. Design a **fully relational database** with multiple tables, strong constraints, and realistic relationships.
2. Support **advanced query scenarios**: filtering, sorting, aggregation, joins, subqueries.
3. Include **indexing and optimization** for performance.
4. Include **transactions** and **data integrity** rules to simulate real-world operations.
5. Give students **hands-on experience with database design decisions**, not just query writing.

---

## **1. Tables and Relationships**

### **Users Table**

```
Users
+--------+---------+------------------+---------+
| UserID | Name    | Email            | Role    |
+--------+---------+------------------+---------+
```

* `Role` can be Admin, Manager, Regular
* Constraints: `UserID` PK, `Email` UNIQUE, `Name` NOT NULL

### **Priorities Table**

```
Priorities
+------------+---------+-------------+
| PriorityID | Level   | Description |
+------------+---------+-------------+
```

* High, Medium, Low
* `Level` UNIQUE

### **Categories Table**

```
Categories
+-----------+----------------+
| CategoryID| Name           |
+-----------+----------------+
```

* Examples: Work, Personal, Shopping, Fitness

### **Tasks Table**

```
Tasks
+-------+--------+------------------+------------+------------+---------+------------+-----------+
| TaskID| UserID | Title            | PriorityID | CategoryID | Status  | CreatedAt  | DueDate   |
+-------+--------+------------------+------------+------------+---------+------------+-----------+
```

* `Status` → ENUM: Pending, In Progress, Completed
* Constraints: PK `TaskID`, FK `UserID`, FK `PriorityID`, FK `CategoryID`, NOT NULL for `Title`, `PriorityID`, `CategoryID`, `Status`

### **Task Assignments Table**

```
TaskAssignments
+------------+--------+---------+
| AssignmentID| TaskID | UserID |
+------------+--------+---------+
```

* Supports **tasks assigned to multiple users**
* Composite FK (`TaskID`, `UserID`) → maintains referential integrity

### **Comments Table**

```
Comments
+-----------+--------+---------+---------------------+
| CommentID | TaskID | UserID  | Content             |
+-----------+--------+---------+---------------------+
```

* Each comment belongs to a task and is made by a user

---

## **2. Advanced Constraints and Features**

1. **UNIQUE constraints** for emails and priority names
2. **CHECK constraints** on Status (`Status IN ('Pending', 'In Progress', 'Completed')`)
3. **FOREIGN KEYS** with `ON DELETE CASCADE` for Tasks → Comments, TaskAssignments → Tasks/Users
4. **NOT NULL** for essential fields (Title, PriorityID, CategoryID, Status)

---

## **3. Sample Queries (Realistic Scenarios)**

### **3.1 Filtering Tasks**

* Tasks due in next 3 days, High priority, assigned to Alice:

```sql
SELECT t.Title, t.DueDate, u.Name AS AssignedUser, p.Level AS Priority
FROM Tasks t
INNER JOIN TaskAssignments ta ON t.TaskID = ta.TaskID
INNER JOIN Users u ON ta.UserID = u.UserID
INNER JOIN Priorities p ON t.PriorityID = p.PriorityID
WHERE u.Name = 'Alice' AND p.Level = 'High' AND t.DueDate <= DATE('now', '+3 day');
```

### **3.2 Aggregation**

* Count tasks per status per category:

```sql
SELECT c.Name AS Category, t.Status, COUNT(*) AS TaskCount
FROM Tasks t
INNER JOIN Categories c ON t.CategoryID = c.CategoryID
GROUP BY c.Name, t.Status;
```

### **3.3 Subqueries**

* Users who have **more than 5 pending tasks**:

```sql
SELECT u.Name, u.Email
FROM Users u
WHERE (SELECT COUNT(*) FROM Tasks t
       INNER JOIN TaskAssignments ta ON t.TaskID = ta.TaskID
       WHERE t.Status = 'Pending' AND ta.UserID = u.UserID) > 5;
```

### **3.4 Transactions**

* Assign a task to multiple users safely:

```sql
BEGIN TRANSACTION;
INSERT INTO TaskAssignments (TaskID, UserID) VALUES (101, 1);
INSERT INTO TaskAssignments (TaskID, UserID) VALUES (101, 2);
COMMIT;
```

### **3.5 Indexing**

* Index for fast lookup of tasks by user and status:

```sql
CREATE INDEX idx_tasks_user_status ON TaskAssignments(UserID, TaskID);
CREATE INDEX idx_tasks_priority_status ON Tasks(PriorityID, Status);
```

---

## **4. Capstone Project Challenge**

Students are expected to:

1. **Design full database schema** with all tables, constraints, and indexes.
2. **Populate tables** with realistic sample data (at least 20–30 users, 100 tasks, 50 comments).
3. **Write complex queries**:

   * Filter tasks by multiple criteria (user, category, priority, status, due date)
   * Aggregate tasks per user/category/status
   * Use subqueries and joins
4. **Test transactions**:

   * Safely assign tasks to multiple users
   * Update task status in bulk with rollback safety
5. **Optimize queries** using indexes and analyze performance (`EXPLAIN QUERY PLAN`).

---

## **5. Suggested ASCII ER Diagram for Students**

```
+---------+        +-------+         +------------+
| Users   | 1    M | Tasks | M     1| Priorities |
+---------+        +-------+         +------------+
      |                |
      |                |
      | M              | 1
      v                v
+----------------+  +-----------+
| TaskAssignments|  | Categories|
+----------------+  +-----------+
      |
      v
+-------------+
| Comments    |
+-------------+
```

---

## **6. Hands-On Exercises (Advanced)**

1. Assign 3 tasks to 2–3 users each using transactions.
2. Find top 3 users with most pending tasks.
3. Count number of tasks per category and per priority.
4. Retrieve all comments for tasks assigned to “Alice” in High priority category.
5. Add a new index to optimize queries filtering by `Status` and `DueDate`.
6. Update all overdue tasks to “Pending” and rollback the operation for testing.

---

✅ This version of **Capstone Project 2** is now **realistic, challenging, and suitable for a final project**, with:

* Complex table relationships
* Constraints & referential integrity
* Transactions
* Indexing and query optimization
* Advanced SQL practice


