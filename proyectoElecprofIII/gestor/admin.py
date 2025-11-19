from django.contrib import admin
from .models import Proyecto, Tarea, Estado, Etiqueta

@admin.register(Proyecto)
class ProyectoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'fecha_creacion')
    search_fields = ('nombre',)

@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = ('id', 'titulo', 'proyecto', 'estado')
    search_fields = ('titulo',)
    list_filter = ('estado', 'proyecto')

@admin.register(Estado)
class EstadoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre')

@admin.register(Etiqueta)
class EtiquetaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre')




#Username (leave blank to use 'medin'): medina
#Email address: medina@gmail.com
#medinajimenez