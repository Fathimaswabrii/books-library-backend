from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from api.books.models import Book
from api.books.serializers import BookSerializer


class BookListCreateView(generics.ListCreateAPIView):
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Book.objects.all()

    def perform_create(self, serializer):
        serializer.save(added_by=self.request.user)


class BookRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Book.objects.all()

    def perform_update(self, serializer):
        book = self.get_object()
        if book.added_by != self.request.user:
            raise PermissionDenied("You do not have permission to update this book.")
        serializer.save()

    def perform_destroy(self, instance):
        if instance.added_by != self.request.user:
            raise PermissionDenied("You do not have permission to delete this book.")
        instance.delete()
