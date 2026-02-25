"""
Python follows the LEGB Rule:

L → Local

E → Enclosing

G → Global (module-level)

B → Built-in

"""


x = 100

def scope():
    # error
    # The moment Python detects assignment inside a function, it treats x as a local variable for that entire function. The local x hasn’t been assigned yet.
    print("Inside fun before modification: ",x)
    x = 20
    print("Inside fun after modification",x)

scope()
print("After fun: ",x)

# ---- TWO FIXES

# Method 1: Using global
x = 100

def scope():
    global x
    print("Inside fun before modification:", x)
    # modifies global x itself
    x = 20
    print("Inside fun after modification:", x)

scope()
print("After fun:", x)


# Method 2 (Recommended Way — Avoid Global)
# Better practice: Pass and return values instead of modifying global variables.

x = 100

def scope(value):
    print("Inside fun before modification:", value)
    value = 20
    print("Inside fun after modification:", value)
    return value

x = scope(x)
print("After fun:", x)