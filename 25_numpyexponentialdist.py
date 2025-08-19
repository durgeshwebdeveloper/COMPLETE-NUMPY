# Exponential dist: it is used for describing the time till next event that is like failure or success. 
# Parameter - scale(inverse of rate(see lam poisson dist.)), size 

# Here we will draw a sample for exponential dist with 2.0 scale and 2*3 size.
from numpy import random
durgesh = random.exponential(scale = 2, size = (2,3))
print(durgesh)    # Output:[[0.48862386 2.15682006 6.92115029] [1.84720934 4.82414332 1.41081153]]

# Visualization of exponential dist 
from numpy import random 
import matplotlib.pyplot as plt 
import seaborn as sns
sns.distplot(random.exponential(size = 1000) , hist = False)
plt.show()
