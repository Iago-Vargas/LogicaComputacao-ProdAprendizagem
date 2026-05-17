from django.urls import path

from . import views

app_name = "triagem"

urlpatterns = [
    path("", views.index, name="index"),
]
