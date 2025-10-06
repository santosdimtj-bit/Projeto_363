// script.js
document.addEventListener("DOMContentLoaded", () => {
  const overlay = document.getElementById("overlay");

  // Carrega o formulário separado dinamicamente
  fetch("/static/formulario.html")
    .then(response => response.text())
    .then(html => {
      document.getElementById("form-container").innerHTML = html;
      inicializarFormulario();
    })
    .catch(err => {
      console.error("Erro ao carregar o formulário:", err);
    });

  function inicializarFormulario() {
    const btnAdd = document.getElementById("btn-add");
    const container = document.getElementById("enderecos-container");
    const form = document.getElementById("form-rota");
    const hiddenInput = document.getElementById("enderecos_json");

    let contadorBlocos = 0;

    btnAdd.addEventListener("click", adicionarEndereco);
    adicionarEndereco(); // Adiciona o primeiro bloco como Origem

    form.addEventListener("submit", (e) => {
      const blocks = container.querySelectorAll(".endereco");
      const enderecos = [];

      for (const block of blocks) {
        const cep = block.querySelector(".cep-input").value.trim();
        const rua = block.querySelector(".rua-input").value.trim();
        const numero = block.querySelector(".numero-input").value.trim();
        const complemento = block.querySelector(".complemento-input").value.trim();
        const bairro = block.querySelector(".bairro-input").value.trim();
        const cidade = block.querySelector(".cidade-input").value.trim();
        const estado = block.querySelector(".estado-input").value.trim();

        if (!rua || !numero || !cidade || !estado) {
          exibirPopup("Um ou mais endereços estão incompletos. Preencha Rua, Número, Cidade e Estado ou remova o bloco.");
          e.preventDefault();
          return;
        }

        enderecos.push({ cep, rua, numero, complemento, bairro, cidade, estado });
      }

      hiddenInput.value = JSON.stringify(enderecos);
      overlay.style.display = "flex"; // mostra overlay
    });

    if (window.SERVER_DATA && window.SERVER_DATA.coordenadas && window.SERVER_DATA.coordenadas.length > 0) {
      renderizarMapa(window.SERVER_DATA);
      overlay.style.display = "none"; // esconde overlay se já tiver dados
    }

    function adicionarEndereco() {
      contadorBlocos++;

      const bloco = document.createElement("div");
      bloco.className = "endereco";

      const titulo = document.createElement("h3");
      titulo.style.marginBottom = "8px";
      titulo.textContent = contadorBlocos === 1 ? "Origem" : `${contadorBlocos - 1}ª Parada`;
      bloco.appendChild(titulo);

      bloco.innerHTML += `
        <button type="button" class="remove-btn">Remover</button>
        <label>CEP: <input class="cep-input" type="text" placeholder="00000-000"></label>
        <label>Rua: <input class="rua-input" type="text"></label>
        <label>Número: <input class="numero-input" type="text"></label>
        <label>Complemento: <input class="complemento-input" type="text"></label>
        <label>Bairro: <input class="bairro-input" type="text"></label>
        <label>Cidade: <input class="cidade-input" type="text"></label>
        <label>Estado: <input class="estado-input" type="text"></label>
      `;

      bloco.querySelector(".remove-btn").addEventListener("click", () => {
        bloco.remove();
        contadorBlocos--;
        atualizarTitulos();
      });

      const cepInput = bloco.querySelector(".cep-input");
      cepInput.addEventListener("blur", () => {
        const cepVal = cepInput.value.trim().replace(/\D/g, "");
        const cepValido = /^\d{8}$/.test(cepVal);

        if (!cepValido) {
          exibirPopup("CEP inválido. Digite 8 números sem letras ou símbolos.");
          return;
        }

        fetch(`https://viacep.com.br/ws/${cepVal}/json/`)
          .then(res => res.json())
          .then(data => {
            if (!data.erro) {
              if (data.logradouro) bloco.querySelector(".rua-input").value = data.logradouro;
              if (data.bairro) bloco.querySelector(".bairro-input").value = data.bairro;
              if (data.localidade) bloco.querySelector(".cidade-input").value = data.localidade;
              if (data.uf) bloco.querySelector(".estado-input").value = data.uf;
            } else {
              exibirPopup("CEP não encontrado. Favor conferir o número digitado.");
            }
          })
          .catch(() => {
            exibirPopup("Erro ao consultar o CEP. Verifique sua conexão.");
          });
      });

      container.appendChild(bloco);
      atualizarTitulos();
    }

    function atualizarTitulos() {
      const blocos = container.querySelectorAll(".endereco");
      blocos.forEach((bloco, index) => {
        const titulo = bloco.querySelector("h3");
        if (titulo) {
          titulo.textContent = index === 0 ? "Origem" : `${index}ª Parada`;
        }
      });
    }

    function renderizarMapa(data) {
      const pontos = data.coordenadas;
      if (!pontos || pontos.length === 0) return;

      const first = pontos[0];
      const mapa = L.map("map").setView([first.lat, first.lon], 12);

      L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
        attribution: 'Map data © <a href="https://openstreetmap.org">OpenStreetMap</a>',
        maxZoom: 18,
      }).addTo(mapa);

      for (let i = 0; i < pontos.length; i++) {
        const p = pontos[i];
        L.marker([p.lat, p.lon]).addTo(mapa).bindPopup(`${i === 0 ? "Origem" : `${i}ª Parada`}: ${p.endereco}`);
      }

      if (data.route_geojson) {
        try {
          L.geoJSON(data.route_geojson, { style: { weight: 4, color: "#2ea043" } }).addTo(mapa);
        } catch (e) {
          console.warn("Erro ao desenhar route_geojson:", e);
        }
      }

      overlay.style.display = "none"; // oculta overlay
    }

    function exibirPopup(mensagem) {
      const alerta = document.createElement("div");
      alerta.textContent = mensagem;
      alerta.style.position = "fixed";
      alerta.style.top = "20px";
      alerta.style.left = "50%";
      alerta.style.transform = "translateX(-50%)";
      alerta.style.background = "#e53e3e";
      alerta.style.color = "white";
      alerta.style.padding = "10px 20px";
      alerta.style.borderRadius = "6px";
      alerta.style.zIndex = "9999";
      alerta.style.boxShadow = "0 4px 12px rgba(0,0,0,0.2)";
      document.body.appendChild(alerta);

      setTimeout(() => alerta.remove(), 4000);
    }
  }
});
