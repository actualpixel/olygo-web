/* Applies saved theme before first paint (loaded in <head>, CSP-safe).
   App mode: the Olygo mobile app opens legal pages with ?app=1 (optional &theme=dark|light).
   That hides the site header and footer so the page reads as an in-app screen. */
(function () {
  var root = document.documentElement;
  var params;
  try { params = new URLSearchParams(window.location.search); } catch (e) { params = null; }
  var inApp = !!params && params.get('app') === '1';
  var forced = params && params.get('theme');
  if (inApp) root.classList.add('in-app');
  if (inApp && (forced === 'light' || forced === 'dark')) {
    root.setAttribute('data-theme', forced);
  } else {
    try {
      var t = localStorage.getItem('olygo-theme');
      if (t === 'light' || t === 'dark') root.setAttribute('data-theme', t);
    } catch (e) { /* storage unavailable */ }
  }
  root.classList.remove('no-js');
})();
