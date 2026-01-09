🐍 Python Tuples – Interactive Examples

This document demonstrates tuple usage in Python through practical interactive examples.

🔹 Creating a Tuple
tea_types = ("Black", "Green", "Oolong")


Output:

('Black', 'Green', 'Oolong')

🔹 Accessing Elements
tea_types[0]

'Black'

tea_types[-1]

'Oolong'

🔹 Slicing Tuples
tea_types[1:]

('Green', 'Oolong')

tea_types[:1]

('Black',)


⚠️ Single-element tuples always require a trailing comma.

🔹 Length of a Tuple
len(tea_types)

3

🔹 Concatenating Tuples
more_tea = ("Herbal", "Earl Grey")
all_tea = more_tea + tea_types


Output:

('Herbal', 'Earl Grey', 'Black', 'Green', 'Oolong')

🔹 Membership Check
if "Green" in all_tea:
    print("I have green tea")


Output:

I have green tea

🔹 Duplicate Values in Tuples
more_tea = ("Herbal", "Earl Grey", "Herbal")

more_tea

('Herbal', 'Earl Grey', 'Herbal')


Counting occurrences:

more_tea.count("Herbal")

2

more_tea.count("Herb")

0

🔹 Tuple Unpacking
tea_types = ("Black", "Green", "Oolong")

(black, green, Oolong) = tea_types

black

'Black'

green

'Green'

Oolong

'Oolong'

🔹 Checking Tuple Type
type(tea_types)

<class 'tuple'>

🔹 Nested Tuple Example
("", (1, 2, 3), "")


Output:

('', (1, 2, 3), '')