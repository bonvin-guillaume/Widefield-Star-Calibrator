from mapper_NYA_20211215_090201 import az_el_to_pixel_default
import matplotlib.pyplot as plt

az_polaris = 0.355611
el_polaris = 78.282889
x_polaris, y_polaris = az_el_to_pixel_default(az_polaris, el_polaris)

az_vega = 124.323278
el_vega = 45.700083
x_vega, y_vega = az_el_to_pixel_default(az_vega, el_vega)

az_capella = 336.295583
el_capella = 36.031972
x_capella, y_capella = az_el_to_pixel_default(az_capella, el_capella)

az_deneb = 89.696778
el_deneb = 46.414500
x_deneb, y_deneb = az_el_to_pixel_default(az_deneb, el_deneb)

az_altair = 111.704083
el_altair = 13.215806
x_altair, y_altair = az_el_to_pixel_default(az_altair, el_altair)

az_arcturus = 199.084250
el_arcturus = 29.592611
x_arcturus, y_arcturus = az_el_to_pixel_default(az_arcturus, el_arcturus)


img = plt.imread("2021-12-15/C004_20211215_090201.png")
plt.figure(figsize=(9, 9))
plt.imshow(img, cmap='gray')
plt.scatter([x_polaris], [y_polaris], s=100, facecolors="none", edgecolors="lime", linewidths=2, label="Polaris")
plt.scatter([x_vega], [y_vega], s=100, facecolors="none", edgecolors="cyan", linewidths=2, label="Vega")
plt.scatter([x_capella], [y_capella], s=100, facecolors="none", edgecolors="orange", linewidths=2, label="Capella")
plt.scatter([x_deneb], [y_deneb], s=100, facecolors="none", edgecolors="magenta", linewidths=2, label="Deneb")
plt.scatter([x_altair], [y_altair], s=100, facecolors="none", edgecolors="deepskyblue", linewidths=2, label="Altair")
plt.scatter([x_arcturus], [y_arcturus], s=100, facecolors="none", edgecolors="gold", linewidths=2, label="Arcturus")
plt.title("Sanity check: NYA 20211215_090201")
plt.legend()
plt.savefig("2021-12-15/NYA_20211215_090201_sanity_check.png")
plt.show()