

# **Blog Database Cheatsheet: Users, Posts, Comments**

---

## **1. Database Tables & Relationships**

### **Users Table**

```
+--------+---------+------------------+-----+
| UserID | Username| Email            | Age |
+--------+---------+------------------+-----+
| 1      | Alice   | alice@example.com| 30  |
| 2      | Bob     | bob@example.com  | 25  |
| 3      | Charlie | charlie@example.com|28 |
+--------+---------+------------------+-----+
```

### **Posts Table**

```
+-------+--------+----------------+----------------+
| PostID| UserID | Title          | CreatedAt      |
+-------+--------+----------------+----------------+
| 101   | 1      | My First Blog  | 2025-10-15 10:00|
| 102   | 1      | Travel Tips    | 2025-10-16 12:00|
| 103   | 2      | Cooking Secrets| 2025-10-17 15:00|
+-------+--------+----------------+----------------+
```

### **Comments Table**

```
+----------+--------+--------+-----------------------+----------------+
| CommentID| PostID | UserID | CommentText           | CreatedAt      |
+----------+--------+--------+-----------------------+----------------+
| 1001     | 101    | 2      | Great post, Alice!    | 2025-10-15 11:00|
| 1002     | 101    | 3      | Thanks for sharing!   | 2025-10-15 11:30|
| 1003     | 102    | 3      | Very helpful travel.. | 2025-10-16 13:00|
| 1004     | 103    | 1      | Yummy recipe!         | 2025-10-17 16:00|
+----------+--------+--------+-----------------------+----------------+
```

---

## **2. Entity Relationships**

```
Users (1) ──< Posts (Many) ──< Comments (Many)
        \                     /
         \--< Comments (Many)/
```

* **Users → Posts:** One-to-Many
* **Posts → Comments:** One-to-Many
* **Users → Comments:** One-to-Many

---

## **3. Quick SQL Reference**

### **3.1 Basic Queries**

* List all users:

```sql
SELECT * FROM Users;
```

* List all posts with author:

```sql
SELECT p.Title, u.Username
FROM Posts p
INNER JOIN Users u ON p.UserID = u.UserID;
```

* List all comments with post title and commenter:

```sql
SELECT c.CommentText, p.Title, u.Username
FROM Comments c
INNER JOIN Posts p ON c.PostID = p.PostID
INNER JOIN Users u ON c.UserID = u.UserID;
```

---

### **3.2 Aggregation Queries**

* Count comments per post:

```sql
SELECT p.Title, COUNT(c.CommentID) AS NumComments
FROM Posts p
LEFT JOIN Comments c ON p.PostID = c.PostID
GROUP BY p.Title;
```

* Count posts per user:

```sql
SELECT u.Username, COUNT(p.PostID) AS NumPosts
FROM Users u
LEFT JOIN Posts p ON u.UserID = p.UserID
GROUP BY u.Username;
```

* Users who commented on their own posts:

```sql
SELECT u.Username, c.CommentText
FROM Comments c
INNER JOIN Users u ON c.UserID = u.UserID
INNER JOIN Posts p ON c.PostID = p.PostID
WHERE u.UserID = p.UserID;
```

---

### **3.3 Filtering Examples**

* Departments (posts) with more than 1 comment:

```sql
SELECT p.Title, COUNT(c.CommentID) AS NumComments
FROM Posts p
LEFT JOIN Comments c ON p.PostID = c.PostID
GROUP BY p.Title
HAVING COUNT(c.CommentID) > 1;
```

* Employees (users) who wrote posts with no comments:

```sql
SELECT u.Username
FROM Users u
LEFT JOIN Posts p ON u.UserID = p.UserID
LEFT JOIN Comments c ON p.PostID = c.PostID
GROUP BY u.Username
HAVING COUNT(c.CommentID) = 0;
```

---

## **4. Subqueries Examples**

* Employees (users) who commented on posts with highest number of comments:

```sql
SELECT u.Username
FROM Users u
WHERE u.UserID IN (
    SELECT c.UserID
    FROM Comments c
    GROUP BY c.PostID
    HAVING COUNT(c.CommentID) = (
        SELECT MAX(PostComments) 
        FROM (
            SELECT COUNT(*) AS PostComments 
            FROM Comments 
            GROUP BY PostID
        )
    )
);
```

* Posts with comments more than average comments per post:

```sql
SELECT p.Title
FROM Posts p
WHERE p.PostID IN (
    SELECT PostID
    FROM Comments
    GROUP BY PostID
    HAVING COUNT(*) > (SELECT AVG(NumComments) 
                       FROM (SELECT COUNT(*) AS NumComments FROM Comments GROUP BY PostID))
);
```

---

## **5. ASCII Map of Joins**

```
Users Table         Posts Table            Comments Table
+----+------+      +----+------+         +----------+--------+
|ID  |Name  |      |ID  |UserID|         |ID        |PostID  |
+----+------+      +----+------+         +----------+--------+
|1   |Alice |      |101 |1     |         |1001      |101     |
|2   |Bob   |      |102 |1     |         |1002      |101     |
|3   |Charlie|     |103 |2     |         |1003      |102     |
+----+------+      +----+------+         |1004      |103     |
                                          +----------+--------+

Examples:
- Users → Posts: INNER JOIN
- Posts → Comments: LEFT JOIN for counting comments
```

---

✅ **Cheatsheet Summary:**

* Tables: Users, Posts, Comments
* Relationships: One-to-Many (Users→Posts, Posts→Comments, Users→Comments)
* Quick SQL: SELECT, JOIN, COUNT, GROUP BY, HAVING, Subqueries
* ASCII diagrams: Visual map for joins and flow of queries

---

