import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np


# data = pd.read_csv('nilai_siswa.csv', sep=';')

# data.info()

# print(data['Nilai'].median())
# print(data['Nilai'].mean())
# print(data['Nilai'].mode() [0])


# print('\n')

# print("list data:")
# print(data.columns.tolist)


# print('\n')
# nilai_under = data[data['Nilai'] < 70]
# print("Nilai dibawah 70:")
# print(nilai_under)

# print('\n')

# print("Nilai per Mata-pelajaran:")
# list_mapel = data['Matpel']
# print("Daftar Mata Pelajaran:", set(list_mapel))
# mapel = input("Masukkan mata pelajaran yang ingin ditampilkan nilainya: ")
# map = data[data['Matpel'] == mapel]
# print(map)





# print('\n')
# nilai_above = data[data['Nilai'] >= 70]
# print("NIlai diatas atau sama dengan 70:")
# print(nilai_above)


# print('\n')
# print("Nilai maksimum dan minimum:")
# print(data.groupby('Matpel')['Nilai'].agg(['max', 'min']))





# print('\n')
# print("Statistik Deskriptif Nilai Siswa:")
# print(data['Nilai'].describe())



# rata = data.groupby('Matpel')['Nilai'].mean()
# rata.plot(kind='bar', title='Rata-rata Nilai per Mata Pelajaran', color='skyblue')
# plt.xlabel('Mata Pelajaran')
# plt.ylabel('Rata-rata Nilai')
# plt.show()

# sns.boxplot(x='Matpel', y='Nilai', data=data)
# plt.title('Boxplot Nilai per Mata Pelajaran')
# plt.show()


# print('matpel dan rata-rata nilai:')
# print(data.groupby('Matpel')['Nilai'].mean())


# print('matpel dan rata-rata nilai:')
# print(data.groupby('Matpel')['Nilai'].sum())


print(type(np.array([1,2,3])))
print(type(10.0))
print("python"[2])
for i in range(3):
    print(i)
    set = {1,1,2,2,3}
    print(set)
