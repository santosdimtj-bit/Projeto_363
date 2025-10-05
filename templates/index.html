<!DOCTYPE html>

<html lang="pt-br">
<head>
  <meta charset="UTF-8">
  <title>Projeto 363 - Otimização de Rotas</title>
  <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
  <link rel="stylesheet" href="{{ url_for('static', filename='css/overlay.css') }}">
  <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
  <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
</head>
<body>
  <div class="container">
    <!-- Coluna da esquerda -->
    <div class="form-section">
      <h1>Projeto 363 - Roteirizador Inteligente</h1>
      <form id="form-rota" method="POST">
        <label for="peso_carga">Peso da carga (kg):</label>
        <input type="number" name="peso_carga" id="peso_carga" required>

```
    <div id="enderecos-container"></div>
    <button type="button" id="btn-add">Adicionar Endereço</button>

    <input type="hidden" name="enderecos_json" id="enderecos_json">
    <button type="submit">Calcular Rota</button>
  </form>
</div>

<!-- Coluna da direita -->
<div class="map-section">
  <div class="resultados">
    <h2>Resumo do Roteiro</h2>
    <p>Total de paradas: {{ coordenadas|length }}</p>

    {% if coordenadas %}
      <ul>
        {% for ponto in coordenadas %}
          {% if loop.index0 == 0 %}
            <li><strong>Origem:</strong> {{ ponto.endereco }}</li>
          {% else %}
            <li><strong>{{ loop.index }}ª Parada:</strong> {{ ponto.endereco }}</li>
          {% endif %}
        {% endfor %}
      </ul>
    {% endif %}

    {% if resultado %}
      <p><strong>🧭 Distância total:</strong> {{ resultado[-1] }}</p>
    {% endif %}
  </div>

  <div id="map"></div>
</div>
```

  </div>

  <!-- Overlay (fica invisível até ser chamado pelo JS) -->

  <div id="overlay">
    <div class="overlay-content">
      <div class="truck">
        <div class="cab"></div>
        <div class="tank"></div>
        <div class="wheel left"></div>
        <div class="wheel right"></div>
        <div class="smoke"></div>
      </div>
      <p>Carregando rota...</p>
    </div>
  </div>

  <script>
    window.SERVER_DATA = {
      coordenadas: {{ coordenadas|tojson }},
      coordenadas_ors: {{ coordenadas_ors|tojson }},
      route_geojson: {{ route_geojson|tojson }}
    };
  </script>

  <script src="{{ url_for('static', filename='js/script.js') }}"></script>

</body>
</html>
