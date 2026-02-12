from django.urls import path
from . import views

urlpatterns = [
    path('', views.all_lists, name='all_lists'),
    path('<int:list_id>/', views.edit_list, name='edit_list'),
    path('<int:list_id>/add/', views.add_task, name='add_task'),
    path('<int:list_id>/delete/', views.delete_list, name='delete_list'),


]
