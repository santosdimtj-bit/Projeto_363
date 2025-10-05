import openrouteservice

def calcular_rota_real(pontos, ors_api_key):
    """
    Calcula a rota real via OpenRouteService.
    pontos: lista de dicts [{"endereco": ..., "lat": ..., "lon": ...}, ...]
    Retorna: {"ordem": [...], "distancia_km": float, "geojson": {...}}
    """
    client = openrouteservice.Client(key=ors_api_key)
    
    # ORS exige [lon, lat]
    coords = [[p["lon"], p["lat"]] for p in pontos]

    try:
        route = client.directions(
            coordinates=coords,
            profile='driving-car',
            format='geojson'
        )
    except Exception as e:
        raise RuntimeError(f"Erro ao calcular rota ORS: {e}")

    # distância total em km
    distancia_total_km = route["features"][0]["properties"]["summary"]["distance"] / 1000.0

    return {
        "ordem": pontos,
        "distancia_km": distancia_total_km,
        "geojson": route
    }
