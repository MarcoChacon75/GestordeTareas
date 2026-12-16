from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .models import Tarea
from .serializers import TareaSerializer


class TareaListCreateAPIView(APIView):

    permission_classes = [IsAuthenticated]

    # LISTAR TAREAS
    def get(self, request):

        tareas = Tarea.objects.filter(
            usuario=request.user
        ).order_by("-fecha_creacion")

        serializer = TareaSerializer(tareas, many=True)

        return Response(serializer.data)

    # CREAR TAREA
    def post(self, request):

        serializer = TareaSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(usuario=request.user)

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class TareaDetailAPIView(APIView):

    permission_classes = [IsAuthenticated]

    # BUSCAR UNA TAREA DEL USUARIO
    def get_object(self, pk, user):

        try:
            return Tarea.objects.get(
                pk=pk,
                usuario=user
            )
        except Tarea.DoesNotExist:
            return None

    # EDITAR TAREA
    def put(self, request, pk):

        tarea = self.get_object(pk, request.user)

        if tarea is None:
            return Response(
                {"error": "Tarea no encontrada"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = TareaSerializer(
            tarea,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # EDITAR PARCIALMENTE
    def patch(self, request, pk):

        tarea = self.get_object(pk, request.user)

        if tarea is None:
            return Response(
                {"error": "Tarea no encontrada"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = TareaSerializer(
            tarea,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # ELIMINAR TAREA
    def delete(self, request, pk):

        tarea = self.get_object(pk, request.user)

        if tarea is None:
            return Response(
                {"error": "Tarea no encontrada"},
                status=status.HTTP_404_NOT_FOUND
            )

        tarea.delete()

        return Response(
            {"mensaje": "Tarea eliminada correctamente"},
            status=status.HTTP_200_OK
        )