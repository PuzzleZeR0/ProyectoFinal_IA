from django import forms
from django.contrib.auth.models import User
from .models import Estudiante, RegistroAcademico

class EstudianteForm(forms.ModelForm):
    username = forms.CharField(max_length=150, required=True, label="Nombre de usuario")
    email = forms.EmailField(required=True, label="Correo electrónico")
    password = forms.CharField(widget=forms.PasswordInput, required=True, label="Contraseña")
    first_name = forms.CharField(max_length=30, required=True, label="Nombre(s)")
    last_name = forms.CharField(max_length=30, required=True, label="Apellidos")

    class Meta:
        model = Estudiante
        fields = ['matricula', 'carrera']

    def save(self, commit=True):
        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            email=self.cleaned_data['email'],
            password=self.cleaned_data['password'],
            first_name=self.cleaned_data['first_name'],
            last_name=self.cleaned_data['last_name']
        )
        estudiante = super().save(commit=False)
        estudiante.usuario = user
        if commit:
            estudiante.save()
        return estudiante

class RegistroAcademicoForm(forms.ModelForm):
    PERIODOS_CHOICES = [
        ('2024-1', '2024-1 (Ene-Jun)'),
        ('2024-2', '2024-2 (Ago-Dic)'),
        ('2025-1', '2025-1 (Ene-Jun)'),
        ('2025-2', '2025-2 (Ago-Dic)'),
        ('2026-1', '2026-1 (Ene-Jun)'),
        ('2026-2', '2026-2 (Ago-Dic)'),
    ]
    
    periodo = forms.ChoiceField(choices=PERIODOS_CHOICES, label="Periodo")

    class Meta:
        model = RegistroAcademico
        fields = ['estudiante', 'periodo', 'promedio_parcial', 'porcentaje_inasistencias']