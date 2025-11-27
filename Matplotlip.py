
""".
import matplotlib.pyplot as plt
x=[400,800,500,600,390,200]
y=[50,56,90,45,90,67]
plt.plot(x,y)
plt.show()
"""
import matplotlib.pyplot as plt
import numpy as np
xpointers=[0,400]
ypointers=[10,100]
plt.plot(xpointers, ypointers, marker='o',
         markerfacecolor='red',
         markeredgecolor='blue',
         markersize=10,
         markeredgewidth=20,
         linestyle='dotted',
         color='#03fc94',
         linewidth=5)
#plt.grid()
plt.title('student info',
          fontsize=40,
          color='green',
fontweight='bold')
plt.xlabel('temprature',
           fontsize=12,
           color='red',
           fontweight='bold'

)
plt.ylabel('result',
           fontsize=20,
           color='blue',
fontweight='bold')
plt.show()


