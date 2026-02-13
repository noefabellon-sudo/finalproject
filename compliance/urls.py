from django.urls import path
from . import views

urlpatterns = [
    path('', views.compliance_list, name='compliance_list'),
    path('create/', views.compliance_create, name='compliance_create'),
    path('<int:pk>/update/', views.compliance_update, name='compliance_update'),
    path('<int:pk>/delete/', views.compliance_delete, name='compliance_delete'),
]
