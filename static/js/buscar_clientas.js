const buscador = document.getElementById("buscador");
const soloDeuda = document.getElementById("solo-deuda");
const filas = document.querySelectorAll("#lista-clientas li");
const aviso = document.getElementById("sin-resultados");

function normalizar(texto) {
  return texto.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
}

function filtrar() {
  const texto = normalizar(buscador.value.trim());
  let visibles = 0;

  filas.forEach(function (fila) {
    const coincideNombre = normalizar(fila.dataset.nombre).includes(texto);

    // ¿Esta clienta debe dinero? (saldo mayor que 0)
    const debe = Number(fila.dataset.saldo) > 0;

    // Cumple el filtro de deuda si la casilla está apagada, o si está marcada y debe
    const cumpleDeuda = !soloDeuda.checked || debe;

    // Se muestra solo si cumple las dos cosas
    const mostrar = coincideNombre && cumpleDeuda;

    fila.classList.toggle("d-none", !mostrar);
    if (mostrar) {
      visibles++;
    }
  });

  aviso.classList.toggle("d-none", visibles > 0);
}

buscador.addEventListener("input", filtrar);
soloDeuda.addEventListener("change", filtrar);
filtrar();