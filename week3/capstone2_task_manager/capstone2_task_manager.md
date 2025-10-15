

# **Capstone Project 2: Task Manager Database – Walkthrough**

---

## **1. Project Overview**

**Goal:** Build a **Task Manager Database** that manages users, tasks, priorities, categories, assignments, and comments.

**Learning Objectives:**

* Design relational databases with proper **constraints and relationships**.
* Populate tables with **sample data**.
* Perform **complex SQL queries** using **joins, filters, aggregations, and subqueries**.
* Use **transactions** to maintain data integrity.
* Optimize queries with **indexes**.

---

## **2. Database Schema**

### **2.1 Users Table**

```sql
CREATE TABLE Users (
    UserID INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    Email TEXT UNIQUE NOT NULL,
    Role TEXT NOT NULL CHECK (Role IN ('Admin', 'Manager', 'Regular'))
);
```

### **2.2 Priorities Table**

```sql
CREATE TABLE Priorities (
    PriorityID INTEGER PRIMARY KEY,
    Level TEXT UNIQUE NOT NULL,
    Description TEXT
);
```

### **2.3 Categories Table**

```sql
CREATE TABLE Categories (
    CategoryID INTEGER PRIMARY KEY,
    Name TEXT UNIQUE NOT NULL
);
```

### **2.4 Tasks Table**

```sql
CREATE TABLE Tasks (
    TaskID INTEGER PRIMARY KEY,
    Title TEXT NOT NULL,
    UserID INTEGER NOT NULL,
    PriorityID INTEGER NOT NULL,
    CategoryID INTEGER NOT NULL,
    Status TEXT NOT NULL CHECK(Status IN ('Pending', 'In Progress', 'Completed')),
    CreatedAt DATETIME DEFAULT CURRENT_TIMESTAMP,
    DueDate DATE,
    FOREIGN KEY(UserID) REFERENCES Users(UserID),
    FOREIGN KEY(PriorityID) REFERENCES Priorities(PriorityID),
    FOREIGN KEY(CategoryID) REFERENCES Categories(CategoryID)
);
```

### **2.5 TaskAssignments Table**

```sql
CREATE TABLE TaskAssignments (
    AssignmentID INTEGER PRIMARY KEY,
    TaskID INTEGER NOT NULL,
    UserID INTEGER NOT NULL,
    FOREIGN KEY(TaskID) REFERENCES Tasks(TaskID) ON DELETE CASCADE,
    FOREIGN KEY(UserID) REFERENCES Users(UserID) ON DELETE CASCADE
);
```

### **2.6 Comments Table**

```sql
CREATE TABLE Comments (
    CommentID INTEGER PRIMARY KEY,
    TaskID INTEGER NOT NULL,
    UserID INTEGER NOT NULL,
    Content TEXT NOT NULL,
    CreatedAt DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(TaskID) REFERENCES Tasks(TaskID) ON DELETE CASCADE,
    FOREIGN KEY(UserID) REFERENCES Users(UserID) ON DELETE CASCADE
);
```

---

## **3. Sample Data**

### **3.1 Users**

```sql
INSERT INTO Users VALUES (1, 'Alice', 'alice@example.com', 'Admin');
INSERT INTO Users VALUES (2, 'Bob', 'bob@example.com', 'Manager');
INSERT INTO Users VALUES (3, 'Charlie', 'charlie@example.com', 'Regular');
INSERT INTO Users VALUES (4, 'Diana', 'diana@example.com', 'Regular');
INSERT INTO Users VALUES (5, 'Eve', 'eve@example.com', 'Manager');
```

### **3.2 Priorities**

```sql
INSERT INTO Priorities VALUES (1, 'High', 'Urgent tasks');
INSERT INTO Priorities VALUES (2, 'Medium', 'Important but not urgent');
INSERT INTO Priorities VALUES (3, 'Low', 'Can be delayed');
```

### **3.3 Categories**

```sql
INSERT INTO Categories VALUES (1, 'Work');
INSERT INTO Categories VALUES (2, 'Personal');
INSERT INTO Categories VALUES (3, 'Shopping');
INSERT INTO Categories VALUES (4, 'Fitness');
```

### **3.4 Tasks**

```sql
INSERT INTO Tasks VALUES (101, 'Finish Report', 1, 1, 1, 'Pending', '2025-10-15', '2025-10-20');
INSERT INTO Tasks VALUES (102, 'Buy Groceries', 2, 2, 3, 'Pending', '2025-10-14', '2025-10-18');
INSERT INTO Tasks VALUES (103, 'Gym Workout', 3, 3, 4, 'Completed', '2025-10-10', '2025-10-12');
INSERT INTO Tasks VALUES (104, 'Prepare Presentation', 1, 1, 1, 'In Progress', '2025-10-12', '2025-10-19');
INSERT INTO Tasks VALUES (105, 'Doctor Appointment', 4, 2, 2, 'Pending', '2025-10-13', '2025-10-21');
```

### **3.5 TaskAssignments**

```sql
INSERT INTO TaskAssignments VALUES (1, 101, 1);
INSERT INTO TaskAssignments VALUES (2, 101, 2);
INSERT INTO TaskAssignments VALUES (3, 102, 2);
INSERT INTO TaskAssignments VALUES (4, 103, 3);
INSERT INTO TaskAssignments VALUES (5, 104, 1);
INSERT INTO TaskAssignments VALUES (6, 104, 3);
INSERT INTO TaskAssignments VALUES (7, 105, 4);
```

### **3.6 Comments**

```sql
INSERT INTO Comments VALUES (1, 101, 1, 'Started working on report.');
INSERT INTO Comments VALUES (2, 101, 2, 'Will review draft tomorrow.');
INSERT INTO Comments VALUES (3, 102, 2, 'Bought groceries today.');
INSERT INTO Comments VALUES (4, 104, 3, 'Added slides for presentation.');
```

---

## **4. Practice Queries with Expected Output**

### **4.1 Filter Tasks by User and Priority**

```sql
SELECT t.Title, t.Status, p.Level AS Priority
FROM Tasks t
INNER JOIN Priorities p ON t.PriorityID = p.PriorityID
WHERE t.UserID = 1 AND p.Level = 'High';
```

**Expected Output:**

```
Title               | Status
--------------------|-----------
Finish Report       | Pending
Prepare Presentation| In Progress
```

### **4.2 Tasks with Multiple Assignments**

```sql
SELECT t.Title, u.Name AS AssignedUser
FROM Tasks t
INNER JOIN TaskAssignments ta ON t.TaskID = ta.TaskID
INNER JOIN Users u ON ta.UserID = u.UserID
WHERE t.TaskID = 101;
```

**Expected Output:**

```
Title          | AssignedUser
---------------|-------------
Finish Report  | Alice
Finish Report  | Bob
```

### **4.3 Aggregate Tasks per Status**

```sql
SELECT Status, COUNT(*) AS TaskCount
FROM Tasks
GROUP BY Status;
```

**Expected Output:**

```
Status       | TaskCount
-------------|-----------
Pending      | 3
In Progress  | 1
Completed    | 1
```

### **4.4 Tasks Due Soon**

```sql
SELECT t.Title, t.DueDate
FROM Tasks t
WHERE t.DueDate <= DATE('now', '+3 day');
```

**Expected Output:** (assuming today = 2025-10-15)

```
Title          | DueDate
---------------|----------
Finish Report  | 2025-10-20
```

### **4.5 Subquery Example**

* Users with more than 1 task:

```sql
SELECT Name
FROM Users
WHERE UserID IN (
    SELECT UserID
    FROM Tasks
    GROUP BY UserID
    HAVING COUNT(*) > 1
);
```

**Expected Output:**

```
Name
-----
Alice
```

---

## **5. Transactions Example**

**Assign a new task to multiple users:**

```sql
BEGIN TRANSACTION;

INSERT INTO Tasks (TaskID, Title, UserID, PriorityID, CategoryID, Status, CreatedAt, DueDate)
VALUES (106, 'Team Meeting', 1, 2, 1, 'Pending', '2025-10-15', '2025-10-17');

INSERT INTO TaskAssignments (TaskID, UserID) VALUES (106, 1);
INSERT INTO TaskAssignments (TaskID, UserID) VALUES (106, 2);
INSERT INTO TaskAssignments (TaskID, UserID) VALUES (106, 3);

COMMIT;
```

**Rollback Example:**

```sql
BEGIN TRANSACTION;
-- some operation fails
ROLLBACK; -- restores database to previous state
```

---

## **6. Indexing for Performance**

```sql
CREATE INDEX idx_tasks_user_status ON Tasks(UserID, Status);
CREATE INDEX idx_taskassignments_user ON TaskAssignments(UserID);
CREATE INDEX idx_tasks_due ON Tasks(DueDate);
```

* Improves query speed for filtering tasks by user, status, or due date.

---

## **7. Suggested ASCII ER Diagram**

```
Users (1) ──< Tasks (Many) >── Priorities
      |           |
      |           v
      |      Categories
      |
      v
TaskAssignments (Many-to-Many)
      |
      v
Comments (Many)
```

---

## **8. Advanced Exercises**

1. Assign multiple tasks to multiple users using **transactions**.
2. Find top 3 users with the most **pending tasks**.
3. Aggregate tasks per category and per priority.
4. Retrieve all comments for tasks assigned to “Bob” in High priority category.
5. Update status of overdue tasks to “Pending” using **UPDATE with subquery**.
6. Delete a user and verify **ON DELETE CASCADE** removes related assignments/comments.
7. Optimize a query filtering tasks by `Status` and `DueDate` using **indexes**.

---

✅ **Outcome:** Students get **hands-on experience with database design, constraints, relationships, transactions, advanced queries, and optimization**, simulating a **real-world task management system**.

---

