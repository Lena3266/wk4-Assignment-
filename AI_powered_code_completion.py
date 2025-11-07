# Use a code completion tool like GitHub Copilot or Tabnine.
# Task:
# Write a Python function to sort a list of dictionaries by a specific key.
# Compare the AI-suggested code with your manual implementation.
# Document which version is more efficient and why.
# Deliverable: Code snippets + 200-word analysis.

# Manual Implementation

def sort_by_key_manual(data, key):
    return sorted(data, key=lambda item: item[key])

# Example usage
items = [
    {"name": "Lena", "age": 25},
    {"name": "Brian", "age": 30},
    {"name": "Alice", "age": 22}
]

print(sort_by_key_manual(items, "age"))

# GitHub Copilot Implementation

def sort_by_key_copilot(data, key):
    try:
        return sorted(data, key=lambda d: d.get(key, None))
    except Exception as e:
        print("Sorting error:", e)
        return data
    
    