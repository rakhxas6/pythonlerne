🐍 Python Lists – Complete Notes
1. Creating a List
tea_varieties = ["Black", "Green", "Oolong", "White"]
print(tea_varieties)

2. Accessing List Elements
By Index
print(tea_varieties[0])     # Black
print(tea_varieties[-1])    # White

Slicing
print(tea_varieties[1:3])  # ['Green', 'Oolong']
print(tea_varieties[:2])   # ['Black', 'Green']

3. Modifying List Elements
Modify by Index
tea_varieties[3] = "Herbal"
print(tea_varieties)

4. Slice Assignment (Important Concept ⚠️)
❌ Assigning a String (Wrong Way)
tea_varieties[1:2] = "Lemon"
print(tea_varieties)


Output

['Black', 'L', 'e', 'm', 'o', 'n', 'Oolong', 'Herbal']


👉 Reason: A string is iterable, so Python inserts each character.

✅ Assigning a List (Correct Way)
tea_varieties[1:2] = ["Lemon"]
print(tea_varieties)


Output

['Black', 'Lemon', 'Oolong', 'White']

5. Replacing Multiple Elements
tea_varieties[1:3] = ["Green", "Masala"]
print(tea_varieties)


Output

['Black', 'Green', 'Masala', 'White']

6. Inserting Elements Using Empty Slice
tea_varieties[1:1] = ["test", "test"]
print(tea_varieties)


Output

['Black', 'test', 'test', 'Green', 'Oolong', 'White']

7. Removing Elements Using Slice
tea_varieties[1:3] = []
print(tea_varieties)


Output

['Black', 'Green', 'Oolong', 'White']

8. Looping Through a List
Normal Loop
for tea in tea_varieties:
    print(tea)

With Custom Separator
for tea in tea_varieties:
    print(tea, end="-")


Output

Black-Green-Oolong-White-

9. Checking Membership
if "Oolong" in tea_varieties:
    print("I have Oolong Tea")

10. Common List Methods
append()
tea_varieties.append("Masala")

pop()
tea_varieties.pop()

remove()
tea_varieties.remove("Green")

insert()
tea_varieties.insert(1, "Green")

11. Copying a List
tea_varieties_copy = tea_varieties.copy()
tea_varieties_copy.append("Lemon")


✅ Original list remains unchanged

12. List Comprehension
Square Numbers
squared_nums = [x**2 for x in range(10)]
print(squared_nums)

Cube Numbers
cube_nums = [x**3 for x in range(10)]
print(cube_nums)