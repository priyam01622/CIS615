# Import libraries
# pandas for csv
import pandas as pd
# json for json
import json

# Define file paths
csv_path = r"C:\Users\priya\OneDrive\Desktop\grades.csv"
json_path = r"C:\Users\priya\Downloads\tasks (1).json"

# Load CSV and JSON
grades = pd.read_csv(csv_path)  

# Fix assignment type names
grades["type"] = grades["type"].str.strip().str.lower().str.replace(" ", "_")
# Load grading rules from JSON
grading_rules = json.load(open(json_path))

# Displaying the original grades
print(grades)
# Displaying the discussion grades
discussion_grades = grades[grades["type"] == "discussion"]
print(discussion_grades)
# Displaying the Unit 1 grades
print(grades[["type", "week1"]])

# Definining max points per type from JSON
max_points = {
    "discussion": grading_rules["Discussions"]["Max_Points"],
    "course_project": grading_rules["Course_projects"]["Max_Points"],
    "core_assessment": grading_rules["Core_Assessment"]["Max_Points"]
}

# Replace negatives with 0 and cap grades
for i, row in grades.iterrows():
    maximum_grade = max_points.get(row["type"], 0)
    for col in [c for c in grades.columns if c.startswith("week")]:
        if pd.notnull(row[col]):
            if row[col] < 0:
                grades.at[i, col] = 0 
            if row[col] > maximum_grade:
                grades.at[i, col] = maximum_grade  

# Displaying the cleaned grades
print(grades)