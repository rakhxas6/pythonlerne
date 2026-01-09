# Python Dictionary Practice (Beautified Notes)

This document summarizes and explains the Python **dictionary (`dict`) operations** you practiced in the terminal, in a clean and exam‑friendly way.

---

## 1. Creating a Dictionary

```python
chai_types = {
    "Masala": "Spicy",
    "Ginger": "Zesty",
    "Green": "Mild"
}
```

A dictionary stores data in **key : value** pairs.

---

## 2. Accessing Values

### Using square brackets `[]`

```python
chai_types["Masala"]  # 'Spicy'
```

⚠️ Raises `KeyError` if the key does not exist.

### Using `.get()` (Safe way)

```python
chai_types.get("Ginger")   # 'Zesty'
chai_types.get("Gingery")  # None (no error)
```

---

## 3. Updating Values

```python
chai_types["Green"] = "Fresh"
```

Dictionaries are **mutable**, so values can be changed.

---

## 4. Looping Through a Dictionary

### Loop through keys (default behavior)

```python
for chai in chai_types:
    print(chai)
```

### Loop through keys and values

```python
for key, value in chai_types.items():
    print(key, value)
```

---

## 5. Checking Key Existence

```python
if "Masala" in chai_types:
    print("I have Masala chai")
```

---

## 6. Dictionary Length

```python
len(chai_types)  # 3
```

---

## 7. Adding New Items

```python
chai_types["Earl Grey"] = "Citrus"
```

---

## 8. Removing Items

### Remove by key using `pop()`

```python
chai_types.pop("Ginger")
```

### Remove last inserted item using `popitem()`

```python
chai_types.popitem()
```

### Remove using `del`

```python
del chai_types["Green"]
```

❌ `delete()` does NOT exist for dictionaries.

---

## 9. Copying a Dictionary

```python
chai_types_copy = chai_types.copy()
```

Creates a **shallow copy**.

---

## 10. Dictionary Limitation (Important)

```python
{{}, {}}  # ❌ Error
```

Dictionaries cannot be elements of a set because they are **unhashable**.

---

## 11. Nested Dictionaries

```python
tea_shop = {
    "chai": {"Masala": "Spicy", "Ginger": "Zesty"},
    "Tea": {"Green": "Fresh", "Black": "Strong"}
}
```

### Access nested values

```python
tea_shop["chai"]["Ginger"]  # 'Zesty'
```

---

## 12. Dictionary Comprehension

```python
squared_nums = {x: x**2 for x in range(6)}
```

Result:

```python
{0: 0, 1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
```

---

## 13. Clearing a Dictionary

```python
squared_nums.clear()
```

Removes all key‑value pairs.

---

## 14. Creating Dictionary from Keys (`fromkeys()`)

### Same default value

```python
keys = ["Masala", "Ginger", "Lemon"]
default_value = "Delicious"

new_dict = dict.fromkeys(keys, default_value)
```

### ⚠️ Same object reference

```python
new_dict = dict.fromkeys(keys, keys)
```

All keys point to the **same list object**.

---

## 🔑 Key Takeaways (Exam Ready)

* Dictionaries store **key‑value pairs**
* Keys must be **unique & immutable**
* `.get()` is safer than `[]`
* Use `.items()` to loop keys + values
* `dict.fromkeys()` can cause shared references

---

✅ These notes are ready to be saved as **list.md** and used for revision.
