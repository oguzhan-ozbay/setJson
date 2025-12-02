import json
import time
# bu program iki küme işlemleri için fonksiyonsuz bir şekilde tasarlandı.
with open ('Kume.json','r',encoding=('utf-8')) as x:
        data=json.load(x)
        liste1=data['liste1']
        liste2=data['liste2']
        kume1=set(liste1)
        kume2=set(liste2)
birleşim_başlangıç=time.time()
birleşim=kume1.union(kume2)
birleşim_bitiş=time.time()
kesişim_başlangıç=time.time()
kesişim=kume1.intersection(kume2)
kesişim_bitiş=time.time()
fark1_başlangıç=time.time()
fark1=kume1.difference(kume2)
fark1_bitiş=time.time()
fark2_başlangıç=time.time()
fark2=kume2.difference(kume1)
fark2_bitiş=time.time()

with open ('KumeSonuc.json','w',encoding=('utf-8')) as a:
    a.write(f'Küme 1: {kume1}\n')
    a.write(f'Küme 2: {kume2}\n\n')
    a.write(f'Kümelerin Birleşimi: {birleşim}\n')
    a.write(f'Küme 1 ve Küme 2 Birleşim Süresi: {birleşim_bitiş - birleşim_başlangıç} saniye\n\n')
    a.write(f'Kümelerin Kesişimi: {kesişim}\n')
    a.write(f'Küme 1 ve Küme 2 Kesişim Süresi: {kesişim_bitiş - kesişim_başlangıç} saniye\n\n')
    a.write(f'Küme 1\'in Küme 2\'den Farkı: {fark1}\n')
    a.write(f'Küme 1 ve Küme 2 Fark Süresi: {fark1_bitiş - fark1_başlangıç} saniye\n\n')
    a.write(f'Küme 2\'nin Küme 1\'den Farkı: {fark2}\n')
    a.write(f'Küme 2 ve Küme 1 Fark Süresi: {fark2_bitiş - fark2_başlangıç} saniye\n')



