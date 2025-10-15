

# **Introduction to Django ORM Concepts**

---

## **1. What is Django ORM?**

**Django ORM (Object-Relational Mapping)** is a core part of Django that allows developers to interact with a **database using Python objects** instead of writing raw SQL queries.

* It **abstracts database operations** into Python code.
* Supports multiple databases (SQLite, PostgreSQL, MySQL, etc.) without changing your code.
* Automatically maps **Python classes** to **database tables** and **class attributes** to **columns**.

**Analogy / Real-world Example:**
Think of Django ORM as a **translator**:

```
Python Code <------> SQL Query
      |                  |
      v                  v
   Your Python app   Database engine
```

You, as a developer, **speak Python**, and Django ORM **translates it into SQL** that the database understands.

---

## **2. Setting Up Django ORM**

1. **Install Django:**

```bash
pip install django
```

2. **Create a new Django project:**

```bash
django-admin startproject myproject
cd myproject
```

3. **Create a Django app** (every feature/module should be an app):

```bash
python manage.py startapp store
```

4. **Add the app to `INSTALLED_APPS`** in `settings.py`:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    ...
    'store',  # our app
]
```

5. **Set up the database** (SQLite by default in Django):

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / "db.sqlite3",
    }
}
```

---

## **3. Django ORM Basics**

### **3.1 Models: Python Classes Representing Tables**

A **model** is a Python class that represents a database table.

**Example: Products in a Store**

```python
from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    stock = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
```

**Explanation:**

| Attribute    | Type            | Description                           |
| ------------ | --------------- | ------------------------------------- |
| `name`       | `CharField`     | Text field with max length 100        |
| `price`      | `FloatField`    | Decimal value for product price       |
| `stock`      | `IntegerField`  | Number of items in stock              |
| `created_at` | `DateTimeField` | Automatically set when object created |

**ASCII Table Diagram of ORM Mapping:**

```
Python Model: Product
+-----------+----------+-------+------------+
| name      | price    | stock | created_at |
+-----------+----------+-------+------------+

Database Table: product
+-----------+----------+-------+------------+
| name      | price    | stock | created_at |
+-----------+----------+-------+------------+
```

---

### **3.2 Creating Tables**

After defining models, you create database tables using **migrations**:

```bash
python manage.py makemigrations
python manage.py migrate
```

* `makemigrations`: Creates migration files based on model changes.
* `migrate`: Applies migrations and creates tables in the database.

---

## **4. CRUD Operations Using Django ORM**

### **4.1 Create (INSERT)**

```python
# Import model
from store.models import Product

# Create a new product
p = Product(name="Laptop", price=1200.00, stock=50)
p.save()  # inserts into DB
```

Or using **shortcut method**:

```python
Product.objects.create(name="Smartphone", price=800.00, stock=100)
```

---

### **4.2 Read (SELECT)**

```python
# Get all products
all_products = Product.objects.all()

# Filter products
electronics = Product.objects.filter(price__gte=500)

# Get a single product by ID
product = Product.objects.get(id=1)
```

**QuerySet Example Diagram:**

```
Product.objects.filter(price__gte=500)
           |
           v
+-----------+--------+-------+
| name      | price  | stock |
+-----------+--------+-------+
| Laptop    | 1200.0 | 50    |
| Smartphone| 800.0  | 100   |
+-----------+--------+-------+
```

---

### **4.3 Update**

```python
# Update a product
p = Product.objects.get(id=1)
p.price = 1100.00
p.save()
```

---

### **4.4 Delete**

```python
p = Product.objects.get(id=2)
p.delete()
```

---

## **5. Advanced ORM Features**

### **5.1 Field Lookups**

* `price__gte=500` → price >= 500
* `stock__lt=50` → stock < 50
* `name__icontains="lap"` → name contains "lap" (case-insensitive)

### **5.2 Ordering Results**

```python
Product.objects.all().order_by('-price')  # descending price
```

### **5.3 Aggregation**

```python
from django.db.models import Avg, Max, Sum

avg_price = Product.objects.all().aggregate(Avg('price'))
total_stock = Product.objects.all().aggregate(Sum('stock'))
```

### **5.4 Relationships**

**One-to-Many Example: Category → Product**

```python
class Category(models.Model):
    name = models.CharField(max_length=50)

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    stock = models.IntegerField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
```

**ASCII Diagram:**

```
Category (1) ──< Product (Many)
+------+       +--------------------+
| id   |       | id | name | price  |
+------+       +--------------------+
| 1    |       | 1  | Laptop | 1200 |
+------+       | 2  | Phone  | 800  |
               +--------------------+
```

---

## **6. Real-World Example**

Imagine building an **online bookstore**:

* **Category**: Fiction, Non-Fiction, Science
* **Product**: Books in each category
* **Customer Orders**: Track which books a customer buys

Instead of writing raw SQL, you can use ORM:

```python
# Get all Fiction books
fiction_books = Product.objects.filter(category__name='Fiction')

# Total stock in Science category
from django.db.models import Sum
total_science_stock = Product.objects.filter(category__name='Science').aggregate(Sum('stock'))
```

---

## **7. Hands-On Exercises**

1. Create models for **Customer** and **Order**, then migrate the database.
2. Insert 5 sample products with prices and stock.
3. Retrieve all products with **price > 500**.
4. Update the stock of a specific product.
5. Delete a product from the database.
6. Create **categories** and assign products to them.
7. Retrieve all products in a category using the ORM.
8. Calculate the **average price of all products**.
9. Order products by descending stock.
10. Combine filters: retrieve products with `price >= 100` and `stock <= 50`.

---

This tutorial provides **a solid foundation in Django ORM** with **practical examples, visual diagrams, and exercises** to strengthen understanding.

