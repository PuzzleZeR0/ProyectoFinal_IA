from django.db import models
from django.contrib.auth.models import User

class Estudiante(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    matricula = models.CharField(max_length=20, unique=True)
    carrera = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.usuario.get_full_name()} - {self.matricula}"

class RegistroAcademico(models.Model):
    NIVELES_ALERTA = [
        ('VERDE', 'Comportamiento Estable'),
        ('AMARILLA', 'Riesgo Moderado'),
        ('ROJA', 'Riesgo Crítico'),
    ]

    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE, related_name='registros')
    periodo = models.CharField(max_length=10)
    promedio_parcial = models.DecimalField(max_digits=4, decimal_places=2)
    porcentaje_inasistencias = models.DecimalField(max_digits=5, decimal_places=2)
    alerta_actual = models.CharField(max_length=10, choices=NIVELES_ALERTA, default='VERDE')
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def evaluar_riesgo(self):
        # Lógica heurística basada en umbrales
        if self.promedio_parcial < 6.0 and self.porcentaje_inasistencias > 20.0:
            self.alerta_actual = 'ROJA'
        elif self.promedio_parcial < 7.0 or self.porcentaje_inasistencias > 10.0:
            self.alerta_actual = 'AMARILLA'
        else:
            self.alerta_actual = 'VERDE'

    def save(self, *args, **kwargs):
        enviar_correo = False
        if not self.pk:
            enviar_correo = True
        else:
            old = RegistroAcademico.objects.get(pk=self.pk)
            if old.alerta_actual != 'ROJA':
                enviar_correo = True
                
        self.evaluar_riesgo()
        super().save(*args, **kwargs)
        
        if enviar_correo and self.alerta_actual == 'ROJA' and self.estudiante.usuario.email:
            from django.core.mail import send_mail
            send_mail(
                'Alerta de Riesgo Académico Crítico',
                f'Hola {self.estudiante.usuario.first_name},\n\nTu registro académico del periodo {self.periodo} indica un Riesgo Crítico por una combinación de bajas calificaciones y ausentismo.\nPor favor contacta a tu tutor inmediatamente para una intervención académica y/o psicológica.',
                None, # Toma el DEFAULT_FROM_EMAIL o EMAIL_HOST_USER
                [self.estudiante.usuario.email],
                fail_silently=True,
            )

    def __str__(self):
        return f"Registro {self.periodo} - {self.estudiante.matricula} - {self.alerta_actual}"