# Python Sets
# A set stores unique values. It does not keep items in a fixed order,
# and you cannot access its items by index.

# Why use a set?
# - To remove duplicate values
# - To check whether a value exists
# - To compare two groups of values
# - To add or remove items without keeping duplicates

# 1. Creating a set
courses = {"Python", "SQL", "Machine Learning", "Python"}
print("Courses:", courses)  # Python appears only once

# 2. Add and update
courses.add("Flask")                         # Add one item
courses.update(["NumPy", "Pandas"])          # Add multiple items
print("After adding:", courses)

# 3. Remove items
courses.discard("SQL")                       # No error if item is missing
courses.remove("Flask")                      # Raises KeyError if item is missing
print("After removing:", courses)

# 4. Useful checks
print("Python available?", "Python" in courses)
print("Number of courses:", len(courses))

# 5. Set operations
completed = {"Python", "SQL", "NumPy"}
planned = {"NumPy", "Pandas", "Flask"}

print("Union:", completed | planned)                 # Items from both sets
print("Intersection:", completed & planned)          # Items in both sets
print("Difference:", completed - planned)            # In completed, not planned
print("Symmetric difference:", completed ^ planned)  # In either, but not both

# 6. Intermediate methods
completed_copy = completed.copy()
completed_copy.difference_update({"SQL"})            # Remove matching items
print("After difference_update:", completed_copy)

completed.intersection_update({"Python", "NumPy"})
print("After intersection_update:", completed)

# 7. Subset and superset
basic_topics = {"Python", "NumPy"}
all_topics = {"Python", "NumPy", "Pandas", "SQL"}

print("basic_topics is a subset:", basic_topics.issubset(all_topics))
print("all_topics is a superset:", all_topics.issuperset(basic_topics))
print("Are the sets disjoint?", {"HTML", "CSS"}.isdisjoint(all_topics))

# 8. Clear all items
temporary = {"one", "two", "three"}
temporary.clear()
print("After clear:", temporary)

# Note:
# Sets are unordered, so their printed order may be different each time.
# A set can contain immutable values such as strings, numbers and tuples,
# but it cannot contain lists or dictionaries.
