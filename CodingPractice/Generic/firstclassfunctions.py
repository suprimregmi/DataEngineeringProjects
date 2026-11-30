# first Class Functions
# A PL is said to have 1st class function if it treats functions as 1st class citizens
#     """
#     Firs-class-citizen(Programming):
# In a programming it is an entity which supports all the operations generally available to other entities. 
# These operations typically include being passed as an argument, returned from a function and assigned to a variable.
#     """

def square(x):
    return x*x
f =square

# print(square)
# print(f)
# print(f(5))

# def my_map(func, arg_list):
#     result= []
#     for i in arg_list:
#         result.append(func(i))
#     return result

# squares = my_map(square,[1,2,3,4,5]) # adding parenthesis square() will executes the function
# print(squares)
# def cube(x):
#     return x*x*x


# cubes = my_map(cube,[1,2,3,4,5]) # adding parenthesis square() will executes the function
# print(cubes)


# Return the function:


def logger(msg):
    def log_message():
        print('Log:',msg)
    return log_message

log_hi =logger('Hi!')
print(log_hi)
print(log_hi())
#log_hi()