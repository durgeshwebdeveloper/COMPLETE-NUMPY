# Poisson Dist => It estimate how many time an event occur.
# Param - lam(number of occurence or rate), size

# Generate a random  1  * 10 dist for the occurence 2
from numpy import random 
durgesh = random.poisson(lam = 2, size = 10)
print(durgesh)   #Output:[2 3 0 1 1 7 2 2 2 3]

# Visualization of Poisson dist 
from numpy import random 
import matplotlib.pyplot as plt 
import seaborn as sns
sns.distplot(random.poisson(lam = 2, size = 1000), kde = False)
plt.show() 

# Presenting both the plots in same figure normal and poissom dist.
from numpy import random 
import matplotlib.pyplot as plt 
import seaborn as sns 
sns.distplot(random.normal(loc = 50, scale = 7, size = 1000), hist = False, label='Normal')
sns.distplot(random.poisson(lam = 50, size = 1000), hist = False, label= 'Poisson')
plt.show()