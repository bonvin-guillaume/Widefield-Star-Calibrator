from mapper_LYR_20211215_090202 import az_el_to_pixel_default
import matplotlib.pyplot as plt

az_polaris = 0.545333
el_polaris = 77.517417
x_polaris, y_polaris = az_el_to_pixel_default(az_polaris, el_polaris)

az_jupiter = 88.574722
el_jupiter = -13.880361
x_jupiter, y_jupiter = az_el_to_pixel_default(az_jupiter, el_jupiter)

az_mars = 176.711861
el_mars = -8.559500
x_mars, y_mars = az_el_to_pixel_default(az_mars, el_mars)

az_vega = 128.225444
el_vega = 46.817833
x_vega, y_vega = az_el_to_pixel_default(az_vega, el_vega)

az_capella = 340.002056
el_capella = 35.010583
x_capella, y_capella = az_el_to_pixel_default(az_capella, el_capella)

az_deneb = 92.939500
el_deneb = 47.252333
x_deneb, y_deneb = az_el_to_pixel_default(az_deneb, el_deneb)

az_altair = 115.656806
el_altair = 14.276889
x_altair, y_altair = az_el_to_pixel_default(az_altair, el_altair)

az_arcturus = 203.727944
el_arcturus = 30.011528
x_arcturus, y_arcturus = az_el_to_pixel_default(az_arcturus, el_arcturus)



img = plt.imread("2021-12-15/LYR-Sony-151221_090202.jpg")
plt.figure(figsize=(9, 9))
plt.imshow(img)
plt.scatter([x_polaris], [y_polaris], s=100, facecolors="none", edgecolors="lime", linewidths=2, label="Polaris")
# plt.scatter([x_jupiter], [y_jupiter], s=100, facecolors="none", edgecolors="yellow", linewidths=2, label="Jupiter")
# plt.scatter([x_mars], [y_mars], s=100, facecolors="none", edgecolors="red", linewidths=2, label="Mars")
plt.scatter([x_vega], [y_vega], s=100, facecolors="none", edgecolors="cyan", linewidths=2, label="Vega")
plt.scatter([x_capella], [y_capella], s=100, facecolors="none", edgecolors="orange", linewidths=2, label="Capella")
plt.scatter([x_deneb], [y_deneb], s=100, facecolors="none", edgecolors="magenta", linewidths=2, label="Deneb")
plt.scatter([x_altair], [y_altair], s=100, facecolors="none", edgecolors="deepskyblue", linewidths=2, label="Altair")
plt.scatter([x_arcturus], [y_arcturus], s=100, facecolors="none", edgecolors="gold", linewidths=2, label="Arcturus")
plt.title("Sanity check: LYR 20211215_090202")
plt.legend()
plt.savefig("2021-12-15/LYR_20211215_090202_sanity_check.png")
plt.show()