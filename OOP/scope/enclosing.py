def outer_function():
    enclosing_var = "I am in the enclosing scope"

    def inner_function():
        print(enclosing_var)

    inner_function()


outer_function()


def outer_function_2():
    enclosing_var = "I am in the enclosing scope"

    def inner_function():
        enclosing_var = "I am in the inner scope"
        print(enclosing_var)

    inner_function()
    print(enclosing_var)


outer_function_2()


def outer():
    x = "outer"
    print(x)

    def inner():
        nonlocal x
        x = "inner"

    inner()
    print(x)


outer()
