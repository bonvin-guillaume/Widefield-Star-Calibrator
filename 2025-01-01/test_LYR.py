from mapper_LYR_20250101_084000 import az_el_to_pixel_default
import matplotlib.pyplot as plt

az_polaris = 1.042972
el_polaris = 77.56172
x_polaris, y_polaris = az_el_to_pixel_default(az_polaris, el_polaris)

az_jupiter = 355.717639
el_jupiter = 9.966111
x_jupiter, y_jupiter = az_el_to_pixel_default(az_jupiter, el_jupiter)

az_mars = 305.929778
el_mars = 16.914889
x_mars, y_mars = az_el_to_pixel_default(az_mars, el_mars)

az_vega = 141.278694
el_vega = 48.490167
x_vega, y_vega = az_el_to_pixel_default(az_vega, el_vega)

az_capella = 349.635861
el_capella = 34.400750
x_capella, y_capella = az_el_to_pixel_default(az_capella, el_capella)

az_deneb = 104.575778
el_deneb = 49.588278
x_deneb, y_deneb = az_el_to_pixel_default(az_deneb, el_deneb)

az_altair = 127.213722
el_altair = 16.290028
x_altair, y_altair = az_el_to_pixel_default(az_altair, el_altair)



img = plt.imread("2025-01-01/LYR-Sony-20250101_084000.jpg")
plt.figure(figsize=(9, 9))
plt.imshow(img)
plt.scatter([x_polaris], [y_polaris], s=100, facecolors="none", edgecolors="lime", linewidths=2, label="Polaris")
plt.scatter([x_jupiter], [y_jupiter], s=100, facecolors="none", edgecolors="yellow", linewidths=2, label="Jupiter")
plt.scatter([x_mars], [y_mars], s=100, facecolors="none", edgecolors="red", linewidths=2, label="Mars")
plt.scatter([x_vega], [y_vega], s=100, facecolors="none", edgecolors="cyan", linewidths=2, label="Vega")
plt.scatter([x_capella], [y_capella], s=100, facecolors="none", edgecolors="orange", linewidths=2, label="Capella")
plt.scatter([x_deneb], [y_deneb], s=100, facecolors="none", edgecolors="magenta", linewidths=2, label="Deneb")
plt.scatter([x_altair], [y_altair], s=100, facecolors="none", edgecolors="deepskyblue", linewidths=2, label="Altair")
plt.title("Sanity check: LYR 20250101_084000")
plt.legend()
plt.savefig("2025-01-01/LYR_20250101_084000_sanity_check.png")
plt.show()