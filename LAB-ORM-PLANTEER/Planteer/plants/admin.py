from django.contrib import admin
from .models import Plant, Tag, Country


@admin.register(Plant)
class PlantAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "is_edible")
    search_fields = ("name",)
    list_filter = ("category", "is_edible")
    filter_horizontal = ("tags", "countries")


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    search_fields = ("name",)


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ("name", "flag")
    search_fields = ("name",)