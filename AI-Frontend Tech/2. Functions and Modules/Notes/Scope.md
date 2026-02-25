### Scope of Variables in Functions

When u call a function:

```py
def outer():
    x = 10
```
Python:
- Creates a new stack frame
- Allocates space for local variables
- Executes the function body
- Destroys the frame when function finishes

## Nested Functions

```py
def outer():
    x = 10
    
    def inner():
        print(x)
    
    inner()
```

Why can inner() access x?

Because Python follows the LEGB Rule.

### 🔥 LEGB Rule (Critical Concept)

Python resolves variables in this order:

L → Local

E → Enclosing

G → Global

B → Built-in

In nested functions:

inner() looks for x

Not in its local scope

Found in enclosing scope (outer)

So it uses that value


------
## 🔹 Lifetime in Nested Functions

Normal case:
```py
def outer():
    x = 10
    return x
```

After outer() finishes → x is destroyed.

BUT:

If returned as a closure:
```py
def outer():
    x = 10
    
    def inner():
        return x
    
    return inner
```
Now:

```py
func = outer()
print(func())
```
Even though outer() finished, x still exists.

Why?

Because Python creates a closure object that keeps x alive.

This is deeper behavior of the execution model.

-------------------
## 🔬 Concept: Pure vs Impure Functions

### Pure function:
```py
def add(a, b):
    return a + b
```
- Same input → Same output
- No side effects
- No global dependency

### Impure function:

```py
count = 0

def increment():
    global count
    count += 1
```

- Depends on external state
- Harder to reason about
- Professional systems aim for more pure functions.