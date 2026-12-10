
import json

# Read JSON file
with open("data.json", "r") as file:
    data = json.load(file)

# Filter active students with marks >= 70
filtered_data = [
    student for student in data["students"]
    if student["status"] == "active"
    and student["marks"] >= 70
]

# Transform records
result = []

for student in filtered_data:
    result.append({
        "name": student["name"].upper(),
        "marks": student["marks"],
        "grade": "A" if student["marks"] >= 80 else "B"
    })

# Generate summary
summary = {
    "total_students": len(data["students"]),
    "filtered_students": len(result),
    "average_marks": (
        sum(s["marks"] for s in result) / len(result)
        if result else 0
    )
}

print("FILTERED STUDENTS:")
print(json.dumps(result, indent=4))

print("\nSUMMARY:")
print(json.dumps(summary, indent=4))

# Save output
with open("output.json", "w") as file:
    json.dump({
        "students": result,
        "summary": summary
    }, file, indent=4)

print("\nOutput saved successfully!")
