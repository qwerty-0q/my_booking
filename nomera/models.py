from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.db.models import Model
from phonenumber_field.modelfields import PhoneNumberField




class UserProfile(AbstractUser):
    image_user = models.ImageField(upload_to='user_image', null=True, blank=True)
    age = models.PositiveSmallIntegerField(default=0, validators=[MinValueValidator(18), MaxValueValidator(100)])
    STATUS_CHOICES = (
    ('client', 'client'),
    ('owner', 'owner')
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='client')
    registration_date = models.DateTimeField(auto_now_add=True)
    phone_number = PhoneNumberField(default='+996', region='KG')

class Region(models.Model):
    region_name = models.CharField(max_length=40)

class Hotel(Model):
    name_hotel = models.CharField(max_length=100, unique=True)
    region = models.ForeignKey(Region, on_delete=models.CASCADE)
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    description = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to='base_hotel_image')
    address = models.CharField(max_length=120)

    def __str__(self):
        return self.name_hotel

class ImageHotel(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='image_hotel')
    image_hotel = models.ImageField(upload_to='hotel_image')

    def __str__(self):
        return f'{self.hotel.name_hotel}'

class Review(Model):
    user = models.ForeignKey(UserProfile, related_name='user_review', on_delete=models.CASCADE)
    hotel = models.OneToOneField(Hotel, related_name='hotel_review', on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(0), MaxValueValidator(5)], default=0)
    comments = models.TextField(blank=True, null=True)

    def __str__(self):
        return f'{self.user}-{self.hotel.name_hotel}'

class Nomer(Model):
    hotel = models.ForeignKey(Hotel, related_name='hotel_nomer', on_delete=models.CASCADE)
    room_number = models.PositiveSmallIntegerField(default=0)
    description = models.TextField(blank=True, null=True)
    CHOICES_STATUS_ROOM = (
    ('free', 'free'),
    ('booked', 'booked'),
    ('busy', 'busy')
    )
    status_room = models.CharField(max_length=20, choices=CHOICES_STATUS_ROOM, default='free')
    price = models.IntegerField()

    def __str__(self):
        return f'{self.hotel}-{self.room_number}'

class ImageNomer(models.Model):
    room = models.ForeignKey(Nomer, on_delete=models.CASCADE, related_name='image_nomer')
    image_nomer = models.ImageField(upload_to='image_nomer')

class Booking(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    room = models.ForeignKey(Nomer, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out  = models.DateField()
    older = models.PositiveSmallIntegerField(default=0)
    kids = models.PositiveSmallIntegerField(default=0, null=True,blank=True)
    BOOKING_STATUS = (
    ('отмена', 'отмена'),
    ('бронировано', 'бронировано')
    )
    status = models.CharField(max_length=15, choices=BOOKING_STATUS, default='бронировано')
    total_amount = models.PositiveSmallIntegerField(default=0, null=True, blank=True)

    def __str__(self):
        return f'{self.user.username}-{self.hotel.name_hotel}'

class Favorite(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    room = models.ForeignKey(Nomer, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)