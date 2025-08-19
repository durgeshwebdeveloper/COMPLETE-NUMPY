# Finding GCD(Greatest Common Denominator), also known as HCF(Highest Common Factor)

# Here we will find the HCF of the below 2 numbers:
import numpy as np 
durgesh1 = 6 
durgesh2 = 9 
durgeshnew = np.gcd(durgesh1, durgesh2)
print(durgeshnew)   #Output: 3
# => The answer will be 3 because that is the highest number and both number can be divided by (6/3 = 2 and 9/3 = 3)

# Finding GCD in an array:
# The reduce() mehod willuse the ufunc, in this case the gcd() function on each element and it will reduce the array  by 1 dimension. 
import numpy as np 
durgesh = np.array([20, 8, 32, 16, 36])
durgeshnew = np.gcd.reduce(durgesh)
print(durgeshnew)    #Output: 4
# It will return 4 because 4 is the highest number of all values that can be divided in between array.