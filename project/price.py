import matplotlib.pyplot as plt
import numpy as np 
x= np.array([500,600,700,800,900])
y=np.array([7e6,9e6,10e6,11e6,13e6])




def normalize_area(area):
    avg_area =700
    return (area-avg_area)/100

print(normalize_area(x))
