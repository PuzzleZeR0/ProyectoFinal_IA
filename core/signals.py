from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from .models import RegistroAcademico

@receiver(post_save, sender=RegistroAcademico)
def notificar_alerta_roja(sender, instance, created, **kwargs):
    if instance.alerta_actual == 'ROJA':
        asunto = '⚠️ AVISO URGENTE: Intervención Académica Requerida'
        mensaje = f"""
        Hola {instance.estudiante.usuario.first_name},
        
        Hemos detectado niveles críticos en tu rendimiento y/o asistencia (Promedio: {instance.promedio_parcial}, Inasistencias: {instance.porcentaje_inasistencias}%).
        Por favor, preséntate a una entrevista exploratoria inmediatamente.
        """
        destinatario = [instance.estudiante.usuario.email]
        
        send_mail(asunto, mensaje, 'admin@institucion.edu', destinatario, fail_silently=False)