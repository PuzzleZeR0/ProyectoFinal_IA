from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_estudiantes, name='lista_estudiantes'),
    path('dashboard/', views.dashboard_redirect, name='dashboard_redirect'),
    path('registro/', views.registro_publico, name='registro_publico'),
    path('estudiante/nuevo/', views.registrar_estudiante, name='registrar_estudiante'),
    path('registro/nuevo/', views.registrar_academico, name='registrar_academico'),
    path('registro/editar/<int:id>/', views.editar_academico, name='editar_academico'),
    path('registro/eliminar/<int:id>/', views.eliminar_academico, name='eliminar_academico'),
    path('estudiante/<str:matricula>/', views.historial_estudiante, name='historial_estudiante'),
    path('estudiante/eliminar/<str:matricula>/', views.eliminar_estudiante, name='eliminar_estudiante'),
]