from django.urls import path
from . import views

urlpatterns = [
    path('home/',views.Add_data, name="abcd"),
    path('',views.Show_data),

]
