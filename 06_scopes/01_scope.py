# Global variable
username = "chaiaurcode"
# This variable is in the global scope


def func():
    # Local variable (shadows the global variable)
    username = "chai"
    # If a variable is not found locally, Python looks in the global scope
    print("Inside func: ", username)


# Accessing the global variable
print("Global Scope: ", username)

# Calling the function
func()


# Global variable
x = 99


# -----------------------------
# Example of accessing a global variable inside a function
# -----------------------------
# def func2(y):
#     z = x + y
#     # 'x' is taken from the global scope
#     return z
#
#
# result = func2(23)
# print(result)


# -----------------------------
# Example of modifying a global variable (NOT recommended)
# -----------------------------
# def func3():
#     global x
#     # This changes the global value of x
#     # Using 'global' is generally bad practice and should be avoided
#     x = 12
#
# func3()
# print(x)


# -----------------------------
# Example of a closure
# -----------------------------
def f1():
    x = 88
    # 'x' is local to f1

    def f2():
        # f2 can access 'x' from f1 (enclosing scope)
        print(x)
        # Python remembers the value of x even after f1 finishes

    return f2


# f1 returns the function f2 along with its enclosing scope
# This is called a closure
myResult = f1()
myResult()   # Prints 88


# -----------------------------
# Closure with parameters
# -----------------------------
def chaicoder(num):
    # 'num' is captured by the inner function

    def actual(x):
        # Uses 'num' from the enclosing scope
        return x ** num

    return actual


# Creating two different closures
# f remembers num = 2
# g remembers num = 3
f = chaicoder(2)
g = chaicoder(3)


# 'x' is provided at call time
print(f(3))  # 3^2 = 9
print(g(3))  # 3^3 = 27
