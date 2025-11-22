from django.urls import path
from .import views
from django.conf.urls.static import static
from django.conf import settings


urlpatterns=[
    path('',views.index,name='Home'),
    path('sell/',views.sell,name='sell'),
    path('buy/',views.buy,name='buy'),
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)