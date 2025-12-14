from django.contrib import admin
from leaflet.admin import LeafletGeoAdmin

from .models import Incidences, IranProvinces

class IncidencesAdmin(LeafletGeoAdmin):
    list_display = ('name', 'location')
admin.site.register(Incidences, IncidencesAdmin)   
 

@admin.register(IranProvinces)
class IranProvincesAdmin(LeafletGeoAdmin):
    list_display = ('name_en', 'name_fa', 'code')
    search_fields = ('name_en', 'name_fa')
    list_filter = ('date',)
    
    default_lon = 5900000   # roughly 53.4°E in Leaflet units
    default_lat = 3900000   # roughly 32.4°N
    default_zoom = 6