import os
import json
import sqlite3
from flask import Flask, render_template, request
from rotas import calcular_rota_real
import requests

app = Flask(__name__)
ORS_API_KEY = os.getenv("ORS_API_KEY")
if not ORS_API_KEY:
    raise RuntimeError("❌ Variável de ambiente ORS_API_KEY não configurada.")

# ----------------- Funções auxiliares -----------------
def geocodificar_nominatim(endereco):
    url = "https://nominatim.openstreetmap.org/search"
    params = {"q": endereco, "format": "json", "limit": 1}
    headers = {"User-Agent": "Projeto363/1.0"}
    try:
        r = requests.get(url, params=params, headers=headers, timeout=10)
        r.raise_for_status()
        dados = r.json()
        if dados:
            return float(dados[0]["lat"]), float(dados[0]["lon"])
    except Exception as e:
        print("Erro Nominatim:", e)
    return None

def carregar_veiculos():
    with sqlite3.connect("veiculos.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, capacidade_kg FROM veiculos")
        return cursor.fetchall()

def buscar_veiculo_por_id(veiculo_id):
    with sqlite3.connect("veiculos.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, capacidade_kg FROM veiculos WHERE id = ?", (veiculo_id,))
        return cursor.fetchone()

# ----------------- Rota principal -----------------
@app.route("/", methods=["GET", "POST"])
def index():
    resultado_rota = []
    coordenadas_js = []
    coordenadas_ors = []
    route_geojson = None
    veiculos = carregar_veiculos()

    if request.method == "POST":
        peso_carga = request.form.get("peso_carga", type=int)
        veiculo_id = request.form.get("veiculo_id", type=int)
        veiculo_info = buscar_veiculo_por_id(veiculo_id)

        # Valida veículo
        if veiculo_info:
            _, nome_veiculo, capacidade_kg = veiculo_info
            if peso_carga and capacidade_kg and peso_carga > capacidade_kg:
                resultado_rota.append(f"❌ A carga excede a capacidade do veículo '{nome_veiculo}' ({capacidade_kg} kg).")
                return render_template("index.html", resultado=resultado_rota, coordenadas=[], coordenadas_ors=[], route_geojson=None, veiculos=veiculos)
            else:
                resultado_rota.append(f"✔ Veículo selecionado: {nome_veiculo} ({capacidade_kg} kg)")

        # Lê os endereços
        enderecos_json = request.form.get("enderecos_json", "")
        try:
            enderecos_list = json.loads(enderecos_json) if enderecos_json else []
        except Exception as e:
            print("JSON enderecos inválido:", e)
            enderecos_list = []

        if not enderecos_list:
            resultado_rota.append("⚠️ Nenhum endereço foi informado.")
            return render_template("index.html", resultado=resultado_rota, coordenadas=[], coordenadas_ors=[], route_geojson=None, veiculos=veiculos)

        # Geocodificação
        pontos = []
        for e in enderecos_list:
            rua = (e.get("rua") or "").strip()
            numero = (e.get("numero") or "").strip()
            bairro = (e.get("bairro") or "").strip()
            cidade = (e.get("cidade") or "").strip()
            estado = (e.get("estado") or "").strip()

            if not (rua and numero and cidade and estado):
                continue

            endereco_texto = f"{rua}, {numero}"
            if bairro:
                endereco_texto += f", {bairro}"
            endereco_texto += f" - {cidade} - {estado}"

            coord = geocodificar_nominatim(endereco_texto)
            if coord:
                pontos.append({"endereco": endereco_texto, "lat": coord[0], "lon": coord[1]})
            else:
                resultado_rota.append(f"⚠️ Não foi possível geocodificar: {endereco_texto}")

        if not pontos:
            resultado_rota.append("⚠️ Nenhum endereço válido foi geocodificado.")
            return render_template("index.html", resultado=resultado_rota, coordenadas=[], coordenadas_ors=[], route_geojson=None, veiculos=veiculos)

        # Calcula rota real via ORS
        try:
            rota = calcular_rota_real(pontos, ORS_API_KEY)
        except Exception as e:
            resultado_rota.append(f"⚠️ Erro ao calcular rota: {e}")
            return render_template("index.html", resultado=resultado_rota, coordenadas=[], coordenadas_ors=[], route_geojson=None, veiculos=veiculos)

        # Prepara saída
        resultado_rota.append(f"🧭 Distância total percorrida: {rota['distancia_km']:.2f} km")
        for idx, ponto in enumerate(rota["ordem"]):
            resultado_rota.append(f"{idx+1}. {ponto['endereco']}")
            coordenadas_js.append({"endereco": ponto["endereco"], "lat": ponto["lat"], "lon": ponto["lon"]})
            coordenadas_ors.append([ponto["lon"], ponto["lat"]])

        route_geojson = rota["geojson"]

    return render_template(
        "index.html",
        resultado=resultado_rota,
        coordenadas=coordenadas_js,
        coordenadas_ors=coordenadas_ors,
        route_geojson=route_geojson,
        veiculos=veiculos
    )

# ----------------- Inicialização -----------------
if __name__ == "__main__":
    print("🚀 Iniciando servidor Flask com rota real via ORS...")
    app.run(debug=True)
