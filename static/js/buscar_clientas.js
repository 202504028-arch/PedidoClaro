const buscador = document.getElementById("buscador");
const filas = document.querySelectorAll("#lista-clientas li");
const aviso = document.getElementById("sin-resultados");

buscador.addEventListener("input", function () {
  // Lo escrito, sin espacios sobrantes y en minúsculas
  const texto = buscador.value.trim().toLowerCase();
  let visibles = 0;

  filas.forEach(function (fila) {
    const nombre = fila.dataset.nombre.toLowerCase();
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