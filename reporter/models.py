from django.db import models
from django.contrib.gis.db import models

class Incidences(models.Model):
    name = models.CharField(max_length=100)
    location = models.PointField(srid=4326, null=True, blank=True)
    
    def __unicode__(self):
        return self.name
    
    class Meta :
       # db_table = 'incidences'
       
        verbose_name_plural = 'Incidences'
        #verbose_name = 'incidence'
        

    
class IranProvinces(models.Model):
    
    name_en = models.CharField("English Name",max_length=50)                    # English name – keep required
    name_fa = models.CharField("نام استان",max_length=50)                    # Persian name – keep required
    code = models.CharField("Province Code",max_length=20)
    
    date = models.DateField(null=True, blank=True)
    
    geom = models.MultiPolygonField(srid=4326)
    
    def __unicode__(self):
        return self.adm1_en or 'Unnamed Province'
    
    class Meta:
        verbose_name_plural = 'Iran_Provinces'
    