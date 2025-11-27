import matplotlib.pyplot as plt
import numpy as np
students=['freshman','sophomers','junior','senior']
salary=np.array([250,300,350,400])
colors=['red','green','blue','yellow']
plt.pie(salary,labels=students,colors=colors,autopct="%1.1f%%")
plt.title('Mekonnen Company Workers',fontsize=30,

          color='red')
plt.show()