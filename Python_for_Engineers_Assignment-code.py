import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import math
#given: 
    #layer thicknesses:
hi = np.array([50, 10, 100])   #thikness of each sampled layer
k1 = np.array([153.14, 142.42, 131.12]) #permeabilities of first layer, mD
k2 = np.array([12.1, 16.55, 13.37]) #perm of second layer
k3 = np.array ([1000.9, 949.43, 1351.13]) #perm of third layer

print ('LAYER 1 AVERAGE  PERMEABILITIES:')
k1_ar = round(math.sumprod(k1, hi)/sum(hi),2)
k1_harm = round(np.sum (hi)/np.sum(hi/k1),2)
k1_geom = round((np.prod (k1))**(1/3),2)

print ('Layer 1 Arithmetic Average Permeability = ', round (k1_ar,2), 'mD')
print ('Layer 1 Harmonic Average Permeability = ', round (k1_harm,2), 'mD')
print ('Layer 1 Goemetric Average Permeability = ', round (k1_geom,2), 'mD')

print ('LAYER 2 AVERAGE  PERMEABILITIES:')
k2_ar = round(math.sumprod(k2, hi)/sum(hi),2)
k2_harm = round (np.sum (hi)/np.sum(hi/k2), 2)
k2_geom = round((np.prod (k2))**(1/3), 2)

print ('Layer 2 Arithmetic Average Permeability = ', round (k2_ar,2), 'mD')
print ('Layer 2 Harmonic Average Permeability = ', round (k2_harm,2), 'mD')
print ('Layer 2 Goemetric Average Permeability = ', round (k2_geom,2), 'mD')

print ('LAYER 3 AVERAGE PERMEABILITIES:')
k3_ar = round(math.sumprod(k3, hi)/sum(hi),2)
k3_harm = round(np.sum (hi)/np.sum(hi/k3),2)
k3_geom = round((np.prod (k3))**(1/3),2)

print ('Layer 3 Arithmetic Average Permeability = ', round (k3_ar,2), 'mD')
print ('Layer 3 Harmonic Average Permeability = ', round (k3_harm,2), 'mD')
print ('Layer 3 Goemetric Average Permeability = ', round (k3_geom,2), 'mD')

#print('CREATING PANDAS DATAFRAME')
k1_perms_t = np.concatenate([[k1_ar], [k1_harm], [k1_geom]]).reshape(-1,1)
#print(k1_perms_t)
#print(k1_perms_t.shape)
k2_perms_t = np.concatenate([[k2_ar], [k2_harm], [k2_geom]]).reshape(-1,1)
#print(k2_perms_t)
#print(k2_perms_t.shape)
k3_perms_t = np.concatenate([[k3_ar], [k3_harm], [k3_geom]]).reshape(-1,1)
#print(k3_perms_t)
#rint(k3_perms_t.shape)
all_perms = np.concatenate(([k1_perms_t],[k2_perms_t], [k3_perms_t]), axis = 1).reshape(-1,1)
#print (all_perms)
#print(all_perms.shape)
layers = np.array([1, 1, 1, 2, 2, 2,3,3,3]).reshape(-1,1)
techniques = np.array(['Arithmetic', 'Harmonic', 'Geometric', 'Arithmetic', 'Harmonic', 'Geometric', 'Arithmetic', 'Harmonic', 'Geometric']).reshape(-1,1)
#print (layers)
array = np.concatenate((layers, all_perms, techniques), axis = 1)
#print (array.shape)
df = pd.DataFrame(array, columns = ['Layers', 'Permeability [mD]', 'Technique'])
print('TABLE OF LAYER AVEARGE PERMEABILITIES AND AVERAGING TECHNIQUES ')
print(df)

#overall average perm
k_overall = (np.prod([k1_ar, k1_harm, k1_geom, k2_ar, k2_harm, k2_geom,k3_ar, k3_harm, k3_geom]))**(1/9) #if done with geometric averaging technique
print ('OVERALL AVERAGE PERMEABILITY OF THE SAMPLE = ', round(k_overall,2), 'mD')
#print ('CREATING VISUALISATIONS')
import seaborn as sns

print ('RESULTS DESCRIPTION')
print ('The plots showing the average permeabilities of the three layers, estimated via arithmetic, harmonic and geometric averaging techniques, is provided below. From the plot, Layer 1 permeability values range from a harmonic average of 138.01 mD to a geometric average of 141.94 mD. This trend is also observed in the second layer, where average permeabilities range from 13.1 mD to 13.89 mD. Unlike layers 1 and 2, the arithmetic averaging technique estimated the highest average permeability of 12126.58 mD for layer 3, with the Geometric average being the lowest at 1086.88 mD.')


sns.catplot(
    data = df,
      y = 'Permeability [mD]',
      col = 'Layers',
      x = 'Technique',
      hue = 'Technique',
      sharey = False,
      kind = "point",
    );