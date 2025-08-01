from django.urls import path

from . import views

urlpatterns = [
    path("<ali>", views.kisa)
]
