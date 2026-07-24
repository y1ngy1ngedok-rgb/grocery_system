from django.urls import path

from . import views

app_name = 'finance'

urlpatterns = [
    path('report/', views.report_view, name='report'),
    path('report/export/', views.report_export_csv, name='report_export'),
    path('expenses/', views.expense_list, name='expense_list'),
    path('expenses/add/', views.expense_create, name='expense_create'),
    path('expenses/<int:pk>/delete/', views.expense_delete, name='expense_delete'),
]
