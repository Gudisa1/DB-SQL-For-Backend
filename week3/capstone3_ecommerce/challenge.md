
# **Capstone Project 3: E-Commerce Database**

---

## **1. Project Overview**

**Goal:** Build a **relational database** for an e-commerce platform that manages:

* **Customers**: People who buy products
* **Products**: Items for sale
* **Categories**: Product classifications
* **Orders**: Customer purchases
* **OrderItems**: Products in each order

**Learning Objectives:**

* Design a **normalized database schema** (1NF, 2NF, 3NF)
* Populate tables with **realistic sample data**
* Write **complex queries** using joins, aggregation, and subqueries
* Practice **transactions** to maintain data integrity
* Optimize queries with **indexes**

---

## **2. Database Schema**

### **2.1 Customers Table**

```sql
CREATE TABLE Customers (
    CustomerID INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    Email TEXT UNIQUE NOT NULL,
    Phone TEXT,
    Address TEXT
);
```

### **2.2 Categories Table**

```sql
CREATE TABLE Categories (
    CategoryID INTEGER PRIMARY KEY,
    Name TEXT UNIQUE NOT NULL,
    Description TEXT
);
```

### **2.3 Products Table**

```sql
CREATE TABLE Products (
    ProductID INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    CategoryID INTEGER NOT NULL,
    Price REAL NOT NULL,
    Stock INTEGER NOT NULL,
    FOREIGN KEY(CategoryID) REFERENCES Categories(CategoryID)
);
```

### **2.4 Orders Table**

```sql
CREATE TABLE Orders (
    OrderID INTEGER PRIMARY KEY,
    CustomerID INTEGER NOT NULL,
    OrderDate DATETIME DEFAULT CURRENT_TIMESTAMP,
    Status TEXT NOT NULL CHECK(Status IN ('Pending', 'Shipped', 'Completed', 'Cancelled')),
    FOREIGN KEY(CustomerID) REFERENCES Customers(CustomerID)
);
```

### **2.5 OrderItems Table**

```sql
CREATE TABLE OrderItems (
    OrderItemID INTEGER PRIMARY KEY,
    OrderID INTEGER NOT NULL,
    ProductID INTEGER NOT NULL,
    Quantity INTEGER NOT NULL CHECK(Quantity > 0),
    Price REAL NOT NULL,
    FOREIGN KEY(OrderID) REFERENCES Orders(OrderID) ON DELETE CASCADE,
    FOREIGN KEY(ProductID) REFERENCES Products(ProductID)
);
```

---

## **3. Relationships (ASCII ER Diagram)**

```
Customers (1) ──< Orders (Many) >──< OrderItems (Many) >── Products (1)
                             |
                             v
                         Categories
```

* **Customers → Orders**: 1:M
* **Orders → OrderItems**: 1:M
* **OrderItems → Products**: M:1
* **Products → Categories**: M:1

---

## **4. Sample Data**

### **4.1 Customers**

```sql
INSERT INTO Customers VALUES (1, 'Alice', 'alice@example.com', '123456789', '123 Elm St');
INSERT INTO Customers VALUES (2, 'Bob', 'bob@example.com', '987654321', '456 Oak St');
INSERT INTO Customers VALUES (3, 'Charlie', 'charlie@example.com', '555555555', '789 Pine St');
```

### **4.2 Categories**

```sql
INSERT INTO Categories VALUES (1, 'Electronics', 'Devices and gadgets');
INSERT INTO Categories VALUES (2, 'Clothing', 'Men and Women clothing');
INSERT INTO Categories VALUES (3, 'Books', 'All kinds of books');
```

### **4.3 Products**

```sql
INSERT INTO Products VALUES (101, 'Laptop', 1, 1200.00, 50);
INSERT INTO Products VALUES (102, 'Smartphone', 1, 800.00, 100);
INSERT INTO Products VALUES (103, 'T-Shirt', 2, 25.00, 200);
INSERT INTO Products VALUES (104, 'Jeans', 2, 50.00, 150);
INSERT INTO Products VALUES (105, 'Novel Book', 3, 15.00, 300);
```

### **4.4 Orders**

```sql
INSERT INTO Orders VALUES (201, 1, '2025-10-15', 'Pending');
INSERT INTO Orders VALUES (202, 2, '2025-10-16', 'Completed');
INSERT INTO Orders VALUES (203, 1, '2025-10-17', 'Shipped');
```

### **4.5 OrderItems**

```sql
INSERT INTO OrderItems VALUES (301, 201, 101, 1, 1200.00);
INSERT INTO OrderItems VALUES (302, 201, 103, 2, 50.00);
INSERT INTO OrderItems VALUES (303, 202, 104, 1, 50.00);
INSERT INTO OrderItems VALUES (304, 202, 105, 3, 45.00);
INSERT INTO OrderItems VALUES (305, 203, 102, 1, 800.00);
```

---

## **5. Practice Queries**

### **5.1 Retrieve all orders for a customer**

```sql
SELECT o.OrderID, o.OrderDate, o.Status, c.Name AS Customer
FROM Orders o
INNER JOIN Customers c ON o.CustomerID = c.CustomerID
WHERE c.Name = 'Alice';
```

### **5.2 Retrieve products in a specific category**

```sql
SELECT p.Name, p.Price, p.Stock, cat.Name AS Category
FROM Products p
INNER JOIN Categories cat ON p.CategoryID = cat.CategoryID
WHERE cat.Name = 'Electronics';
```

### **5.3 Total amount for each order**

```sql
SELECT o.OrderID, c.Name AS Customer, SUM(oi.Quantity * oi.Price) AS TotalAmount
FROM Orders o
INNER JOIN Customers c ON o.CustomerID = c.CustomerID
INNER JOIN OrderItems oi ON o.OrderID = oi.OrderID
GROUP BY o.OrderID;
```

### **5.4 Products low in stock (< 50 units)**

```sql
SELECT Name, Stock
FROM Products
WHERE Stock < 50;
```

### **5.5 Complex Query – Top selling products**

```sql
SELECT p.Name, SUM(oi.Quantity) AS TotalSold
FROM OrderItems oi
INNER JOIN Products p ON oi.ProductID = p.ProductID
GROUP BY p.ProductID
ORDER BY TotalSold DESC
LIMIT 5;
```

### **5.6 Transactions Example – Place a new order**

```sql
BEGIN TRANSACTION;

INSERT INTO Orders (OrderID, CustomerID, OrderDate, Status) VALUES (204, 3, '2025-10-18', 'Pending');
INSERT INTO OrderItems (OrderItemID, OrderID, ProductID, Quantity, Price) VALUES (306, 204, 105, 2, 30.00);
UPDATE Products SET Stock = Stock - 2 WHERE ProductID = 105;

COMMIT;
```

---

## **6. Indexing for Performance**

```sql
CREATE INDEX idx_orders_customer ON Orders(CustomerID);
CREATE INDEX idx_orderitems_order ON OrderItems(OrderID);
CREATE INDEX idx_products_category ON Products(CategoryID);
```

* Speeds up **query filtering and joins** on customers, orders, and product categories.

---

## **7. Hands-On Exercises**

1. Retrieve all completed orders with **total amounts greater than $100**.
2. List **customers who ordered products in Electronics** category.
3. Count total number of orders per customer.
4. Find products **never ordered**.
5. Update stock for multiple products using **transaction**.
6. Retrieve **top 3 customers with highest total purchase amount**.
7. Optimize a query filtering **orders by status and date** using an index.

---

## **8. ASCII ER Diagram**

```
Customers (1) ──< Orders (Many) >──< OrderItems (Many) >── Products (1)
                             |
                             v
                         Categories (1)
```

---

✅ **Outcome:** Students learn **database normalization, relationships, constraints, transactions, aggregation, joins, indexing, and advanced queries** in a realistic e-commerce scenario.

