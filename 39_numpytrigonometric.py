# Trigonometric Function : numpy provides the ufuncs line sin(), cos() and tan()
# that takes valuesin radians and produce the corresponding sin, cos and tan values.
 
# Here now we will find the sin value of pi/2 
import numpy as np 
durgesh = np.sin(np.pi/2)
print(durgesh)   #Output: 1 

# We will now find the sin values of an array
import numpy as np 
durgesh = np.array([np.pi/2, np.pi/3, np.pi/4, np.pi/5])
durgeshnew =  np.sin(durgesh)
print(durgesh)    #Output: [1.57079633 1.04719755 0.78539816 0.62831853]

# Converting Degree into Radians : By default all of the trigonometric functions tells radians as parameter.
# note: radians values are pi/180* degree value.
# here we will convert all the array values to radians.

import numpy as np 
durgesh = np.array([90, 180, 270, 360])
durgeshnew = np.deg2rad(durgesh)    
print(durgeshnew)   #Output:  [1.57079633 3.14159265 4.71238898 6.28318531]

# Here we will convert Radians into degree.
import numpy as np 
durgesh = np.array([np.pi/2, np.pi, 1.5*np.pi,2*np.pi])
durgeshnew = np.rad2deg(durgesh)
print(durgeshnew)    #Output: [ 90.         180.          57.29577951 900.         360.        ]

# Here we can also find angles : arcsin(), arccos(), and arctan() 
# that takes values in radians and produce the corresponding sin, cos, and tan values.

# We will now find the angle of 1.0
import numpy as np 
durgesh = np.arcsin(1.0)
print(durgesh)    #Output:  1.5707963267948966

# Angles of each values in an array. 
import numpy as np 
durgesh  = np.array([1, -1, 0.1])
durgeshnew = np.arcsin(durgesh)
print(durgeshnew)    #Output:  [ 1.57079633 -1.57079633  0.10016742]

# Here we can also find the hypotenuse using the pythagoras theorem in numpy 
# hypot() function that takes values in radians and produce the corresponding sin, cos and tan values.

# Here we will find the hypot for 3 base and 4 perpendicular.
import numpy as np 
base = 3 
perpendicular = 4 
durgesh = np.hypot(base, perpendicular)
print(durgesh)        #Output:   5.0