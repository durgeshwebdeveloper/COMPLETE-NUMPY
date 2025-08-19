# Binomial dist - discrete dist - binary output.

# param - n(number of trials), p(probability), size(shape-returned array)

# Given 10 trial for a coin which will generate 10 data points:
    
from numpy import random
durgesh = random.binomial(n = 10, p = 0.5, size = 10)
print(durgesh)    #Output:[5 8 6 4 5 3 8 5 5 4]

# Visualization of binomial dist 
from numpy import random 
import matplotlib.pyplot as plt 
import seaborn as sns 
sns.distplot(random.binomial( n= 10, p = 0.5, size = 1000), hist = True, kde = False)
plt.show()

# Difference between normal and binomial distribution
# Normal(continues) and Binomial(discrete) 
# I use 500 data point for binomial and under 100 data point for normal distribution. 
from numpy import random 
import matplotlib.pyplot as plt 
import seaborn as sns 
sns.distplot(random.normal(loc = 50, scale = 5, size = 1000), hist = False, label = 'Normal')
sns.distplot(random.binomial(n = 100, p = 0.5, size = 1000), hist = False, label = 'Binomial')
plt.show()