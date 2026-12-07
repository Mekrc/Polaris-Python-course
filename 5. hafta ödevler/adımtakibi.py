import numpy as np
import pandas as pd 

array = np.array([8000, 12000, 6500, 10000, 15000, 4000, 9000])

print(f"toplam adım sayısı: {sum(array)}")
print(f"ortalama adım sayısı {np.mean(array)}")

gün = ['Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi', 'Pazar']

data = {
    "günler": gün,
    "adım sayısı": array
}

df = pd.DataFrame(data)
print(df)