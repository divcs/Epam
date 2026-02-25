# Namespace

### A namespace is a mapping of names to objects.

```cpp
calculator.add
```
Here:

calculator = namespace

add = object inside it

# Importing Module: BTS
When u write:
```
import math
```
Python:
- Searches for module in sys.path
- Loads it (if not already loaded)
- Stores it in sys.modules
- Creates a namespace reference

Subsequent imports:

- Do NOT reload module
- Use cached version

This improves performance.

# Circular Imports

In Python, a circular import (or cyclic dependency) occurs when two or more modules directly or indirectly depend on each other, creating a loop in their import statements. 
- This prevents either module from fully initializing and can lead to an ImportError or AttributeError at runtime, often indicating "cannot import name '...' from partially initialized module '...' (most likely due to a circular import)

## Why They Cause Errors

When a module is imported for the first time, Python executes its code line by line. 

- If Module A imports Module B, Python starts executing Module B.
- If Module B then tries to import something from Module A before Module A has finished its initial execution, Python encounters an incomplete or "partially initialized" module and raises an error. 

```py

# module_a.py
from module_b import ClassB 

class ClassA:
    def __init__(self, name):
        self.name = name
        self.b_instance = ClassB()
```

```py
# module_b.py
from module_a import ClassA

class ClassB:
    def __init__(self):
        self.a_instance = ClassA("example")

```

Running either of these files would result in a KeyError or ImportError because when Python is trying to load ClassA (which needs ClassB), ClassB is also trying to load ClassA.

## Common Solutions and Best Practices

### 1.  Refactor/Reorganize Code: 
 The best long-term solution is to restructure the code. Move shared functions, classes, or variables that both modules need into a new, separate, third module (e.g., common.py). Both original modules can then import from this new module without creating a dependency loop.

### 2. Use Local (Lazy) Imports: 
Instead of importing at the top of the file, import the necessary module inside a function or method where it is actually used. This delays the import until runtime, by which time the other module is usually fully loaded.

```py
# module_a.py (using local import)
def function_a():
    from module_b import function_b # Imported inside the function
    function_b()
```

### 3. Import the Whole Module:

Use import module instead of from module import specific_item. Access the items using fully qualified names (e.g., module.specific_item). This can sometimes resolve the issue, but it's not a guaranteed fix for all scenarios.

### 4. Merge Modules:
If two modules are very tightly coupled and share a large amount of functionality, they may be better off combined into a single, cohesive module

