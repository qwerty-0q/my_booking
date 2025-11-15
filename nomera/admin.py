from django.contrib import admin
from .models import *
from modeltranslation.admin import TranslationAdmin

class ImageHotelInline(admin.TabularInline):
    model = ImageHotel
    extra = 1

class ImageNomerInlines(admin.TabularInline):
    model = ImageNomer
    extra = 1

class HotelAdmin(admin.ModelAdmin):
    inlines = [ImageHotelInline]

class NomerAdmin(admin.ModelAdmin):
    inlines = [ImageNomerInlines]

admin.site.register(UserProfile)
admin.site.register(Review)
admin.site.register(Booking)
admin.site.register(Favorite)
admin.site.register(Review)
admin.site.register(Review)


@admin.register(Hotel, HotelAdmin)
class HotelAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

@admin.register(Nomer, NomerAdmin)
class NomerAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

