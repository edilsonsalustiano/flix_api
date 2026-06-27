from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from app.permissions import GlobarDefaultPermisson
from actors.models import Actors
from actors.serializers import ActorSerializer


class ActorCreateListView(generics.ListCreateAPIView):
    permission_classes = (IsAuthenticated, GlobarDefaultPermisson,)
    queryset = Actors.objects.all()
    serializer_class = ActorSerializer


class ActorRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = (IsAuthenticated, GlobarDefaultPermisson,)
    queryset = Actors.objects.all()
    serializer_class = ActorSerializer
