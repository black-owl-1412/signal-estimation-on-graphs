import numpy as np
import math


###calcule de la distance entre la station i et j

def d(lg1,lg2,lat1, lat2):

    lg1 = math.radians(lg1)
    lg2 = math.radians(lg2)
    lat1 = math.radians(lat1)
    lat2 = math.radians(lat2)
    
    R = 6378 ##rayon de la terre en km
    lg = abs(lg2 - lg1)
    lat = abs(lat2 - lat1)


    d = 2*R*np.arcsin(np.sqrt(  (np.sin(lat/2))**2 + np.cos(lat1) * np.cos(lat2) * (np.sin(lg/2))**2 ))\
    

    return d



lat1= 48.86 
lat2 = 45.76
lg1 =  2.35     
lg2=  4.83



dist = d(lg1, lg2, lat1, lat2)


###distance entre lyon et paris
print(dist)  



import numpy as np
import openpyxl 

#np.set_printoptions(suppress=True)

##initialisation de la matrice laplacienne du graph 

A = np.zeros((299,299))


###importation des donnees
wb =  openpyxl.load_workbook("Brazilian_Weather_Stations-Temperature_1961-1990.xlsx")


sheet = wb.active





##convertir la latitude et la longitude

def convertir(s):

    a = float(s[:2])
    b = float(s[3:5])*10**(-2)

    return a+b







##latitudes et longitudes


latitudes = []
longitudes = []

for i in range(2, 301):
    lat = sheet.cell(row = i, column= 20).value
    lg = sheet.cell(row= i, column = 21).value
    lat = convertir(lat)
    lg = convertir(lg)
    latitudes.append(lat)
    longitudes.append(lg)
    



###remplissage de la matrice laplacienne du graph 
#### chaque arrete(L[i, j]) represente la distance entre la station i et j

##matrice d'adjacence
for i in range(299):
    for j in range(299):

        if j == i:
            continue
        dist = d(longitudes[i],longitudes[j],latitudes[i], latitudes[j])
        A[i,j] = np.exp((-dist**2/(2*10**5)))

##matrice des degres
D = np.zeros((299,299))
for  i in range(299):
    s = 0
    for j in range(299):
        s+= A[i, j]
    D[i,i] = s    


##la matrice laplacienne du graph 


L = D - A

l = [1 for i in range(299)]
vecteur = np.array(l)







###eigen decompostion of L 

w, v = np.linalg.eigh(L)


A_decomp = np.dot(v, np.dot(np.diag(w), v.T))

print(L-A_decomp)





###les signaux 
x_1 = np.array([sheet.cell(row = i , column=  7).value for i in range(2,301)])
x_2 = np.array([sheet.cell(row = i , column= 8).value for i in range(2,301) ])
x_3 = np.array([sheet.cell(row = i , column= 9).value for i in range(2,301) ])
x_4 = np.array([sheet.cell(row = i , column= 10).value for i in range(2,301)])
x_5 = np.array([sheet.cell(row = i , column= 11).value for i in range(2,301)])
x_6 = np.array([sheet.cell(row = i , column=12).value for i in range(2,301) ])
x_7 = np.array([sheet.cell(row = i , column=13).value for i in range(2,301) ])
x_8 = np.array([sheet.cell(row = i , column=14).value for i in range(2,301) ])
x_9 = np.array([sheet.cell(row = i , column=15).value for i in range(2,301) ])
x_10 =np.array([sheet.cell(row = i , column=16).value for i in range(2,301) ])
x_11 =np.array([sheet.cell(row = i , column=17).value for i in range(2,301) ])
x_12 =np.array([sheet.cell(row = i , column=18).value for i in range(2,301) ])


print(x_1)








#####matrice d echantionnage



def D_s(i):
    vect = np.array([1 for i in range(299)])
    I = np.diag(vect)
    for j in range(i,299):
        I[j,j] = 0
    return I    


print(D_s(2))
#######echantionnage des signaux 
import  matplotlib.pyplot as plt

U_f  = v
u_t = v.T
transffourier = u_t.dot(x_1)


interpolation  = lambda i: U_f@D_s(i)@transffourier

error  = lambda j: np.linalg.norm(x_1 - interpolation(j))/np.linalg.norm(x_1)






e = [error(i)*100 for i in range(1,299)]


F = np.array([i for i in range(1,299)])
print(e)

plt.plot(F, e)
plt.xlabel("nombre de coefficent de fourier")
plt.ylabel("erreur moyen quadratique")
plt.show()




