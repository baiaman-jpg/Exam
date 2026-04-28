from modeltranslation.translator import register, TranslationOptions

from .models import Car, Feedback

@register(Car)
class CarTranslationOptions(TranslationOptions):
    fields = (
        'brand',
        'model',
        'fuel_type',
        'transmission',
        'description',
    )



@register(Feedback)
class FeedbackTranslationOptions(TranslationOptions):
    fields = ('comment',)