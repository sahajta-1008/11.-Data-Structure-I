def constant_steps(n):
    return 1


def log_steps(n):
    low,high,checks=0,n-1,0
    while low<=high:
        mid=(low+high)//2
        checks+=1
        low=mid+1
    return checks


def linear_steps(n):
    checks=0
    for i in range(n):
        checks+=1
    return checks


def quadratic_steps(n):
    checks=0
    for i in range(n):
        for j in range(n):
            checks+=1
    return checks


rungs=[("O(1)",constant_steps),("O(log n)",log_steps),("O(n)",linear_steps),("O(n^2)",quadratic_steps)]

print("rung       steps at n=1000   steps at n=2000   n doubled: steps x")

for name,count in rungs:
    steps_1000=count(1000)
    steps_2000=count(2000)
    print(f"{name:<10} {steps_1000:>15,} {steps_2000:>17,} {(steps_2000/steps_1000 if steps_1000 else 0):>17.2f}")

print("(every number above was counted by running the loops)")
print()

n=int(input("Big n to test (the demo uses 1000000): "))
print("At n = 1,000,000:  O(1) =",constant_steps(n),"  O(log n) =",log_steps(n),"  O(n) =",f"{linear_steps(n):,}")
print("O(n^2) would be",f"{n*n:,}","steps: too many to count here.")