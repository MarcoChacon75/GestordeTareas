from django.urls import path
from . import views

app_name = "tareas"

urlpatterns = [
    path("", views.lista_tareas, name="lista"),
    path("crear/", views.crear_tarea, name="crear"),
    path("editar/<int:id>/", views.editar_tarea, name="editar"),
    path("eliminar/<int:id>/", views.eliminar_tarea, name="eliminar"),
]
