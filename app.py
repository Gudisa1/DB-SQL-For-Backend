import os

# ----------------------------
# WEEK 1
# ----------------------------
week1_days = [
    "day1_intro_to_db",
    "day2_table_creation",
    "day3_basic_select",
    "day4_order_by_aliases",
    "day5_git_integration",
]

week1_path = "week1"
os.makedirs(week1_path, exist_ok=True)

for day in week1_days:
    sql_file = os.path.join(week1_path, f"{day}.sql")
    md_file = os.path.join(week1_path, f"{day}_notes.md")
    with open(sql_file, "w", encoding="utf-8") as f:
        f.write(f"-- SQL script for {day.replace('_', ' ').title()}\n")
    with open(md_file, "w", encoding="utf-8") as f:
        f.write(f"# Notes for {day.replace('_', ' ').title()}\n")

# ----------------------------
# WEEK 2
# ----------------------------
week2_path = "week2"
os.makedirs(week2_path, exist_ok=True)

# General week 2 SQL file
week2_sql = os.path.join(week2_path, "joins_and_subqueries.sql")
with open(week2_sql, "w", encoding="utf-8") as f:
    f.write("-- Joins and Subqueries\n")

# Capstone 1
capstone1_path = os.path.join(week2_path, "capstone1_blog_db")
os.makedirs(capstone1_path, exist_ok=True)
for f in ["schema.sql", "sample_data.sql", "queries.sql"]:
    with open(os.path.join(capstone1_path, f), "w", encoding="utf-8") as file:
        file.write(f"-- {f.replace('_', ' ').title()} for Capstone 1\n")

# ----------------------------
# WEEK 3
# ----------------------------
week3_path = "week3"
os.makedirs(week3_path, exist_ok=True)

# Normalization notes
with open(
    os.path.join(week3_path, "normalization_notes.md"), "w", encoding="utf-8"
) as f:
    f.write("# Database Normalization Notes\n")

# Capstone 2 & 3
for folder in ["capstone2_task_manager", "capstone3_ecommerce"]:
    os.makedirs(os.path.join(week3_path, folder), exist_ok=True)

print("All folders and files created in the current directory!")
