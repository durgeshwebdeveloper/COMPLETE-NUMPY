# ==>Importing of Numpy:
# Installation of Numpy
# If you have Python and PIP already installed on a system , then installation of Numpy is very easy.
# Install it using this command:
# C:\Users\iitia\OneDrive\Documents\COMPLETE NUMPY> pip install Numpy
# If this command fails, then use a python distribution that already  has Numpy installed like, Anaconda, Spyder  etc.

# ==>Import Numpy
# Once NumPy is installed , import it in your applications by adding the import keyword:
import numpy
# Now Numpy is imported and ready to use.
# Example  Get your own Python Server.
import numpy
arr = numpy.array([1,2,3,4,5])
print(arr)    #Ouput: [1 2 3 4 5]

# ==>Numpy as np
# NumPy is usually imported under the np alias.
# alias: In Pyhton alias are an alternate name for referring to the same thing.
# Create an alias with the as keyword while importing :
# import numpy as np
# Now the NumPy package can be referred to as np instead of numpy.

# Example : 
import numpy as np
arr = ([1,2,3,4,5])
print(arr)     #Ouput:[1, 2, 3, 4, 5]

# Checking NumPy Version 
# The version string is stored under __version__attribute.
# Example:
import numpy as np
print(np.__version__)   #Ouput:2.3.1

# ==>NumPy array creation & basic operation 
# Create a NumPy ndarray Object

# NumPy is used to work with arrays. The array object in NumPy is called ndarray=nth dimensional array.

# We can create a NumPy ndarray object by using the array() function.
# Example :
import numpy as np
arr = np.array([1,2,3,4,5])
print(arr)     #Ouput:[1 2 3 4 5]
print(type(arr))     #Ouput:<class 'numpy.ndarray'>

# type(): This built-in Pyhton function tell us the type of the object passed to it. Like in above code it shows() that arr is numpy .ndarray type.

#1.To create an ndarray, we can pass a list ,tuple or any array-like object into the array() method,and it will be converted into an ndarray.
# Example 
# Use a tuple to create a NumPy array:
import numpy as np
arr = np.array((1,2,3,4,5))
print(arr)     #Ouput:[1 2 3 4 5]

# Dimensions in Arrays 
# A dimension in arrays is one level of array depth(nested arrays).
# Nested Array: are arrays that have arrays as their elements.


#2. 0-D Arrays:
# 0-D arrays,or Scalars, are the elements in an array . Each value in an array is a  0-D array.
# Example:
# Create a 0-D array with value 42.
import numpy  as np
arr = np.array(42)
print(arr)      #Ouput:42


#3.1-D Arrays 
# An array that has 0-D arrays as its elements is called uni-dimensional or 1-D array.
# These are the most common and basic arrays.
# Example:
# Create a 1-D array containing the values 1,2,3,4,5:
import numpy as np
arr = np.array([1,2,3,4,5])
print(arr)       #Ouput:[1 2 3 4 5]

#4.2-D Arrays
# An array that has 1-D array as its element is called a 2-D array.
# These are often used to represent matrix of 2nd order tensors.
# NumPy has a whole sub module dedicated towards matrix operations called numpy.mat
# Example:
# Create a 2-D array containing two arrays with the values 1,2,3 and 4,5,6:
import numpy as np
arr = np.array([[1,2,3],[4,5,6]])
print(arr)     #Ouput:[[1 2 3] [4 5 6]]

#5. 3-D Arrays
# An array that has 2-D arrays(matrices) as its elements is called 3-D array.
# These are often used to represent a  3rd ordder tensor.
# Example:
# Create a 3-D array with two 2-D arrays, both containing two arrays with the values 1,2,3 and 4,5,6.
import numpy as np
arr = np.array([[[1,2,3],[4,5,6]],[[1,2,3],[4,5,6]]])
print(arr)       #Ouput:[[[1 2 3]  [4 5 6]]  [[1 2 3]  [4 5 6]]]

# Check Number of Dimensions? 
# NumPy Arrays provides the ndim attributes that returns an integer that tells us how many dimensions the array have.
# Example:
# Check how many dimensions the array have:
import numpy as np
a = np.array(42)
b = np.array([1,2,3,4,5])
c = np.array([[1,2,3],[4,5,6]])
d = np.array([[[1,2,3],[4,5,6]],[[1,2,3],[4,5,6]]])
print(a.ndim)      #Ouput: 0
print(b.ndim)      #Ouput: 1
print(c.ndim)      #Ouput: 2
print(d.ndim)      #Ouput: 3

# Higher Dimensional Arrays
# An array can have any number of dimensions.
# When the array is created, you can define the number of  dimensions by using the ndmin argument.
# Example:
# Create an array with 5 dimensions and verify that it has 5 dimensions:
import numpy as np
arr = np.array([1,2,3,4],ndmin=5)
print(arr)      #Ouput:[[[[[1 2 3 4]]]]]
print("Number of Dimension:",arr.ndim)     #Ouput:Number of Dimension: 5



