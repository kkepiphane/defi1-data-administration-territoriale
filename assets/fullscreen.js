// Bouton plein écran : l'icône passe de « agrandir » à « réduire » en plein écran, et revient à « agrandir » en
// sortie, y compris quand on quitte avec la touche Échap.
document.addEventListener('fullscreenchange', function () {
  var btn = document.getElementById('btn-fullscreen');
  if (!btn) return;
  var on = !!document.fullscreenElement;
  var icon = btn.querySelector('i');
  if (icon) icon.className = 'fa-solid ' + (on ? 'fa-compress' : 'fa-expand');
  btn.title = on ? 'Quitter le plein écran' : 'Plein écran';
  btn.setAttribute('aria-label', btn.title);
});
