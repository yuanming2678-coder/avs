from django.urls import path
from . import views

urlpatterns = [
	path('dashboard/', views.gen_dashboard, name='gen_dashboard'),
	path('save/', views.save_waive, name='save_waive'),
	path('<str:vector_name>/', views.gen_report, name = 'gen_report'),
]
