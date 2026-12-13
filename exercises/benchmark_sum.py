import numpy as np
import timeit
range=500_000
data=np.random.default_rng(0).random(range)
as_list=data.tolist()

def loop_sum(values):
    total=0
    for i in values:
        total+=i
    return total

manual=timeit.timeit(lambda: loop_sum(as_list), number=10)
auto=timeit.timeit(lambda: data.sum(), number=10)
print("range is: ", range)
print("Loop: ",manual, "NumPy: ",auto)