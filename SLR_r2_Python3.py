import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import r2_score

Age = np.array([43,21,25,42,57,59,35,15,55,50,65,10,45,35])
Glucose = np.array([99,65,79,75,87,81,80,80,90,70,95,67,90,82])


plt.scatter(Age, Glucose)
plt.xlabel("Age")
plt.ylabel("Glucose")
plt.title("Glucose Level vs Age")
plt.show()

def simpleLRcoeffsManual(X, Y):
  xAvg= np.mean(X)
  yAvg= np.mean(Y)

  num= np.sum((X - xAvg) * (Y - yAvg))
  den = np.sum((X-xAvg) ** 2)

  b1 = num / den
  b0= yAvg - b1 * xAvg

  return b0, b1


b0, b1= simpleLRcoeffsManual(Age, Glucose)
yhat= b1 * Age + b0

plt.scatter(Age, Glucose)
plt.plot(Age, yhat, color= "red")

plt.xlabel("Age")
plt.ylabel("Glucose Level")
plt.title("Glucose vs Age with Regression Line")

plt.show()

def simpleLRscore(y, yhat):
  yAvg = np.mean(y)

  RSE= (np.sum((y - yhat) ** 2) / np.sum((y - yAvg) ** 2))
  r2= 1-RSE

  return r2

import doctest
"""
  >>> print('b1:', round(simpleLRcoeffsManual(Age, Glucose)[1], 3))
  b1: 0.354
  >>> print('b0:', round(simpleLRcoeffsManual(Age, Glucose)[0], 3))
  b0: 67.348
  >>> print('r2:', round(simpleLRscore(Glucose, yhat), 3))
  r2: 0.357
"""

doctest.testmod()