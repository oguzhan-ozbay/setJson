import json
import time
# bu program iki küme işlemleri için fonksiyonlu bir şekilde tasarlandı.
def dosya_al():
    with open ('Kume.json','r',encoding=('utf-8')) as x:
        data=json.load(x)
        liste1=data['liste1']
        liste2=data['liste2']
        kume1=set(liste1)
        kume2=set(liste2)
        return kume1, kume2
def küme_birleşim(kume1, kume2):
    birleşim_başlangıç=time.time()
    birleşim=kume1.union(kume2)
    birleşim_bitiş=time.time()
    birleşim_süre=birleşim_bitiş - birleşim_başlangıç
    return birleşim, birleşim_süre
def küme_kesişim(kume1, kume2):
    kesişim_başlangıç=time.time()
    kesişim=kume1.intersection(kume2)
    kesişim_bitiş=time.time()
    kesişim_süre=kesişim_bitiş - kesişim_başlangıç
    return kesişim, kesişim_süre
def küme_fark(kume1, kume2):
    fark1_başlangıç=time.time()
    fark1=kume1.difference(kume2)
    fark1_bitiş=time.time()
    fark1_süre=fark1_bitiş - fark1_başlangıç
    return fark1, fark1_süre

def küme_fark_ters(kume1, kume2):
    fark2_başlangıç=time.time()
    fark2=kume2.difference(kume1)
    fark2_bitiş=time.time()
    fark2_süre=fark2_bitiş - fark2_başlangıç
    return fark2, fark2_süre

kume1, kume2 = dosya_al()
birlesim, birlesim_sure = küme_birleşim(kume1, kume2)
kesisim, kesisim_sure = küme_kesişim(kume1, kume2)
fark1, fark1_sure = küme_fark(kume1, kume2)
fark2, fark2_sure = küme_fark_ters(kume1, kume2)
with open ('KumeSonuc.json','w',encoding=('utf-8')) as a:
    a.write(f'Küme 1: {kume1}\n')
    a.write(f'Küme 2: {kume2}\n\n')
    a.write(f'Kümelerin Birleşimi: {birlesim}\n')
    a.write(f'Küme 1 ve Küme 2 Birleşim Süresi: {birlesim_sure} saniye\n\n')
    a.write(f'Kümelerin Kesişimi: {kesisim}\n')
    a.write(f'Küme 1 ve Küme 2 Kesişim Süresi: {kesisim_sure} saniye\n\n')
    a.write(f'Küme 1\'in Küme 2\'den Farkı: {fark1} \n')
    a.write(f'Küme 1 ve Küme 2 Fark Süresi: {fark1_sure}saniye\n\n')
    a.write(f'Küme 2\'nin Küme 1\'den Farkı: {fark2}\n')
    a.write(f'Küme 2 ve Küme 1 Fark Süresi: {fark2_sure} saniye\n')



