 const buscador = document.getElementById("buscador");
const filas = document.querySelectorAll("#lista-productos li");
const sinResultados = document.getElementById("sin-resultados");

function normalizar(texto) {
  return texto
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase();
}

function filtrar() {
  const texto = normalizar(buscador.value.trim());
  let visibles = 0;

  filas.forEach(function (fila) {
    const coincide = normalizar(fila.dataset.busqueda).includes(texto);
    fila.classList.toggle("d-none", !coincide);
    if (coincide) {
      visibles++;
    }
  });

  sinResultados.classList.toggle("d-none", visibles > 0);
}

buscador.addEventListener("input", filtrar);