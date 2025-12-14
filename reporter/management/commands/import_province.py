from django.core.management.base import BaseCommand
from django.contrib.gis.utils import LayerMapping
from reporter.models import IranProvinces

class Command(BaseCommand):
    def handle(self, *args, **options):
        mapping = {
            'name_en': 'ADM1_EN',
            'name_fa': 'ADM1_FA',
            'code': 'ADM1_PCODE',
            'geom': 'MULTIPOLYGON',
        }

        shp_path = "reporter/data/iran_provinces/irn_admbnda_adm1_unhcr_20190514.shp"

        IranProvinces.objects.all().delete()  # start fresh
        lm = LayerMapping(IranProvinces, shp_path, mapping, transform=False)
        lm.save(strict=True, verbose=True)

        self.stdout.write(self.style.SUCCESS("31 provinces imported perfectly!"))