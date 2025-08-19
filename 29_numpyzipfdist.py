# Zipf Dist: its definition is like.. common word in English has nearly  1/5  time as of he most hidi words{ matlb ki jb hm 
# hindi bolte hai to kam se kam 1/5 word to engish aa hi jaata hai }
# Parameter - a(dist parameter), size
 
# Sample for zipf dist with a as 2 with size 2*3
from numpy import random
durgesh = random.zipf(a = 2, size = (2,3))
print(durgesh)     #Output:   [[1 2 1]    [1 14 1]]

# Visualization of zipf dist 
from numpy import random
import matplotlib.pyplot as plt 
import seaborn as sns
durgesh  = random.zipf(a = 2, size  = 1000)
sns.distplot(durgesh[durgesh< 10], kde = False)
plt.show