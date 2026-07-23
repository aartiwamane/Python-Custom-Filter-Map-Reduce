def Validate(func,iterable):
    if not callable(func):                                               #Validates whether func is callable and iterable is iterable.
        print(f"TypeError: {type(func).__name__!r} object is not callable")     #Returns True if valid, otherwise False.
        return False

    try:
        iter(iterable)
    except TypeError:
        print(f"TypeError: {type(iterable).__name__!r} object is not iterable")
        return False

    return True


def FilterX(func, iterable):            #returns the list containing the elements for which func(Elements) Evaluate to True

    if not Validate(func,iterable):
        return None
    
    Result = list()
    Ret = False

    for no in iterable:
        Ret = func(no)      #Ret = ChkEven(no)
        
        if Ret:
            Result.append(no)

    return Result

def MapX(func, iterable):

    if not Validate(func,iterable):         #Applies func to every element and returns a new list.
        return None                         
    
    Result = list()

    for no in iterable:
        Value = func(no)        #Value = Square(no)
        Result.append(Value)

    return Result

def ReduceX(func,iterable):
    
    if not Validate(func,iterable):              #Reduces an iterable to a single value using func.
        return None

    if len(iterable) == 0 :
        print(f"Error: Cannot reduce an empty iterable.")
        return None
    
    Result = iterable[0]
    for no in iterable[1:]:
        Result = func(Result,no)       #Result = Summation(no)
    
    return Result
