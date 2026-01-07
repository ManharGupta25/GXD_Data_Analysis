# -*- coding: utf-8 -*-
"""
Created on Sat Oct 26 20:51:47 2024

@author: manha
"""

#error model for GXD's

import numpy as np;
import pandas as pd;
import matplotlib.pyplot as plt;
#import math

#qe_file = pd.read_csv('C:/Users/manha/Downloads/GXD_LLNL_QE.xlsx', index_col="Energy")
#qe = qe_file[["QE"]]
I_2= pd.read_csv('C:/Users/manha/OneDrive/Documents/GXD/Data/plot-data light-blue.csv', index_col='x') #read the file
#I_2 = I_2.set_index('x') #set the index column
I_3 = pd.read_csv('C:/Users/manha/OneDrive/Documents/GXD/Data/plot-data blue (version 1).csv', index_col='x')
I_4 = pd.read_csv('C:/Users/manha/OneDrive/Documents/GXD/Data/plot-data maroon.csv', index_col='x')
I_5 = pd.read_csv('C:/Users/manha/OneDrive/Documents/GXD/Data/plot_orange.csv', index_col='x')
T_lst=np.array([])

intensity_lst_lblue =[]
for index, row in I_2.iterrows(): # loop to get temperature value from the data
    ''' iterows as an iterable has 'index' as the iterable containing index col values  (0,1,...n)
    'row' is an iterable itself with each of its elements 
    as the columns (excluding index column) of the data frame '''
    
    I = row[0]* (10**7) #multiplying graph intensity values by 10**7 as has been indicated in the graph
    E = index * (10**3) #Temp in keV --> eV so multiplied by 1000
    T= np.abs(E/(np.log(1/I))) # from I = exp(-E/T); T will be in eV and will be positive values (reason for np.abs)
    T_lst = np.append(T_lst, T) #append in np works like concatenation operator; the original has to be reassigned
    intensity_lst_lblue.append(I)
I_2["Temp"] = T_lst
avg_T = sum(I_2['Temp'])/len(I_2['Temp'])
print("--- Light blue curve ---")
#I_2.sort_index(inplace = True)
print(I_2)
print("Average Temperature =", avg_T)





T_lst = []
intensity_lst_blue =[]
for index, row in I_3.iterrows(): # loop to get temperature value from the data
    #iterows as an iterable has 'index' as the iterable containing index col values  (0,1,...n)
    #'row' is an iterable itself with each of its elements 
    #as the columns (excluding index column) of the data frame
    I = row[0]* (10**7) #multiplying graph intensity values by 10**7 as has been indicated in the graph
    E = index * (10**3) #Temp in keV --> eV so multiplied by 1000
    T= np.abs(E/(np.log(1/I))) # from I = exp(-E/T); T will be in eV and will be positive values (reason for np.abs)
    T_lst = np.append(T_lst, T) #np.append works like concatenation operator; original var has to be reassigned
    intensity_lst_blue.append(I)
print("---Blue curve ---")
I_3["Temp"] = T_lst
#I_3.sort_index(inplace = True)
print(I_3)


n=0
T_lst=[]
intensity_lst_maroon = []
for index, row in I_4.iterrows(): # loop to get temperature value from the data
    ''' iterows as an iterable has 'index' as the iterable containing index col values  (0,1,...n)
    'row' is an iterable itself with each of its elements 
    as the columns (excluding index column) of the data frame '''
    I = row[0]* (10**7) #multiplying graph intensity values by 10**7 as has been indicated in the graph
    E = index * (10**3) #Temp in keV --> eV so multiplied by 1000
    T= np.abs(E/(np.log(1/I))) # from I = exp(-E/T); T will be in eV and will be positive values (reason for np.abs)
    T_lst = np.append(T_lst, T) #append in np works like concatenation operator; the original has to be reassigned
    intensity_lst_maroon.append(I)
print("---Maroon curve ---")
I_4["Temp"] = T_lst
#I_4.sort_values(I_4.iloc[:,0], inplace = True)
print(I_4)

T_lst=[]
intensity_lst_orange = []
for index, row in I_5.iterrows(): # loop to get temperature value from the data
    ''' iterows as an iterable has 'index' as the iterable containing index col values  (0,1,...n)
    'row' is an iterable itself with each of its elements 
    as the columns (excluding index column) of the data frame '''
    I = row[0]* (10**7) #multiplying graph intensity values by 10**7 as has been indicated in the graph
    E = index * (10**3) #Temp in keV --> eV so multiplied by 1000
    T= np.abs(E/(np.log(1/I))) # from I = exp(-E/T); T will be in eV and will be positive values (reason for np.abs)
    T_lst = np.append(T_lst, T) #append in np works like concatenation operator; the original has to be reassigned
    intensity_lst_orange.append(I)
print("---Orange curve ---")
I_5["Temp"] = T_lst
#I_4.sort_values(I_4.iloc[:,0], inplace = True)
print(I_5)

#plotting plasma temperature values with respect to X-ray intensity
ax = plt.axes()
ax.set(xlabel = "X-ray intensity", ylabel = 'Plamsa temperature (eV) ', title='Plasma temp variation with intensity')
plt.plot(intensity_lst_lblue, I_2['Temp'], 'o',label ="lblue curve from original")
plt.plot(intensity_lst_blue, I_3['Temp'], 'bo', label = "blue curve from original")
plt.plot(intensity_lst_maroon, I_4['Temp'], 'ro',label = "maroon curve from original")
plt.plot(intensity_lst_orange, I_5['Temp'], 'o',color='orange',label = "orange curve from original")
ax.legend()
plt.show()

#plotting plasma temperature valeus with respect to energy of the plasma 
ax_2 = plt.axes()
ax_2.set(xlabel="X-ray energy (keV)", ylabel= 'Plasma temperature(eV)', title = "Plasma temp variation with energy")
plt.plot(I_2.index, I_2['Temp'], 'o', label = "lblue curve from the original")
plt.plot(I_3.index, I_3['Temp'], 'bo', label = "blue curve from the original")
plt.plot(I_4.index, I_4['Temp'], 'ro', label = "maroon curve from the original ")
plt.plot(I_5.index, I_5['Temp'], 'o',color='orange', label = "orange curve from original")
ax_2.legend()
plt.show()








    
    

#E = E_values[0]
#T= T_vals[0]
#I=np.exp(-E/T) #where E is the energy of the photon in eV and T is the temperature of the plasma in eV

