def caching_fibonacci():
    # This function demonstrates how closure concept working in Python
    # caching_fibonacci() provide fibonacci(n) function to initialize and saves cache
    # (already calculated Fibonacci numbers)
    # fibonacci(n) contains calculation logic
    # To use this function, assign the result of executing caching_fibonacci() function to a variable.
    # Then initialize function fibonacci(n) in the variable with the desired n value.


    # Create empty cache for fibonacci sequence
    cache = {}

    # Define inner function which calculate next Fibonacci number
    def fibonacci(n: int):
        # First Fibonacci number is always 0
        if n <= 0:
            return 0
        # And second Fibonacci number is always 1 (by definition)
        elif n == 1:
            return 1
        # Return number from cache if we previously calculated it (save some time)
        elif n in cache:
            return cache[n]
        # If we do not have yet this number in cache - calculate it
        else:
            cache[n] = fibonacci(n - 1) + fibonacci(n-2)
            return cache[n]
    # Outer function returns inner function as object to create closure
    return fibonacci
