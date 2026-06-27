from django.urls import path
from . import views


urlpatterns = [
    path('reviews/', views.ReviewsCreateListView.as_view(), name='review-create-list-view'),
    path('review/<int:pk>/', views.ReviewRetrieveUpdateDestroyView.as_view(), name='review-detail-view'),
]
