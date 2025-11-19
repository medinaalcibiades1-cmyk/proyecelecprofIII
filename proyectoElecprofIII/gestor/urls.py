from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    # PROYECTOS
    path('proyectos/', views.lista_proyectos, name='lista_proyectos'),
    path('proyectos/crear/', views.crear_proyecto, name='crear_proyecto'),
    path('proyectos/editar/<int:id>/', views.editar_proyecto, name='editar_proyecto'),
    path('proyectos/eliminar/<int:id>/', views.eliminar_proyecto, name='eliminar_proyecto'),

    # TAREAS
    path('tareas/', views.lista_tareas, name='lista_tareas'),
    path('tareas/crear/', views.crear_tarea, name='crear_tarea'),
    path('tareas/editar/<int:id>/', views.editar_tarea, name='editar_tarea'),
    path('tareas/eliminar/<int:id>/', views.eliminar_tarea, name='eliminar_tarea'),

    # ESTADOS
    path('estados/', views.lista_estados, name='lista_estados'),
    path('estados/crear/', views.crear_estado, name='crear_estado'),
    path('estados/editar/<int:id>/', views.editar_estado, name='editar_estado'),
    path('estados/eliminar/<int:id>/', views.eliminar_estado, name='eliminar_estado'),

    # ETIQUETAS
    path('etiquetas/', views.lista_etiquetas, name='lista_etiquetas'),
    path('etiquetas/crear/', views.crear_etiqueta, name='crear_etiqueta'),
    path('etiquetas/editar/<int:id>/', views.editar_etiqueta, name='editar_etiqueta'),
    path('etiquetas/eliminar/<int:id>/', views.eliminar_etiqueta, name='eliminar_etiqueta'),
]
