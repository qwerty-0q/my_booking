from django.urls import path
from .views import *

urlpatterns = (
    path('user/', UserProfileViewSet.as_view(), name='user-list'),

    path('region/', RegionListAPIView.as_view(), name='region-list'),

    path('', HotelViewSet.as_view(), name='hotel-list'),
    path('<int:pk>/', HotelDetail.as_view(), name='hotel-detail'),

    path('nomer/', NomerViewSet.as_view(), name='nomer-list'),
    path('nomer/<int:pk>/', NomerDetail.as_view(), name='nomer-detail'),

    path('review/', ReviewViewSet.as_view(), name='review-list'),
    path('review/<int:pk>/', ReviewDetail.as_view(), name='review-detail'),

    path('review/', BookingListCreateAPIView.as_view(), name='booking-list'),
    path('review/<int:pk>/', BookingDetailView.as_view(), name='booking-detail'),

    path('review/', FavoriteListCreateAPIView.as_view(), name='favorite-list'),
    path('review/<int:pk>/', FavoriteDetailView.as_view(), name='favorite-detail'),

)