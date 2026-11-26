/* Tarjeta digital · Crecer Psicología
   1) Botón "Compartir": usa el menú nativo del celular; si no existe, copia el link.
   2) Eventos en dataLayer (GTM) para medir clics por tarjeta y por acción.
   El evento "Contact" del píxel de Meta ya se dispara por el clic a wa.me
   que tiene configurado GTM; esto suma detalle, no lo reemplaza. */
(function () {
  var tarjeta = document.body.getAttribute('data-tarjeta') || 'tarjeta';
  window.dataLayer = window.dataLayer || [];

  function medir(accion) {
    window.dataLayer.push({ event: 'tarjeta_click', tarjeta: tarjeta, accion: accion });
  }

  document.querySelectorAll('[data-accion]').forEach(function (el) {
    el.addEventListener('click', function () { medir(el.getAttribute('data-accion')); });
  });

  var compartir = document.getElementById('compartir');
  if (!compartir) return;
  var etiqueta = compartir.querySelector('span');
  var original = etiqueta.textContent;

  compartir.addEventListener('click', function () {
    // Link limpio, sin parámetros de seguimiento del que la abrió.
    var url = location.origin + location.pathname;
    var datos = {
      title: document.title,
      text: compartir.getAttribute('data-texto') || document.title,
      url: url
    };
    if (navigator.share) {
      navigator.share(datos).catch(function () {});
      return;
    }
    var listo = function () {
      etiqueta.textContent = 'Link copiado';
      setTimeout(function () { etiqueta.textContent = original; }, 2200);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(url).then(listo, function () { window.prompt('Copiá este link:', url); });
    } else {
      window.prompt('Copiá este link:', url);
    }
  });
})();
