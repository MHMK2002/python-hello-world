global_var = "I am global"


def modify_global():
    global global_var
    global_var = "I am modified global"


print(global_var)
modify_global()
print(global_var)
