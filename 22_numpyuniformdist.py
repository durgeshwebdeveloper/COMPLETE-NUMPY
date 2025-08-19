# Uniform dist - it is only made for probability(p)
# Parameter - a(Lower bound - 0.0), b(Upper bound - 1.0), size
from numpy import random
durgesh = random.uniform(size = (2,3))
print(durgesh)   #Output:[[0.48418691 0.39192302 0.44376481] [0.4547189  0.03619328 0.89508238]]

# Visualization of uniform dist 
from numpy import random 
import matplotlib.pyplot as plt 
import seaborn as sns 
sns.distplot(random.uniform(size = 1000), hist=False)
plt.show()