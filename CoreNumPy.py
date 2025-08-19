# Working with Numpy
# Importing of NumPy:
# If you have Python and PIP already installled on a system, then installation of NumPy is very easy.
# Install it using this command.
# C:\Users\Your Name>pip install numpy

# If this command fails, then use a python distribution that already has NumPy installed like, Anaconda, Spyder etc.

# Import NumPy
# Once NumPy is installed, import it in your applications by adding the import keyword:   import numpy

# Now NumPy is imported and ready to use.
# Example Get your own Python Server
import numpy 
arr = numpy.array([1,2,3,4,5])
print(arr)

# ==>Numpy as np
# NumPy is usually imported under the np alias.
# alias: In Pyhton alias are an alternate name for referring to the same thing.
# Create an alias with the as keyword while importing :
# import numpy as np
# Now the NumPy package can be referred to as np instead of numpy.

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

# NumPy Random Module
# NumPy's random module contains functions that can generate random numbers or select random elements from a dataset. 
# It is commonly used in simulations,data analysis, and machine learning.
# Here are some important functions.
#    =>np.random.rand():Generate random numbers from a uniform distribution between  0 and 1.
#    =>np.random.randn():Generates random numbers from a standard normal distribution (mean = 0, std = 1).
#    =>np.random.randint():Generates random integers.
#    =>np.random.choice(): Selects random elements from an array.
#    =>np.random.shuffle(): Random shuffles elements in an array.

# Example:
#1. Generates 5 random numbers between 0 ant 1.
import numpy as np
random_numbers = np.random.rand(5)
print(random_numbers)
# Output:[0.08900671 0.08611889 0.66356234 0.76910305 0.59937271]

#2.Generates Random Numbers using randn()
# Generates random numbers from the standard normal distribution.
import numpy as np
# Generates 5 random number from standard normal distribution
random_normal = np.random.randn(5)
print(random_normal)
# Output:[-0.34311133  0.89454358  0.58627693 -1.53584869 -0.36064431]

#3.Generate Random Integers Using randint()
# Generate random integers within a given range.
import numpy as np
# Generate 5 random integers between 1 and 10
random_integers = np.random.randint(1,10,5)
print(random_integers)
# Output:[1 1 9 6 6]

#4. Random Selection Using choice()
# Select random elements from a given array.
import numpy as np
# Define an array
arr = np.array([1,2,3,4,5,6])
# Randomly select 3 elements from the array
random_selection  = np.random.choice(arr,3)
print(random_selection)
# Output:[4 1 4]

#5.Shuffle Elements Using shuffle()
# Shuffles the elements of an array in place.
import numpy as np
# Define an array
arr = np.array([1,2,3,4,5])
# Shuffle the array
np.random.shuffle(arr)
print(arr)
# Output:[5 1 3 2 4]

# NumPy Random Module
# 1.Generate Random Numbers using rand()
# Generates a 1D array of random numbers between 0 and 1.
import numpy as np
# Generate 5 random numbers between 0 and 1
random_numbers1 = np.random.rand(5)
print(random_numbers1)
# Output:[0.88433126 0.35785897 0.51011727 0.37477511 0.78033876]

#2.Generate Random Numbers Using randn()
# Generates random numbers from the standard normal distribution.
import numpy as np
# Generate 5 random numbers from standard normal distribution.
random_normal = np.random.randn(5)
print(random_normal)
# Output:[ 0.95859522  0.71478378 -0.02197266  1.62908978  0.80433738]

#3. Generate Random Integers Using randint()
# Generates random integers within a given range.
import numpy as np
# Generate 5 random integers between 1 and 10.
random_integers1 = np.random.randint(1,10,5)
print(random_integers1)
# Output:[6 5 4 6 4]

#4.Random Selection Using choice()
# Select random elements from a given array
import numpy as np 
# Define an array
arr = np.array([1,2,3,4,5])
# Randomly select 3 elements from the array

random_selection1 = np.random.choice(arr,3)
print(random_selection1)
#Output:[5 1 2]

#5.Shuffle Elements Using shuffle()
# Shuffles the elements of an array in place.
import numpy as np 
# Define an array
arr = np.array([1,2,3,4,5])
# Shuffle the array
np.random.shuffle(arr)
print(arr)
# Output:[2 5 1 3 4]

# Sure let's break down these concepts related to selecting, retrieving,iterating,manipulating shapes and stacking/splitting arrays in NumPy.
# I'll providing explanations along with programming examples.

# 1.Selecting & Retrieving Data
# Example 1: Selecting elements from a 2D array
import numpy as np 
#Create a 2D array 
arr = np.array([[1,2,3],[4,5,6],[7,8,9]])
# Select the element at row 1 , column 2 (indexing starts from 0 )
element = arr[1,2]
print(element)   #Output:6

#2.Data Slicing: 
# =>slicing allows you to retrieve a range of elements from an array. The syntax is [start:end],where start is inclusive and end is exclusive.
# Example 2 : Slicing a 1D array
# Create a 1D array
arr  = np.array([10,20,30,40,50])
# Slice from index 1 to 3.
sliced_arr = arr[1:4]
print(sliced_arr)  #Output:[20 30 40]

# Example 3 : Slicing a 2D array
# Create a 2D array
arr = np.array([[1,2,3],[4,5,6],[7,8,9]])
# Slice rows 0 to 2 and columns 1 to 2
sliced_arr1 = arr[0:2,1:3]
print(sliced_arr1)    #Output:[[2 3]
                         #  [5 6]]

# 3.Iterating Over NumPy Data
# =>You can iterate over NumPy arrays just like you would with lists,but NumPy also provides an efficient 
# nditer() method for iterating over multi-dimensional arrays.

# Example 4: Iterating over a 2D array
# Copy Code
# Create a 2D array
arr = np.array([[1,2,3],[4,5,6],[7,8,9]])
# Iterate using a nested loop
for row in arr:
    for element in row:
        print(element,end="")
        #Output: 1 2 3 4 5 6 7 8 9 

# Example 5: Iterating with nditer()
# Copy Code
#Create a 2D array
arr = np.array([[1,2,3],[4,5,6]])
# Iterate using np.diter()
for x in np.nditer(arr):
    print(x,end="")   # Output: 1 2 3 4 5 6

# 4.Shape Manipulation
# =>The shape of a NumPy array can be modified using methods like reshape() or resize().
# Example 6 : Reshaping a 1D array to 2D.
# Copy Code
arr = np.array([1,2,3,4,5,6])
#Reshape to 2 rows, 3 columns.
reshaped_arr = arr.reshape(2,3)
print(reshaped_arr) #Ouput:[[1 2 3]
                            #   [4 5 6]]
# Example 7: Flattening a 2D array back to 1D.
# Copy Code
arr = np.array([[1,2,3],[4,5,6]])
#Flatten the array
flattened_arr = arr.flatten()
print(flattened_arr)     #Output:[1 2 3 4 5 6]

# 5. Stacking Arrays
# => You can stack arrays either vertically (vstack()) or horizontally(hstack()).
#Example: Vertical Stacking
# Copy Code 
#Create  two arrays
arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])
#Stack Vertically
stacked_arr = np.vstack((arr1, arr2))
print(stacked_arr)
# Output:[[1 2 3]
        #    [4 5 6]]

#Example 9: Horizontal Stacking
# Copy Code 
#Stack arrays horizontally 
stacked_arr = np.hstack((arr1,arr2))
print(stacked_arr)   #Output:[1 2 3 4 5 6]

#6. Splitting Arrays
# =>You can split arrays into multiple smaller arrays using split().
#Example 10: Splitting a 1D array.
# Copy Code 
# Create a 1D array
arr = np.array([1,2,3,4,5,6])
# split into  3 equal parts
splitted_arr  = np.split(arr, 3)
print(splitted_arr)
# Output:[array([1, 2]), array([3, 4]), array([5, 6])]

#Example 11: Splitting a 2D array
# Copy Code 
# Create a 2D array
arr = np.array([[1,2,],[3,4],[4,5]])
#Split along rows (axis = 0)
splitted_arr = np.split(arr,3)
for sub_arr in splitted_arr:
    print(sub_arr)   #Output: [[1 2]] [[3 4]]   [[4 5]]

# Split along rows(axis = 0)
splitted_arr = np.split(arr, 3)
for sub_arr in splitted_arr:
    print(sub_arr)                 #Output: [[1 2]]  [[3 4]] [[4 5]]    
                             