import matplotlib.pyplot as plt
import numpy as np
categories=np.array(['carrot','banana','mango','lemon','avocado','potato'])
label=np.array([10,20,30,40,50,60])
plt.bar(categories,label)
plt.title('bar chart')
plt.xlabel('categories')
plt.ylabel('label')
plt.show()