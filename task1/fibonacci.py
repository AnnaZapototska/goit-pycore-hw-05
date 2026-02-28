#task 1

def caching_fibonacci():
    #empty dict cache
    cache = {}

    #function to calculate fibonacci n-е 
    def fibonacci(n):
        if n <= 0:
            return 0
        elif n == 1:
            return 1
        elif n in cache:
            return cache[n]
        else:
            cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
            return cache[n]
        
    #return function fibonacci(n)
    return fibonacci

#run function caching_fibonacci
fib = caching_fibonacci()

print(fib(4))
print(fib(1)) 
