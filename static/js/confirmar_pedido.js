const dialogo = document.getElementById("confirmar-eliminar-pedido");
const formulario = document.getElementById("form-eliminar-pedido");
const textoFecha = document.getElementById("eliminar-pedido-fecha");
const textoTotal = document.getElementById("eliminar-pedido-total");

document.querySelectorAll(".boton-eliminar-pedido").forEach(function (boton) {
  boton.addEventListener("click", function () {
    formulario.action = boton.dataset.url;
    textoFecha.textContent = boton.dataset.fecha;
    textoTotal.textContent = boton.dataset.total;
    dialogo.showModal();
  });
});

document
  .getElementById("cancelar-eliminar-pedido")
  .addEventListener("click", function () {
    dialogo.close();
  });