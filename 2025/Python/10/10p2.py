import numpy as np
import scipy.optimize

data = open('input', 'r').read().strip().split('\n')

joltage_list, buttons_list = [], []

for line in data:
    line = line.split()
    joltage_list.append(tuple(int(j) for j in line[-1][1:-1].split(',')))
    buttons_list.append([tuple(map(int, b[1:-1].split(','))) for b in line[1:-1]])

total = 0
for joltage, buttons in zip(joltage_list, buttons_list):

    c = np.ones(len(buttons))
    tmp =[]
    for button in buttons:
        b = np.zeros(len(joltage))
        b[np.array(button)] = 1
        tmp.append(b)
    buttons = np.array(tmp).T
    b = np.array(joltage)
    constraint = scipy.optimize.LinearConstraint(buttons, lb=b, ub=b)
    res = scipy.optimize.milp(c, integrality=c, constraints=[constraint])
    total += res.fun


print(total)