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
    class Meta:
        model = RegistroAcademico
        fields = ['estudiante', 'periodo', 'promedio_parcial', 'porcentaje_inasistencias']