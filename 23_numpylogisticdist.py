# Logistic dist - describe growth it is basically important in regreesion and neural network.
# Parameter  - loc(mean - 0), scale(standard deviation, 1), size 
 
# Draw 2*2 sample of logistic with mean at 1 and stddev 2.0
from numpy import random
durgesh = random.logistic(loc = 1, scale=2, size= (2,3))
print(durgesh)    #Output:[[0.04179732 4.69331692 0.67948083] [3.25948948 0.39275185 9.72945203]]

# Visualization of logistic dist 
from numpy import random
import matplotlib.pyplot as plt 
import seaborn as sns
sns.distplot(random.logistic(size = 1000), hist = False)
plt.show()