## Mutable Default Arguments in Python

Default arguments in Python are evaluated only once — at function definition time, not at each function call.

```py
def add_item(item, lst=[]):
    lst.append(item)
    return lst
```

What Happens?

lst=[] is created once

Same list is reused in every function call

Data from previous calls remains

### Example

```py
print(add_item(1))  # [1]
print(add_item(2))  # [1, 2]
print(add_item(3))  # [1, 2, 3]
```

Why?

Because the default list is stored in:

```py
add_item.__defaults__
```
It becomes a shared object.

## Correct & Recommended Version

```py
def add_item(item, lst=None):
    if lst is None:
        lst = []
    lst.append(item)
    return lst
```

🔎 What Happens Now?

- None is default (safe, immutable)
- A new list is created inside the function
- Each call gets a fresh list

## Example

```py
print(add_item(1))  # [1]
print(add_item(2))  # [2]
print(add_item(3))  # [3]
```

## 4️⃣ Core Concept
| Concept    | Explanation |
| -------- | ------- |
| Default arguments  | Evaluated once at definition time    |
| Mutable objects	 | list, dict, set     |
| Immutable objects    | int, float, str, tuple, None    |
| Best practice	   | Never use mutable objects as default values    |

	

	
