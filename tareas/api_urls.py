from django.urls import path
from .api_views import TareaListCreateAPIView, TareaDetailAPIView

urlpatterns = [
    path("tareas/", TareaListCreateAPIView.as_view(), name="api_lista_crear_tareas"),
    path("tareas/<int:pk>/", TareaDetailAPIView.as_view(), name="api_detalle_tarea"),
    
]