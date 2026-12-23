const buscador = document.getElementById("buscador");
const filas = document.querySelectorAll("#lista-clientas li");
const aviso = document.getElementById("sin-resultados");

function normalizar(texto) {
  return texto.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
}

buscador.addEventListener("input", function () {
  // Lo escrito, sin espacios sobrantes y en minúsculas
 const texto = normalizar(buscador.value.trim());
  let visibles = 0;

  filas.forEach(function (fila) {
    const nombre = normalizar(fila.dataset.nombre);
    const coincide = nombre.includes(texto);

    // Oculta la fila si NO coincide
    fila.classList.toggle("d-none", !coincide);

    if (coincide) {
      visibles++;
    }
  });

  // El aviso se oculta si quedó al menos una fila visible
  aviso.classList.toggle("d-none", visibles > 0);
});