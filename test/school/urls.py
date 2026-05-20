from django.urls import path 
from . import views

urlpatterns = [
    path("",views.show,name="sch"),
    path("/get_data/<int:id>/",views.get_single_student , name='get_single'),
    path("search/", views.Search, name="search"),
    ]
