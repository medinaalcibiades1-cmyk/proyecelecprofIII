from django.shortcuts import render, redirect, get_object_or_404
from .models import Proyecto, Tarea, Estado, Etiqueta
from .forms import ProyectoForm, TareaForm, EstadoForm, EtiquetaForm

# -----------------------------
# Dashboard
# -----------------------------
def dashboard(request):
    context = {
        'total_proyectos': Proyecto.objects.count(),
        'total_tareas': Tarea.objects.count(),
        'total_estados': Estado.objects.count(),
        'total_etiquetas': Etiqueta.objects.count(),
        'ultimos_proyectos': Proyecto.objects.order_by('-id')[:5],
        'ultimas_tareas': Tarea.objects.order_by('-id')[:5],
    }
    return render(request, 'gestor/dashboard.html', context)

# -----------------------------
# CRUD Proyecto
# -----------------------------
def lista_proyectos(request):
    proyectos = Proyecto.objects.all()
    return render(request, 'gestor/proyectos/lista.html', {'proyectos': proyectos})

def crear_proyecto(request):
    if request.method == 'POST':
        form = ProyectoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_proyectos')
    else:
        form = ProyectoForm()
    return render(request, 'gestor/proyectos/form.html', {'form': form})

def editar_proyecto(request, id):
    proyecto = get_object_or_404(Proyecto, id=id)
    if request.method == 'POST':
        form = ProyectoForm(request.POST, instance=proyecto)
        if form.is_valid():
            form.save()
            return redirect('lista_proyectos')
    else:
        form = ProyectoForm(instance=proyecto)
    return render(request, 'gestor/proyectos/form.html', {'form': form})

def eliminar_proyecto(request, id):
    proyecto = get_object_or_404(Proyecto, id=id)
    if request.method == 'POST':
        proyecto.delete()
        return redirect('lista_proyectos')
    # Si deseas confirmación por GET:
    return render(request, 'gestor/proyectos/eliminar.html', {'proyecto': proyecto})

# -----------------------------
# CRUD Tarea
# -----------------------------
def lista_tareas(request):
    tareas = Tarea.objects.all()
    return render(request, 'gestor/tareas/lista.html', {'tareas': tareas})

def crear_tarea(request):
    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_tareas')
    else:
        form = TareaForm()
    return render(request, 'gestor/tareas/form.html', {'form': form})

def editar_tarea(request, id):
    tarea = get_object_or_404(Tarea, id=id)
    if request.method == 'POST':
        form = TareaForm(request.POST, instance=tarea)
        if form.is_valid():
            form.save()
            return redirect('lista_tareas')
    else:
        form = TareaForm(instance=tarea)
    return render(request, 'gestor/tareas/form.html', {'form': form})

def eliminar_tarea(request, id):
    tarea = get_object_or_404(Tarea, id=id)
    if request.method == 'POST':
        tarea.delete()
        return redirect('lista_tareas')
    return render(request, 'gestor/tareas/eliminar.html', {'tarea': tarea})

# -----------------------------
# CRUD Estado
# -----------------------------
def lista_estados(request):
    estados = Estado.objects.all()
    return render(request, 'gestor/estados/lista.html', {'estados': estados})

def crear_estado(request):
    if request.method == 'POST':
        form = EstadoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_estados')
    else:
        form = EstadoForm()
    return render(request, 'gestor/estados/form.html', {'form': form})

def editar_estado(request, id):
    estado = get_object_or_404(Estado, id=id)
    if request.method == 'POST':
        form = EstadoForm(request.POST, instance=estado)
        if form.is_valid():
            form.save()
            return redirect('lista_estados')
    else:
        form = EstadoForm(instance=estado)
    return render(request, 'gestor/estados/form.html', {'form': form})

def eliminar_estado(request, id):
    estado = get_object_or_404(Estado, id=id)
    if request.method == 'POST':
        estado.delete()
        return redirect('lista_estados')
    return render(request, 'gestor/estados/eliminar.html', {'estado': estado})

# -----------------------------
# CRUD Etiqueta
# -----------------------------
def lista_etiquetas(request):
    etiquetas = Etiqueta.objects.all()
    return render(request, 'gestor/etiquetas/lista.html', {'etiquetas': etiquetas})

def crear_etiqueta(request):
    if request.method == 'POST':
        form = EtiquetaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_etiquetas')
    else:
        form = EtiquetaForm()
    return render(request, 'gestor/etiquetas/form.html', {'form': form})

def editar_etiqueta(request, id):
    etiqueta = get_object_or_404(Etiqueta, id=id)
    if request.method == 'POST':
        form = EtiquetaForm(request.POST, instance=etiqueta)
        if form.is_valid():
            form.save()
            return redirect('lista_etiquetas')
    else:
        form = EtiquetaForm(instance=etiqueta)
    return render(request, 'gestor/etiquetas/form.html', {'form': form})

def eliminar_etiqueta(request, id):
    etiqueta = get_object_or_404(Etiqueta, id=id)
    if request.method == 'POST':
        etiqueta.delete()
        return redirect('lista_etiquetas')
    return render(request, 'gestor/etiquetas/eliminar.html', {'etiqueta': etiqueta})
