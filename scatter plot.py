import pandas as pd
import seaborn as sb
from matplotlib import pyplot as plt
df = sb.load_dataset('iris')
sb.joinplot(x= 'pelat_length', y = 'petal_width', data = df)
plt.show()