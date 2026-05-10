from django.contrib import admin
from .models import Estudiante, RegistroAcademico

@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ('matricula', 'obtener_nombre', 'carrera')
    search_fields = ('matricula', 'usuario__first_name', 'usuario__last_name')

    def obtener_nombre(self, obj):
        return obj.usuario.get_full_name()

@admin.register(RegistroAcademico)
class RegistroAcademicoAdmin(admin.ModelAdmin):
    list_display = ('estudiante', 'periodo', 'promedio_parcial', 'porcentaje_inasistencias', 'alerta_actual')
    list_filter = ('alerta_actual', 'periodo')
    readonly_fields = ('alerta_actual',)