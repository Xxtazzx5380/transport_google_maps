from odoo import models, api
import requests

GOOGLE_MAPS_API_KEY = "AIzaSyBG9z_66Wwbi8VfuCnIre2ExMsqNNaKt-E"

class CrmLead(models.Model):
    _inherit = 'crm.lead'
    
    def calculer_distance_google_maps(self, adresse_depart, adresse_arrivee):
        """Calcule distance via Google Maps API"""
        
        url = "https://maps.googleapis.com/maps/api/distancematrix/json"
        
        params = {
            'origins': adresse_depart,
            'destinations': adresse_arrivee,
            'key': GOOGLE_MAPS_API_KEY,
            'units': 'metric',
            'language': 'fr'
        }
        
        try:
            response = requests.get(url, params=params, timeout=10)
            data = response.json()
            
            if data['status'] == 'OK':
                element = data['rows'][0]['elements'][0]
                if element['status'] == 'OK':
                    distance_m = element['distance']['value']
                    distance_km = round(distance_m / 1000, 1)
                    return distance_km
            
            return None
        except:
            return None