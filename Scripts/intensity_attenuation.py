# -*- coding: utf-8 -*-
"""
Created on Wed Mar  5 15:05:47 2025

@author: manha
"""

'''iterows as an iterable has 'index' as the iterable containing index col values  (0,1,...n)
        'row' is an iterable itself with each of its elements 
        as the columns (excluding index column) of the data frame'''
'''for a in range(1,len(Sc_att_arr_sub.index)): # loop to get temperature value from the data
    #matching our energy values with values in the attenuation chart to get best estimate of mu/rho for that energy value'''

import numpy as np;
import pandas as pd;
import matplotlib.pyplot as plt;
#import math

I_2= pd.read_csv('C:/Users/manha/OneDrive/Documents/GXD/Data/plot-data light-blue.csv', index_col='x') #read the file
I_2.sort_index(inplace = True)
#I_2 = I_2.set_index('x') #set the index column

I_3 = pd.read_csv('C:/Users/manha/OneDrive/Documents/GXD/Data/plot-data blue (version 1).csv', index_col='x')

I_4 = pd.read_csv('C:/Users/manha/OneDrive/Documents/GXD/Data/plot-data maroon.csv', index_col='x')
I_4.sort_index(inplace = True)

I_5 = pd.read_csv('C:/Users/manha/OneDrive/Documents/GXD/Data/plot_orange.csv', index_col='x')
I_5.sort_index(inplace = True)

Sc_att_arr = pd.read_csv('C:/Users/manha/OneDrive/Documents/GXD/Data/Sc_att.csv', index_col='Photon_Energy_(eV)')
Sc_att_arr.index = (Sc_att_arr.index)/(10**(3)) #changing the energy values to keV#
T_lst=np.array([])

print(Sc_att_arr)

#pick out specific values of intensity based on the energy ranges (index_column of the datasets)
I_2_sub = I_2[(0.2 <= I_2.index) & (I_2.index <= 10)]
I_3_sub = I_3[(0.2 <= I_3.index) & (I_3.index <= 10)]
I_4_sub = I_4[(0.2 <= I_4.index) & (I_4.index <= 10)]
I_5_sub = I_5[(0.2 <= I_5.index) & (I_5.index <= 10)]
#Sc_att_arr_sub = Sc_att_arr[(170 <= Sc_att_arr.index) & (Sc_att_arr.index <= 10030)] 
#picking up values where intensity is greater than 200 and less than 10000
#choosing 170 and 10030 for continuity on either end

#print(I_2_sub)
#print(I_3_sub) #data sampling tobe redone for I_3_sub
#print(I_4_sub)
#print(I_5_sub)

x = 2*10**(-6) #mass thickness = 2 microns
th = 0.1 #threshold in keV-- we pick intenstiy values in between e_brem-th and e_brem+th

fig = plt.figure()

energy_attenuation = {} #dictionary storing the attenuation factors associated with each energy value
I_2_att_int = {}
energy_att_int={}

att_intensities = []
for e_brem in I_2_sub.index:
    Sc_att_arr_sub = Sc_att_arr[(e_brem-th <= Sc_att_arr.index) & (Sc_att_arr.index <= e_brem+th)] 
    energy_attenuation[e_brem] = np.mean(Sc_att_arr_sub[['Transmission']])

    #print(energy_attenuation[e_brem])
    print(e_brem, end=" ")
    print(energy_attenuation[e_brem])
    i_result = I_2.loc[e_brem,'y'] * np.exp(-(energy_attenuation[e_brem])*(x))

    energy_att_int[e_brem] = i_result
    I_2_att_int[e_brem] = i_result
    att_intensities.append(i_result)

plt.plot(I_2_sub.index, list(I_2_att_int.values()),'-bo',label ='light_blue_attenuated')
plt.plot(I_2_sub.index, I_2_sub['y'],'-bo',label ='light_blue_original')

I_4_att_int = {}
for e_brem in I_4_sub.index:
    Sc_att_arr_sub = Sc_att_arr[(e_brem-th <= Sc_att_arr.index) & (Sc_att_arr.index <= e_brem+th)] 
    energy_attenuation[e_brem] = np.mean(Sc_att_arr_sub[['Transmission']])
    #print(energy_attenuation[e_brem])
    print(e_brem, end=" ")
    print(energy_attenuation[e_brem])

    i_result = I_4.loc[e_brem,'y'] * np.exp(-(energy_attenuation[e_brem])*(x))

    energy_att_int[e_brem] = i_result
    I_4_att_int[e_brem] = i_result
    att_intensities.append(i_result) #common list for all attenuated intensities

plt.plot(I_4_sub.index, list(I_4_att_int.values()),'-ro',label ='maroon_attenuated')
plt.plot(I_4_sub.index, I_4_sub['y'],'-ro',label ='maroon_original')

I_5_att_int = {}
for e_brem in I_5_sub.index:
    Sc_att_arr_sub = Sc_att_arr[(e_brem-th <= Sc_att_arr.index) & (Sc_att_arr.index <= e_brem+th)] 
    energy_attenuation[e_brem] = np.mean(Sc_att_arr_sub[['Transmission']]) #take a mean of the 
    print(e_brem, end=" ")
    print(energy_attenuation[e_brem])
    i_result = I_5.loc[e_brem,'y'] * np.exp(-(energy_attenuation[e_brem])*(x))

    energy_att_int[e_brem] = i_result
    I_5_att_int[e_brem] = i_result
    att_intensities.append(i_result)

plt.plot(I_5_sub.index, list(I_5_att_int.values()),'-yo',label ='orange_attenuated')
plt.plot(I_5_sub.index, I_5_sub['y'],'-yo',label ='orange_original')

plt.show()
#plot attenuated intensities vs original intensities 
print(" ")
print(att_intensities)
#checking for validity of datapoints inside this function
    #if a.dtype !=int or a.dtype != float64:
        #print(a.dtype)
#print(att_intensities)
        





    #attenuation from Sc
    #I_result = I*np.exp()






#sub2 = sub1[]