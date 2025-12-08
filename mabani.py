import random as k
g=["v","t","r","p"]
b=["m","n","c","x"]
days="saturday sunday monday tuesday wednsday thursday friday".split()
k.shuffle(b)
nn=(list(zip(b,g)))
for b,g in nn:
    day=k.choice(days)
    print(f"{g} love{b}on{day}")