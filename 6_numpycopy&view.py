#Difference between NumPy Copy and NumPy View.
#Copy =>  We will make a copy, change in original  array , and display both.  {Original same rahega new wale mein bas change aayega}
import numpy as np
durgesh = np.array([1,2,3,4,5])
durgesh1 = durgesh.copy()
durgesh1[0] = 12
print(durgesh)    #Ouput:[1 2 3 4 5]
print(durgesh1)    #Ouput:[12  2  3  4  5]

# View => Now we will make a view, change original , display    { Dono mein changes hoga original wala ho ya new wala}
import numpy as np
durgesh = np.array([1,2,3,4,5])
durgesh1 = durgesh.view()
durgesh[0] = 31
print(durgesh)   #Ouput:[31  2  3  4  5]
print(durgesh1)   #Ouput:[31  2  3  4  5]
#View original ko show krta h always