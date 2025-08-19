# Chi Square Dist: it is basically used as a basis to verify the hypothesis.
# Parameter: df(degree of freedom), size

# Sample for chi square dist with df 2 with size 2*3
from numpy import random
durgesh = random.chisquare(df = 2, size = (2,3))
print(durgesh)   #Output:[[6.13959225 0.59430363 0.0974741 ] [2.71391284 0.7736321  1.15963074]]

# Visualization of chi square 
from numpy import random
import matplotlib.pyplot as plt 
import seaborn as sns 
sns.distplot(random. chisquare(df   = 1, size= 1000), hist = False)
plt.show()