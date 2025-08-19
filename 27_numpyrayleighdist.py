# Rayleigh Dist: it is used in signal  processing.
# Parameter : Scale(standard deviation , how flat the distribution is .. default 1.0),size

# Sample for Rayleigh Dist with scale of 2.0 with size of 2*3
from numpy import random
durgesh = random.rayleigh(scale = 2, size = (2,3))
print(durgesh)   #Output: [[2.21171314 4.69785705 2.19849902] [2.45053816 4.83684295 1.78795098]]

# Visualization of Rayleigh Dist
from numpy import random
import matplotlib.pyplot as plt 
import seaborn as sns
sns.distplot(random.rayleigh(size = 1000), hist = False)
plt.show()