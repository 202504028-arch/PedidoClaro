const dialogo = document.getElementById("confirmar-eliminar");
const formulario = document.getElementById("form-eliminar");
const textoMonto = document.getElementById("eliminar-monto");
const textoFecha = document.getElementById("eliminar-fecha");

document.querySelectorAll(".boton-eliminar").forEach(function (boton) {
  boton.addEventListener("click", function () {
    // La dirección de eliminar de ESTE abono va al formulario
    formulario.action = boton.dataset.url;

    // Muestra el monto y la fecha de este abono en el cuadro
    textoMonto.textContent = boton.dataset.monto;
    textoFecha.textContent = boton.dataset.fecha;

    // Abre el cuadro
    dialogo.showModal();
  });
});

document.getElementById("cancelar-eliminar").addEventListener("click", function () {
  // Cierra el cuadro sin hacer nada
  dialogo.close();
});