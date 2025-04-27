T = 0.1
steps = 50
#alpha is such that int of f from 0 to T = steps
alpha = 6*steps/T**3
g = lambda x : -alpha/3*x**3 + alpha/2*T*x**2

last_t = 0
curr_t = 0

wait_times = []
for i in range(50):
    curr_t = 0
    while g(curr_t) < i:
        curr_t += 0.00001
    wait_times.append(curr_t - last_t)
    last_t = curr_t

print(wait_times)
print(sum(wait_times))
print(len(wait_times))
