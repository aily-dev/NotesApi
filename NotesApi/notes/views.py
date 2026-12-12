from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .serializers import NoteSerializer
from .pagination import NotePagination
from .permissions import IsOwner
from . import services

# Create your views here.


class NoteListCreateView(generics.ListCreateAPIView):

    serializer_class = NoteSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = NotePagination

    def get_queryset(self):
        return services.get_user_notes(
            self.request.user
        )

    def perform_create(self, serializer):
        serializer.instance = services.create_note(
            self.request.user,
            serializer.validated_data
        )

class NoteDetailView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = NoteSerializer
    permission_classes = [IsAuthenticated, IsOwner]

    def get_queryset(self):
        return services.get_user_notes(
            self.request.user
        )

    def perform_update(self, serializer):
        serializer.save()

    def perform_destroy(self, instance):
        services.delete_note(instance)

