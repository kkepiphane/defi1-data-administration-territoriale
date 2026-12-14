// Intégration au géoportail : ?header=false masque la carte titre (même convention que analyse.geoportail.gouv.tg).
(function () {
  var params = new URLSearchParams(window.location.search);
  var header = (params.get('header') || '').toLowerCase();
  var sidebar = (params.get('sidebar') || '').toLowerCase();
  var root = document.documentElement;
  if (header === 'false') root.classList.add('embed-hide-header');
  if (sidebar === 'false') root.classList.add('embed-hide-sidebar');
  if (header === 'false' || sidebar === 'false') root.classList.add('embed-mode');
})();
