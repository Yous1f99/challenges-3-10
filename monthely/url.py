from django.urls import path

from . import views

urlpatterns = [
    
    path("<int:ali>", views.kisa_number),
    path("<str:ali>", views.kisa)

]
