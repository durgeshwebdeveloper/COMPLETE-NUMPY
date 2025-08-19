# Slicing Array => Slicing in python means taking elements from one given index to another.
#[Start : End]  ,  [Start : End : Step]
#  ( 2, 2, -1) => Here -1 means inn ko tod do mujhe nhi pta kitna kitna todnaa hai apne hisaab se todo

#Now we will slicing an elements from 1 to 5 :
import numpy as np
durgesh = np.array([1,2,3,4,5,6,7,8,9])
print(durgesh[1:5])    #Ouput:[2 3 4 5]

# Now will slice from index 4 to the end value
import numpy as np
durgesh = np.array([1,2,3,4,5,6,7,8,9])
print(durgesh[4:])    #Ouput:[5 6 7 8 9]

# Now will slice the element from the beginning to index 4
import numpy as np
durgesh = np.array([1,2,3,4,5,6,7,8,9])
print(durgesh[:4])     #Ouput:[1 2 3 4]

#Negative slicing=> index 3 to end
import numpy as np
durgesh =np.array([ 1,2,3,4,5,6,7])
print(durgesh[-3:-1])     #Ouput:[5 6]

#Step: You will use step value to determine the step of the slicing
#Return  every other value from index 1 to 5
import numpy as np
durgesh = np.array([1,2,3,4,5,6,7])
print(durgesh[1:5:2])    #Ouput:[2 4]

#Now return every other number from the entire array 
import numpy as np
durgeh = np.array([1,2,3,4,5,6,7,8,9])
print(durgesh[::2])    #Ouput:[1 3 5 7]

#slicing 2-D Array: print 7,8,9
import numpy as np
durgesh = np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(durgesh[1,1:4])    #Ouput:[7 8 9]

#Another Example
import numpy as np
durgesh = np.array([[1,2,3,4,5,],[6,7,8,9,10]])
print(durgesh[0:2,2])     #Ouput:[3 8]

#Another example tough 2-D => print from both index 1:4
import numpy as np
durgesh = np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(durgesh[0:2,1:4])      #Ouput:[[2 3 4] [7 8 9]]