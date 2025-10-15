import os

# ----------------------------
# CONFIGURATION FOR WEEK 2 & 3
# ----------------------------

weeks = {
    "week2": [
        "day6_insert_update_delete",
        "day7_aggregation_group_by_having",
        "day8_joins",
        "day9_subqueries",
        "day10_capstone1_blog_db",
    ],
    "week3": [
        "day11_normalization",
        "day12_constraints_transactions",
        "day13_indexes_optimization",
        "day14_capstone2_task_manager",
        "day15_capstone3_ecommerce",
    ],
}

capstones = {
    "day10_capstone1_blog_db": ["schema.sql", "sample_data.sql", "queries.sql"],
    "day14_capstone2_task_manager": ["schema.sql", "sample_data.sql", "queries.sql"],
    "day15_capstone3_ecommerce": ["schema.sql", "sample_data.sql", "queries.sql"],
}


# ----------------------------
# HELPER FUNCTIONS
# ----------------------------
def create_folder(path):
    os.makedirs(path, exist_ok=True)
    print(f" Created folder: {path}")


def create_file(path, content=""):
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f" Created file: {path}")


# ----------------------------
# CREATE WEEK & DAY STRUCTURE
# ----------------------------
for week, days in weeks.items():
    create_folder(week)
    for day in days:
        # Check if this day is a capstone
        if day in capstones:
            day_path = os.path.join(week, day)
            create_folder(day_path)
            for file_name in capstones[day]:
                file_path = os.path.join(day_path, file_name)
                create_file(
                    file_path, f"-- {file_name} for {day.replace('_',' ').title()}\n"
                )
        else:
            # Normal day: create .sql and .md
            sql_file = os.path.join(week, f"{day}.sql")
            md_file = os.path.join(week, f"{day}_notes.md")
            create_file(sql_file, f"-- SQL script for {day.replace('_',' ').title()}\n")
            create_file(md_file, f"# Notes for {day.replace('_',' ').title()}\n")

print("\nAll folders and files for Week 2 and Week 3 created successfully!")
