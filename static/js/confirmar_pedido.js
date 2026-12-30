const dialogoPedido = document.getElementById("confirmar-eliminar-pedido");
const formularioPedido = document.getElementById("form-eliminar-pedido");
const textoFechaPedido = document.getElementById("eliminar-pedido-fecha");
const textoTotalPedido = document.getElementById("eliminar-pedido-total");

document.querySelectorAll(".boton-eliminar-pedido").forEach(function (boton) {
  boton.addEventListener("click", function () {
    formularioPedido.action = boton.dataset.url;
    textoFechaPedido.textContent = boton.dataset.fecha;
    textoTotalPedido.textContent = boton.dataset.total;
    dialogoPedido.showModal();
  });
});

document
  .getElementById("cancelar-eliminar-pedido")
  .addEventListener("click", function () {
    dialogoPedido.close();
  });