
from django.shortcuts import render
from django.http import JsonResponse
from django.core.serializers import serialize
from .models import IranProvinces, Incidences
import requests

def map_view(request):
    
    provinces_geojson = serialize(
        'geojson',
        IranProvinces.objects.all(),
        geometry_field='geom',
        fields=('name_en', 'name_fa0'),
        srid=4326 
    )

    incidences_geojson = serialize(
        'geojson',
        Incidences.objects.all(),
        geometry_field='location',
        fields=('name'),
        srid=4326  
    )

    context = {
        'provinces_geojson': provinces_geojson,
        'incidences_geojson': incidences_geojson,
    }
    return render(request, 'map.html', context)


def get_route(request):
    start = request.GET.get('start','').strip()
    end = request.GET.get('end','').strip()
    
    if not start or not end:
        return JsonResponse({'error':'Please enter both locations'}, status=400)
    
    def geocode(address):
        # Try multiple variations to increase success rate in Iran
        queries = [
            f"{address}, تهران, ایران",
            f"{address}, Tehran, Iran",
            f"{address}, Iran",
            address  # fallback
        ]

        headers = {'User-Agent': 'IranMap/1.0 (dvinth@gmail.com)'}

        for q in queries:
            try:
                url = "https://nominatim.openstreetmap.org/search"
                params = {
                    'q': q,
                    'format': 'json',
                    'limit': 1,
                    'countrycodes': 'ir',
                    'addressdetails': 1
                }
                r = requests.get(url, params=params, headers=headers, timeout=10)
                data = r.json()
                if data:
                    lat = float(data[0]['lat'])
                    lon = float(data[0]['lon'])
                    return lat, lon
            except:
                continue
        return None

    start_coords = geocode(start)
    end_coords = geocode(end)

    if not start_coords or not end_coords:
        return JsonResponse({'error': 'Could not find one or both locations. Try adding "تهران" or use English names.'}, status=404)

    # Build OSRM URL
    osrm_url = f"http://router.project-osrm.org/route/v1/driving/{start_coords[1]},{start_coords[0]};{end_coords[1]},{end_coords[0]}"
    osrm_url += "?overview=full&geometries=geojson"

    try:
        r = requests.get(osrm_url, timeout=10)
        data = r.json()
        if data.get('code') == 'Ok':
            route = data['routes'][0]['geometry']
            return JsonResponse({
                'route': route,
                'waypoints': [
                    {'lat': start_coords[0], 'lng': start_coords[1]},
                    {'lat': end_coords[0],   'lng': end_coords[1]}
                ]
            })
    except:
        pass

    return JsonResponse({'error': 'Could not calculate route'}, status=500)