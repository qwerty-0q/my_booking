from .models import Hotel, Nomer
from modeltranslation.translator import TranslationOptions,register

@register(Hotel)
class HotelTranslationOptions(TranslationOptions):
    fields = ('description',)


@register(Nomer)
class NomerTranslationOptions(TranslationOptions):
    fields = ('description',)