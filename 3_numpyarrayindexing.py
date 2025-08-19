# 1-D Array accessing is the same as accessing an array element, start with  0, second 1
import numpy as np
durgesh = np.array([1,2,3,4])
print(durgesh[1])   #Ouput: 2

# We can get the third and fourth elements from adding them
import numpy as np
durgesh = np.array([1,2,3,4])
print(durgesh[2] + durgesh[3])    #Ouput:  7

#Accessing the 2-D => It is like a rows and columns.
import numpy as np
durgesh = np.array([[1,2,3,4,5],[6,7,8,9,10]])
print('2nd element in the 1st rows',durgesh[0,1])    #Ouput: 2nd element in the 1st rows 2
print("5th element in the 2nd rows",durgesh[1,4])    #Ouput: 5th element in the 2nd rows 10

#Accessing the 3-D => same as accessing
import numpy as np
durgesh = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
print(durgesh[0, 1, 2])    #Ouput:6