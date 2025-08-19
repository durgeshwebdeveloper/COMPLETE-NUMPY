# Norma(Gaussian) distribution - very important 
# random.normal() method - loc(mean), scale(standard deviation), size

# We are generating a random normal distribution of size 2*3.
from numpy import random 
import numpy as np 
durgesh = random.normal(size = (2, 3))
print(durgesh)   #Output:[[-0.71074519 -0.65432272 -0.70537026][-0.51832942  0.17287001 -0.09480173]]
 

# Here we will generate a random normal dist of size 2*3 with mean at 1 and standard deviation of 2:
from numpy import random 
durgesh = random.normal(loc = 1, scale = 2, size = (2,3))
print(durgesh)  #Output:[[ 0.28239229  5.07140124 -1.80906182] [-0.00537749  0.45737378  1.95451095]]

# Visualization of normal distribution 
from numpy import random 
import matplotlib.pyplot as plt 
import seaborn as sns 
sns.distplot(random.normal(size = 100), hist = False)
plt.show()

# The curve of a normal dist is also called as bell curve