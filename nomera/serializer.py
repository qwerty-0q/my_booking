from rest_framework import serializers
from .models import *


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'user', 'hotel', 'rating', 'comments']

class ImageHotelSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImageHotel
        fields = ['image']

class HotelListSerializer(serializers.ModelSerializer):
    hotel_review = ReviewSerializer(read_only=True, many=True)
    image_hotel = ImageHotelSerializer(read_only=True, many=True)
    class Meta:
        model = Hotel
        fields = ['id', 'name_hotel', 'region', 'address', 'image', 'hotel_review', 'image_hotel']

class ImageNomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImageNomer
        fields = ['image_nomer']


class NomerSerializer(serializers.ModelSerializer):
    class Meta:
        image_nomer = ImageNomerSerializer(read_only=True, many=True)
        model = Nomer
        fields = ['id', 'hotel', 'room_number', 'description',
                   'status_room', 'image', 'image_nomer', 'price']

class NomerDetailSerializer(serializers.ModelSerializer):
    class Meta:
        image_nomer = ImageNomerSerializer(read_only=True, many=True)
        model = Nomer
        fields = ['id', 'hotel', 'room_number',
                   'status_room', 'image_nomer', 'price']

class HotelDetailSerializer(serializers.ModelSerializer):
    image_hotel = ImageHotelSerializer(read_only=True, many=True)
    hotel_review = ReviewSerializer(read_only=True, many=True)
    hotel_nomer = NomerSerializer(read_only=True, many=True)

    class Meta:
        model = Hotel
        fields = ['id', 'name_hotel',  'address', 'image', 'image_hotel', 'hotel_review', 'description', 'owner', 'hotel_nomer']


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model =UserProfile
        fields = ['id', 'user_name', 'age', 'status', 'phon_number', 'registration_date']

class RegionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Region
        fields = ['region_name']

class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['id', 'user', 'hotel', 'nomer', 'check_in', 'check_out', 'status']

class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = ['user', 'hotel', 'nomer', 'like']