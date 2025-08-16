from configapp.models import Viloyatlar, Tumanlar,Qishloqlar
from django.db.models import Count,Max
# 1 chi savol
# def run():
    # viloyatlar = [
    #     ("Toshkent", 3000000, "Zokirjon"),
    #     ("Samarqand", 4500000, "Erkinjon"),
    #     ("Buxoro", 2000000, "Xayrullo"),
    #     ("Fargona", 3500000, "Jamshid"),
    # ]

    # for v in viloyatlar:
    #     Viloyatlar.objects.create(
    #         title=v[0],
    #         aholisi=v[1],
    #         hokim=v[2]
    # )

    # viloyat = Viloyatlar.objects.get(title="Buxoro") 

    # tumanlar = [
    #     ("Buxoro Tuman", "", 700000),
    #     ("Gishdivon", "Javoxir", 600000),
    #     ("Beshkul", "Anvar", 500000),
    # ]

    # for t in tumanlar:
    #     Tumanlar.objects.create(
    #         title=t[0],
    #         hokim=t[1],
    #         aholisi=t[2],
    #         viloyat=viloyat
    #     )
    # tuman = Tumanlar.objects.get(title="Gishdivon")

    # qishloqlar = [
    #     ("olma", "Buxoro shahar  gishdivon tuman ano qishloq", 5000, 7),
    #     ("banan", "Buxoro shahar gishdivon tuman banan qishloq", 6000, 6)
    # ]

    # for q in qishloqlar:
    #     Qishloqlar.objects.create(
    #         title=q[0],
    #         manzil=q[1],
    #         aholisi=q[2],
    #         mahallalar_soni=q[3],
    #         tuman=tuman
    #     )    

# 2 - savol

# def run():
#     viloyat = Viloyatlar.objects.annotate(tuman = Count('tumanlar'))
#     for item in viloyat:
#         print(f"Viloyat: {item.title} --> Tumanlar soni: {item.tuman}")

# 3 - savol

# def run():
#     viloyat = Viloyatlar.objects.annotate(tuman_qishloq = Count('tumanlar__qishloqlar'))
#     for item in viloyat:
#         print(f"Viloyatlar:{item.title} --> Qishloqlar:{item.tuman_qishloq}")


# 4 - savol

# def run():
#     viloyatlar = Viloyatlar.objects.filter(tumanlar__qishloqlar__mahallalar_soni__gte = 5).annotate(qishloq=Count('tumanlar__qishloqlar'))
#     for item in viloyatlar:
#         print(f"Viloyatlar: {item.title} --> Qishloqlar 5 tadan kop mahallaga ega: {item.qishloq}")


# 5 - savol
# def run():
    # viloyatlar = Viloyatlar.objects.filter(tumanlar__aholisi__gt = 1000).annotate(qishloq = Count('tumanlar__qishloqlar'))
    # for item in viloyatlar:
    #     print(f"Viloyatlar: {item.title} --> Qishloqlar soni: {item.qishloq}")


# 6 - savol
# def run():
#     qishloqlar = Qishloqlar.objects.filter(aholisi__gte = 5000)
#     for item in qishloqlar:
#         print(f"Qishloqlar: {item.title}")

# 7 - savol
# def run():
#     viloyatlar = Viloyatlar.objects.annotate(qishloq = Max('tumanlar__qishloqlar__aholisi')).values('title','qishloq')
#     for item in viloyatlar:
#         print(f"{item['title']} --> Aholisi eng kop qishloq: {item['qishloq']}")


















