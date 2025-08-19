# Pareto Dist : 80 : 20 ratio.   (20% factors cause 80% outcome or result)
# Parameter - a(shape parameter), size

# Sample for pareto dist with shape 2 with size 2*3
from numpy import random
durgesh = random.pareto(a = 2, size = (2,3))
print(durgesh)   #Output: [[0.22504862 1.32371639 0.30546774] [0.21426095 0.12180966 0.17019966]]

# Visualization of Pareto Dist 
from numpy import random
import matplotlib.pyplot as plt 
import seaborn as sns
sns.distplot(random.pareto(a = 2, size = 1000), kde = False)
plt.show()