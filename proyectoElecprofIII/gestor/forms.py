from django import forms
from .models import Proyecto, Tarea, Estado, Etiqueta

class ProyectoForm(forms.ModelForm):
    class Meta:
        model = Proyecto
        fields = '__all__'

class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = '__all__'

class EstadoForm(forms.ModelForm):
    class Meta:
        model = Estado
        fields = '__all__'

class EtiquetaForm(forms.ModelForm):
    class Meta:
        model = Etiqueta
        fields = '__all__'
