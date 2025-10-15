# **Capstone Project 1: Blog Database – Users, Posts, Comments**

---

## **1. Project Overview**

In this capstone project, you will:

1. Design a **blog database** with three main entities: **Users**, **Posts**, and **Comments**.
2. Define **relationships** and **constraints** between tables.
3. Populate tables with **sample data**.
4. Practice **SQL queries** using **joins** and **aggregation functions**.

**Learning Goal:**
This project combines everything learned so far: **table creation, relationships, constraints, DML operations, joins, and aggregation**.

---

## **2. Database Design**

### **2.1 Entities and Attributes**

| Table    | Columns                                                          | Notes                                                   |
| -------- | ---------------------------------------------------------------- | ------------------------------------------------------- |
| Users    | UserID (PK), Username, Email, Age                                | Primary key: UserID, Email unique                       |
| Posts    | PostID (PK), UserID (FK), Title, Content, CreatedAt              | Each post belongs to a user                             |
| Comments | CommentID (PK), PostID (FK), UserID (FK), CommentText, CreatedAt | Each comment belongs to a post and is written by a user |

---

### **2.2 Relationships**

* **Users → Posts**: One-to-Many (A user can have multiple posts)
* **Posts → Comments**: One-to-Many (A post can have multiple comments)
* **Users → Comments**: One-to-Many (A user can write multiple comments)

**ASCII ER Diagram:**

```
Users
+--------+---------+-----------------+
| UserID | Username| Email           |
+--------+---------+-----------------+
       1
       |
       | One-to-Many
       |
Posts
+-------+--------+-------+----------+
| PostID| UserID | Title | CreatedAt|
+-------+--------+-------+----------+
       1
       |
       | One-to-Many
       |
Comments
+----------+--------+---------+------------+
| CommentID| PostID | UserID  | CreatedAt  |
+----------+--------+---------+------------+
```

---

## **3. Create Tables with Constraints**

```sql
-- Users table
CREATE TABLE Users (
    UserID INTEGER PRIMARY KEY,
    Username TEXT NOT NULL,
    Email TEXT UNIQUE NOT NULL,
    Age INTEGER
);

-- Posts table
CREATE TABLE Posts (
    PostID INTEGER PRIMARY KEY,
    UserID INTEGER,
    Title TEXT NOT NULL,
    Content TEXT,
    CreatedAt DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (UserID) REFERENCES Users(UserID)
);

-- Comments table
CREATE TABLE Comments (
    CommentID INTEGER PRIMARY KEY,
    PostID INTEGER,
    UserID INTEGER,
    CommentText TEXT NOT NULL,
    CreatedAt DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (PostID) REFERENCES Posts(PostID),
    FOREIGN KEY (UserID) REFERENCES Users(UserID)
);
```

**Explanation:**

* **Primary keys** ensure each row is unique.
* **Foreign keys** maintain relationships between tables.
* `DEFAULT CURRENT_TIMESTAMP` automatically records the creation date.

---

## **4. Populate Tables with Sample Data**

```sql
-- Users
INSERT INTO Users VALUES (1, 'Alice', 'alice@example.com', 30);
INSERT INTO Users VALUES (2, 'Bob', 'bob@example.com', 25);
INSERT INTO Users VALUES (3, 'Charlie', 'charlie@example.com', 28);

-- Posts
INSERT INTO Posts VALUES (101, 1, 'My First Blog', 'Content of blog 1', '2025-10-15 10:00');
INSERT INTO Posts VALUES (102, 1, 'Travel Tips', 'Content of blog 2', '2025-10-16 12:00');
INSERT INTO Posts VALUES (103, 2, 'Cooking Secrets', 'Content of blog 3', '2025-10-17 15:00');

-- Comments
INSERT INTO Comments VALUES (1001, 101, 2, 'Great post, Alice!', '2025-10-15 11:00');
INSERT INTO Comments VALUES (1002, 101, 3, 'Thanks for sharing!', '2025-10-15 11:30');
INSERT INTO Comments VALUES (1003, 102, 3, 'Very helpful travel tips.', '2025-10-16 13:00');
INSERT INTO Comments VALUES (1004, 103, 1, 'Yummy recipe!', '2025-10-17 16:00');
```

**ASCII Table Representation:**

```
Users Table
+--------+---------+------------------+-----+
| UserID | Username| Email            | Age |
+--------+---------+------------------+-----+
| 1      | Alice   | alice@example.com| 30  |
| 2      | Bob     | bob@example.com  | 25  |
| 3      | Charlie | charlie@example.com|28 |
+--------+---------+------------------+-----+

Posts Table
+-------+--------+----------------+----------------+
| PostID| UserID | Title          | CreatedAt      |
+-------+--------+----------------+----------------+
| 101   | 1      | My First Blog  | 2025-10-15 10:00|
| 102   | 1      | Travel Tips    | 2025-10-16 12:00|
| 103   | 2      | Cooking Secrets| 2025-10-17 15:00|
+-------+--------+----------------+----------------+

Comments Table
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

## **5. Practice Queries with Joins and Aggregation**

### **5.1 List all posts with their author names**

```sql
SELECT p.Title, u.Username
FROM Posts p
INNER JOIN Users u
ON p.UserID = u.UserID;
```

**Result:**

```
Title           | Username
----------------+--------
My First Blog   | Alice
Travel Tips     | Alice
Cooking Secrets | Bob
```

### **5.2 List all comments with post title and commenter**

```sql
SELECT c.CommentText, p.Title, u.Username
FROM Comments c
INNER JOIN Posts p ON c.PostID = p.PostID
INNER JOIN Users u ON c.UserID = u.UserID;
```

**Result:**

```
CommentText             | Title          | Username
------------------------+----------------+---------
Great post, Alice!      | My First Blog  | Bob
Thanks for sharing!     | My First Blog  | Charlie
Very helpful travel...  | Travel Tips    | Charlie
Yummy recipe!           | Cooking Secrets| Alice
```

### **5.3 Count comments per post**

```sql
SELECT p.Title, COUNT(c.CommentID) AS NumComments
FROM Posts p
LEFT JOIN Comments c ON p.PostID = c.PostID
GROUP BY p.Title;
```

**Result:**

```
Title           | NumComments
----------------+-------------
My First Blog   | 2
Travel Tips     | 1
Cooking Secrets | 1
```

### **5.4 Count posts per user**

```sql
SELECT u.Username, COUNT(p.PostID) AS NumPosts
FROM Users u
LEFT JOIN Posts p ON u.UserID = p.UserID
GROUP BY u.Username;
```

**Result:**

```
Username | NumPosts
---------+---------
Alice    | 2
Bob      | 1
Charlie  | 0
```

### **5.5 Users who commented on their own posts**

```sql
SELECT u.Username, c.CommentText
FROM Comments c
INNER JOIN Users u ON c.UserID = u.UserID
INNER JOIN Posts p ON c.PostID = p.PostID
WHERE u.UserID = p.UserID;
```

**Result:**

```
Username | CommentText
---------+-------------
Alice    | Yummy recipe!
```

---

## **6. Hands-On Exercises**

**Exercise 1:**
Add 2 more users, 3 more posts, and 4 more comments. Use your own sample data.

**Exercise 2:**
List all posts along with **number of comments** per post.

**Exercise 3:**
List **all users and the total number of comments they wrote**.

**Exercise 4:**
Find posts with **more than 1 comment**.

**Exercise 5:**
List all **comments along with the post title and author name**, but only for posts written by Alice.

**Exercise 6:**
Use a subquery to find users who wrote posts with **no comments**.

---

## **7. ASCII Diagram Summary of Joins in Blog DB**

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

Example Query: Posts with comment count
Post → LEFT JOIN Comments → COUNT(CommentID)
```

---

✅ This tutorial covers **database design, table creation, relationships, constraints, populating sample data, and practicing queries with joins and aggregation**, fully aligned with your teaching prompt.

---

