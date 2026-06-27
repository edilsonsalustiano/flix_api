from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from app.permissions import GlobarDefaultPermisson
from reviews.models import Review
from reviews.serializer import ReviewSerializers


class ReviewsCreateListView(generics.ListCreateAPIView):
    permission_classes = (IsAuthenticated, GlobarDefaultPermisson,)
    queryset = Review.objects.all()
    serializer_class = ReviewSerializers


class ReviewRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = (IsAuthenticated, GlobarDefaultPermisson,)
    queryset = Review.objects.all()
    serializer_class = ReviewSerializers
