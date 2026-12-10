import numpy as np
import matplotlib.pyplot as plt
from skimage import io

img = io.imread('head.png')

bit_num = 3
bin_string = '1'*bit_num + '0'*(8 - bit_num)
quant_mask = int(bin_string, 2)
print(f'Decimalni broj za kvantizacionu masku: {quant_mask}')

Q = img & quant_mask
Q = np.round(Q/quant_mask*255).astype('uint8')

print(f'Unikatne vrednosti u okviru kvantizovane slike: {np.unique(Q)}')

plt.figure(figsize=(10, 5))
plt.subplot(1,2,1)
plt.imshow(img, cmap='gray')
plt.title('Originalna slika')

plt.subplot(1,2,2)
plt.imshow(Q, cmap='gray')
plt.title('Kvantizovana slika')
plt.show()