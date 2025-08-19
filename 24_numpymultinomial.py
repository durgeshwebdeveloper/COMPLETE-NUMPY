# Multinomial dist: it is a generalization of binomial dist.
# Parameter - n(number of possibility or outcome), pvals(list of possibility or outcome), size(shape of returned array)

# Draw out a sample for dice roll
from numpy import random
durgesh =  random.multinomial( n = 6, pvals = [1/6, 1/6, 1/6, 1/6, 1/6, 1/6])
print(durgesh)    #Output: [0 0 3 2 0 1]

# Multinomial samples will not produce a single value , they will produce one value for each pvals. 