from django.urls import path,include
from . import views

urlpatterns = [

    path('',views.vishnu,name='vishnu'),
    path('entry_page',views.entry_page,name='entry_page'),
    path('insert_page', views.insert_page, name='insert_page'),
    path('entry_page1', views.entry_page1, name='entry_page1'),
    

]