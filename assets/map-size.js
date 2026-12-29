// Taille réelle de la carte : le serveur s'en sert pour cadrer le Togo en entier, quel que soit l'écran.
window.mapSize = function () {
  var el = document.getElementById('g-map');
  if (!el || !el.clientHeight) return null;
  return [Math.round(el.clientWidth / 20) * 20, Math.round(el.clientHeight / 20) * 20];
};
(function () {
  var timer = null;
  var last = '';
  window.addEventListener('resize', function () {
    clearTimeout(timer);
    timer = setTimeout(function () {
      var size = window.mapSize();
      if (!size || String(size) === last) return;
      last = String(size);
      window.dash_clientside.set_props('map-size', { data: size });
    }, 300);
  });
})();
