// Cloudflare Web Analytics: cuenta visitas y páginas vistas de docs.gdilatam.com.
// Sin cookies y sin datos personales, por eso no hace falta cartel de consentimiento.
// El token no es secreto: Cloudflare lo publica en la página por diseño.
// Los números se ven en el panel de Cloudflare › Analytics & Logs › Web Analytics.
(function () {
  var TOKEN = "__CF_BEACON_TOKEN__";
  if (window.location.hostname !== "docs.gdilatam.com") return; // no medir pruebas locales
  var s = document.createElement("script");
  s.defer = true;
  s.src = "https://static.cloudflareinsights.com/beacon.min.js";
  // spa: true cuenta cada página aunque Material navegue sin recargar (navigation.instant).
  s.setAttribute("data-cf-beacon", JSON.stringify({ token: TOKEN, spa: true }));
  document.head.appendChild(s);
})();
