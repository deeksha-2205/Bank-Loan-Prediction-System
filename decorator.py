def decorater(func):
    def wrapper(name):
        print("before function call")
        func(name)
        print("after function call")
    return wrapper
    
@decorater
def greet(name):
       print("Hello!", name)
greet("Deeksha") 