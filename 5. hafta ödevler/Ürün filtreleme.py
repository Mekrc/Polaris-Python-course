import pandas as pd 

data = {
    "ürünler": ["elam", "armut", "muz","çilek", "karpuz","kavun"],
    "fiyatlar": [15,20,50,30,100,95],
    "stok": [20,10,30,60,4,10]
}

df = pd.DataFrame(data)

print(df)

print(f"fiyatı 40 tlden fazla olanlar: \n {df[df['fiyatlar']>40]}")
