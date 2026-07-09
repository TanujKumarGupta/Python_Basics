import functools
import time
@functools.lru_cache(maxsize=None)  #use when you have limited values
def fx(n):
    time.sleep(3)
    return n*n

print(fx(20))
print(fx(25))
print(fx(4))

print(fx(20))
print(fx(25))
print(fx(4))
print(fx(30))