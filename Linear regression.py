#Linear Equations - y = mx + c, m = slope, c = intercept
#m = sum((xi-mean(x)) * (yi-mean(y))) / sum((xi – mean(x))^2)
#c = mean(y) – m * mean(x)
#https://machinelearningmastery.com/simple-linear-regression-tutorial-for-machine-learning/

x = [2,3,4,5,6]
y = [5,12,14,8,16]
sum = 0
for i in x:
    sum += i
mean_x = sum/len(x)
print(mean_x)

sum = 0
for i in y:
    sum += i
mean_y = sum/len(y)
print(mean_y)

n=0
d=0

for i in range(len(x)):
    n += ((x[i]-mean_x)*(y[i]-mean_y))

for i in range(len(x)):
    d += (x[i]-mean_x)**2

m = n/d
c = mean_y - m*mean_x

print(m)
print(c)

import numpy as np
from sklearn.linear_model import LinearRegression

X = np.array([[2],[3],[4],[5],[6]])
Y = np.array([[5],[12],[14],[8],[16]])

lr = LinearRegression().fit(X,Y)
print(lr.coef_)
print(lr.intercept_)
