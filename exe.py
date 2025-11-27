"""
import matplotlib.pyplot as plt
import numpy as np
food=['mango','bannan','papaya','avocado','lemon']
price=[200,400,450,678,890]
colorsys=['red','green','blue','yellow','aqua']
plt.pie(price,labels=food,autopct="%1.1f%%")
plt.title('pie chart by mekonnen asaye'
          '',
          color='red',
          fontsize=30)
plt.show()
""
import matplotlib.pyplot as plt
import  numpy as np
score=np.random.normal(loc=80,scale=10,size=100)
plt.hist(score)
plt.title('what shall i do graph',
          color='red',
          fontsize=30)
plt.show()
"""
import matplotlib.pyplot as plt
import numpy as np
t=[23,45,67,89,60,36]
c=[100,200,300,400,500,600]
plt.plot(t,c)
plt.titile(' graph by mekonnen asye',,
    color='red'
           color='blue',fontsize=30)
plt.xlabel('what is doing know bro')
plt.show()

