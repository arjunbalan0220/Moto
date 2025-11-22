from django.urls import path
from .import views

urlpatterns=[
    path('',views.index,name='Home'),
    path('gear/',views.gear,name='gear'),
    path('gearless/',views.gearless,name='gearless'),
    path('compname/',views.compname,name='compname'),
    path('electric/',views.electric,name='electric'),
    path('prizerange/',views.prizerange,name='prizerange'),
    path('cnview/',views.cnview,name='cnview'),
    path('royal/',views.royal,name='royal'),
    path('hero/',views.hero,name='hero'),
    path('honda/',views.honda,name='honda'),
    path('tvs/',views.tvs,name='tvs'),
    path('ola/',views.ola,name='ola'),
    path('yamaha/',views.yamaha,name='yamaha'),
    path('prange1/',views.prange1,name='prange1'),
    path('prange2/',views.prange2,name='prange2'),
    path('prange3/',views.prange3,name='prange3'),
    path('prange4/',views.prange4,name='prange4'),
    path('compare/',views.compare,name='compare'),
    path('comparebikes/',views.comparebikes,name='comparebikes'),
    path('viewbike/',views.viewbike,name='viewbike'),
    
]
