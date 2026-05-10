from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.exceptions import PermissionDenied
from .models import Estudiante, RegistroAcademico
from .forms import EstudianteForm, RegistroAcademicoForm

@login_required
def dashboard_redirect(request):
    if request.user.is_staff:
        return redirect('lista_estudiantes')
    else:
        try:
            estudiante = request.user.estudiante
            return redirect('historial_estudiante', matricula=estudiante.matricula)
        except Estudiante.DoesNotExist:
            return redirect('login')

def is_staff(user):
    return user.is_staff

def is_superuser(user):
    return user.is_superuser

@login_required
@user_passes_test(is_staff)
def registrar_estudiante(request):
    if request.method == 'POST':
        form = EstudianteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_estudiantes')
    else:
        form = EstudianteForm()
    return render(request, 'core/registrar_estudiante.html', {'form': form})

def registro_publico(request):
    if request.method == 'POST':
        form = EstudianteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = EstudianteForm()
    return render(request, 'core/registrar_estudiante.html', {'form': form})

@login_required
@user_passes_test(is_staff)
def registrar_academico(request):
    if request.method == 'POST':
        form = RegistroAcademicoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_estudiantes')
    else:
        form = RegistroAcademicoForm()
    return render(request, 'core/registrar_academico.html', {'form': form})

@login_required
@user_passes_test(is_staff)
def editar_academico(request, id):
    registro = get_object_or_404(RegistroAcademico, id=id)
    if request.method == 'POST':
        form = RegistroAcademicoForm(request.POST, instance=registro)
        if form.is_valid():
            form.save()
            return redirect('historial_estudiante', matricula=registro.estudiante.matricula)
    else:
        form = RegistroAcademicoForm(instance=registro)
    return render(request, 'core/registrar_academico.html', {'form': form, 'editando': True})

@login_required
@user_passes_test(is_superuser)
def eliminar_academico(request, id):
    if request.method == 'POST':
        registro = get_object_or_404(RegistroAcademico, id=id)
        matricula = registro.estudiante.matricula
        registro.delete()
        return redirect('historial_estudiante', matricula=matricula)
    return redirect('lista_estudiantes')

@login_required
@user_passes_test(is_staff)
def lista_estudiantes(request):
    estudiantes = Estudiante.objects.all()
    return render(request, 'core/lista_estudiantes.html', {'estudiantes': estudiantes})

@login_required
@user_passes_test(is_superuser)
def eliminar_estudiante(request, matricula):
    if request.method == 'POST':
        estudiante = get_object_or_404(Estudiante, matricula=matricula)
        usuario = estudiante.usuario
        estudiante.delete()
        usuario.delete()
    return redirect('lista_estudiantes')

@login_required
def historial_estudiante(request, matricula):
    estudiante = get_object_or_404(Estudiante, matricula=matricula)
    
    if not request.user.is_staff and request.user != estudiante.usuario:
        raise PermissionDenied("No tienes permiso para ver este historial.")
        
    registros = estudiante.registros.all().order_by('-fecha_registro')
    return render(request, 'core/historial_estudiante.html', {'estudiante': estudiante, 'registros': registros})