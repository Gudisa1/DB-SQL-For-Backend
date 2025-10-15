# **Tutorial: Constraints, Referential Integrity, and Transactions**

---

## **1. Introduction to Constraints**

**Constraints** are **rules applied to table columns** to ensure **data accuracy and integrity**.

### **Types of Constraints:**

| Constraint    | Purpose                                      | Example                                        |
| ------------- | -------------------------------------------- | ---------------------------------------------- |
| `NOT NULL`    | Ensures a column cannot have NULL values     | `Name TEXT NOT NULL`                           |
| `UNIQUE`      | Ensures all values in a column are unique    | `Email TEXT UNIQUE`                            |
| `CHECK`       | Ensures values meet a condition              | `Age INTEGER CHECK (Age >= 18)`                |
| `PRIMARY KEY` | Unique identifier for a row                  | `UserID INTEGER PRIMARY KEY`                   |
| `FOREIGN KEY` | Ensures referential integrity between tables | `FOREIGN KEY(UserID) REFERENCES Users(UserID)` |

---

## **2. Real-World Example: Users Table**

```
Users Table
+--------+---------+------------------+-----+
| UserID | Name    | Email            | Age |
+--------+---------+------------------+-----+
| 1      | Alice   | alice@example.com| 30  |
| 2      | Bob     | bob@example.com  | 25  |
+--------+---------+------------------+-----+
```

* `UserID` → PRIMARY KEY → ensures unique identifier.
* `Email` → UNIQUE → no two users can have the same email.
* `Name` → NOT NULL → every user must have a name.
* `Age` → CHECK → age must be >= 18.

---

## **3. Creating Tables with Constraints**

```sql
CREATE TABLE Users (
    UserID INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    Email TEXT UNIQUE NOT NULL,
    Age INTEGER CHECK (Age >= 18)
);

CREATE TABLE Posts (
    PostID INTEGER PRIMARY KEY,
    UserID INTEGER,
    Title TEXT NOT NULL,
    Content TEXT,
    CreatedAt DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (UserID) REFERENCES Users(UserID)
);
```

**Explanation:**

* **NOT NULL**: Ensures critical fields are always filled.
* **UNIQUE**: Avoid duplicate emails.
* **CHECK**: Ensures age is realistic.
* **FOREIGN KEY**: Enforces that posts belong to existing users.

---

## **4. Referential Integrity**

**Referential Integrity** ensures **relationships between tables are consistent**.

**Example:** Posts table has `UserID` as a foreign key.

```
Users Table       Posts Table
+--------+       +--------+---------+
| UserID |       | PostID | UserID  |
+--------+       +--------+---------+
| 1      |       | 101    | 1       |
| 2      |       | 102    | 1       |
+--------+       +--------+---------+
```

**Rules:**

1. Cannot insert a post with a `UserID` that doesn’t exist in `Users`.
2. Deleting a user can optionally delete related posts (`ON DELETE CASCADE`).

```sql
CREATE TABLE Posts (
    PostID INTEGER PRIMARY KEY,
    UserID INTEGER,
    Title TEXT NOT NULL,
    FOREIGN KEY (UserID) REFERENCES Users(UserID) ON DELETE CASCADE
);
```

---

## **5. Transactions: COMMIT and ROLLBACK**

A **transaction** is a **unit of work** performed as a single operation.

* **COMMIT** → Save changes permanently.
* **ROLLBACK** → Undo changes if something goes wrong.

**Example Scenario: Transferring Funds**

```
Accounts Table
+----------+-------+
| AccountID| Balance|
+----------+-------+
| 1        | 1000  |
| 2        | 500   |
+----------+-------+
```

**SQL Transaction Example:**

```sql
BEGIN TRANSACTION;

-- Deduct from Alice
UPDATE Accounts SET Balance = Balance - 200 WHERE AccountID = 1;

-- Add to Bob
UPDATE Accounts SET Balance = Balance + 200 WHERE AccountID = 2;

-- COMMIT if everything is correct
COMMIT;

-- If error occurs, undo changes
ROLLBACK;
```

**Explanation:**

* Both updates succeed → `COMMIT` saves them.
* Any failure → `ROLLBACK` restores previous state.

**ASCII Flow of a Transaction:**

```
[Start Transaction]
       |
       v
[Update Account1: -200] 
       |
       v
[Update Account2: +200]
       |
    Success? -----> No -----> [ROLLBACK]
       |
      Yes
       |
       v
     [COMMIT]
```

---

## **6. Hands-On Exercises**

**Exercise 1:**
Create a table `Customers` with columns: `CustomerID (PK)`, `Name (NOT NULL)`, `Email (UNIQUE)`, `Age (>= 18 CHECK)`.

**Exercise 2:**
Create a table `Orders` with `OrderID (PK)`, `CustomerID (FK)`, `OrderAmount`. Enforce foreign key constraints.

**Exercise 3:**
Insert multiple users and orders. Try inserting an order with a non-existent `CustomerID` and observe the error.

**Exercise 4:**
Simulate a transaction:

1. Insert a new order.
2. Update user balance.
3. Use `ROLLBACK` to undo changes.
4. Repeat and use `COMMIT` to save changes.

**Exercise 5:**
Add `ON DELETE CASCADE` to Orders table and test: delete a user and see related orders deleted automatically.

---

## **7. Quick Reference Table**

| Feature     | Syntax / Example                               | Purpose                        |
| ----------- | ---------------------------------------------- | ------------------------------ |
| NOT NULL    | `Name TEXT NOT NULL`                           | Column cannot have NULL        |
| UNIQUE      | `Email TEXT UNIQUE`                            | Values must be unique          |
| CHECK       | `Age INTEGER CHECK(Age>=18)`                   | Validate values                |
| PRIMARY KEY | `UserID INTEGER PRIMARY KEY`                   | Unique identifier              |
| FOREIGN KEY | `FOREIGN KEY(UserID) REFERENCES Users(UserID)` | Maintain referential integrity |
| COMMIT      | `COMMIT;`                                      | Save changes                   |
| ROLLBACK    | `ROLLBACK;`                                    | Undo changes                   |

---

✅ This tutorial **covers constraints (UNIQUE, NOT NULL, CHECK), referential integrity with FOREIGN KEY, and transactions with COMMIT/ROLLBACK**, includes **ASCII diagrams, examples, and exercises**, fully aligned with your teaching prompt.

