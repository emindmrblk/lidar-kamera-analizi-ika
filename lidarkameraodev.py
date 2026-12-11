import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = (pd.read_csv("tarama.csv"))


xgecmis = []
ygecmis = []

enKucukMesafe = None
enKucukAci = None

for aci, mesafe in zip(data["angle_deg"], data["range_m"]):

    if mesafe < 9.8:
        radyan = np.radians(aci)
        x = mesafe * np.cos(radyan)
        y = mesafe * np.sin(radyan)

        xgecmis.append(x)
        ygecmis.append(y)

    if enKucukMesafe is None or enKucukMesafe > mesafe:
        enKucukMesafe = mesafe
        enKucukAci = aci


print(f"En yakın engel: {enKucukMesafe} m, Açı: {enKucukAci}°")
#seviye 2

on = [] # 30 330
enbuyukon = None
enbuyukonaci = None

sol = [] # 30 150
enbuyuksol = None
enbuyuksolaci = None


sag = [] # 210 330
enbuyuksag = None
enbuyuksagaci = None



for aci, mesafe in zip(data["angle_deg"], data["range_m"]):

    if mesafe < 9.8:
        radyan = np.radians(aci)
        x = mesafe * np.cos(radyan)
        y = mesafe * np.sin(radyan)

        if aci <= 30 or aci >= 330:
            on.append(mesafe)

        elif aci > 30 and aci <= 150:
            sol.append(mesafe)

        elif aci >= 210 and aci < 330:
            sag.append(mesafe)


enKUCUKON = 10
for i in on:
    if enKUCUKON > i:
        enKUCUKON = i


enKUCUKSAG = 10
for i in sag:
    if enKUCUKSAG > i:
        enKUCUKSAG = i

enKUCUKSOL = 10
for i in sol:
    if enKUCUKSOL > i:
        enKUCUKSOL = i

if enKUCUKON > 2:
    print("ileri")

else:
    if enKUCUKSAG < 2 and enKUCUKSOL < 2:
        print("dur")
    elif enKUCUKSOL >= enKUCUKSAG:
        print("sola don")
    elif enKUCUKSAG > enKUCUKSOL:
        print("saga don")

r = 10
acilar = [30,150,210,330]

liste_x = []
liste_y = []

for i in acilar:
    nokta_x = r* np.cos(np.radians(i))
    nokta_y = r* np.sin(np.radians(i))

    liste_x.append(nokta_x)
    liste_y.append(nokta_y)


#seviye 3

oncekiMesafe = None

for aci, mesafe in zip( data["angle_deg"], data["range_m"]):
    if oncekiMesafe is None or np.abs(mesafe-oncekiMesafe) < 0.3:
        oncekiMesafe = mesafe





plt.plot(liste_x,liste_y, linestyle = "--", color = "gray", label = "sektör sınırı")

plt.scatter(xgecmis,ygecmis,color = "royalblue", label = "noktalar")
plt.scatter(0,0, color = "red", marker= "^", s = 120, label = "araç")

plt.axhline(0, color = "gray", linewidth = 1)
plt.axvline(0, color = "gray", linewidth = 1)

plt.xlabel("X: İleri(m)")
plt.ylabel("Y: Sol(m)")

plt.axis("equal")
plt.legend()
plt.grid(True)
plt.savefig("grafik.png")
plt.show()



#seviye 2



