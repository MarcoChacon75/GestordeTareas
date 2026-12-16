from django.shortcuts import render, redirect
from .models import Tarea
from .forms import TareaForm
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required

@login_required
def lista_tareas(request):

    tareas = Tarea.objects.filter(usuario=request.user).order_by("-fecha_creacion")

    return render(
        request,
        "tareas/lista_tareas.html",
        {"tareas": tareas}
    )
@login_required    
def crear_tarea(request):

    if request.method == "POST":

        form = TareaForm(request.POST)

        if form.is_valid():
            tarea = form.save(commit=False)

            tarea.usuario = request.user

            tarea.save()

            return redirect("tareas:lista")

    else:
        form = TareaForm()

    return render(
        request,
        "tareas/formulario_tarea.html",
        {"form": form}
    )
    
@login_required    
def editar_tarea(request, id):

    tarea = get_object_or_404(Tarea, id=id, usuario=request.user)

    if request.method == "POST":

        form = TareaForm(request.POST, instance=tarea)

        if form.is_valid():
            form.save()
            return redirect("tareas:lista")

    else:
        form = TareaForm(instance=tarea)

    return render(
        request,
        "tareas/formulario_tarea.html",
        {"form": form}
    )

@login_required
def eliminar_tarea(request, id):

    tarea = get_object_or_404(Tarea, id=id, usuario=request.user)

    if request.method == "POST":
        tarea.delete()
        return redirect("tareas:lista")

    return render(
        request,
        "tareas/confirmar_eliminacion.html",
        {"tarea": tarea}
    )
