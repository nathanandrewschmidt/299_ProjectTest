from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('clock-in/<int:project_id>/', views.clock_in, name='clock_in'),
    path('clock-out/<int:entry_id>/', views.clock_out, name='clock_out'),

    path('export/', views.export_timesheets, name='export_timesheets'),
]