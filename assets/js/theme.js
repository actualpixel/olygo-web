/* Applies the layout and theme before first paint (loaded in <head>, CSP-safe). */
(function () {
  var root = document.documentElement;
  var params;
  try { params = new URLSearchParams(window.location.search); } catch (e) { params = null; }
  var policyPath = /^\/(?:(?:privacy|terms|community-guidelines|safety|grievance|child-safety|delete-account)\.html|policies\/(?:privacy|terms|community-guidelines|safety|grievance|child-safety|delete-account)\/[A-Za-z0-9][A-Za-z0-9._-]{0,79}\.html)$/;
  var embed = params ? params.getAll('embed') : [];
  var embedded = policyPath.test(window.location.pathname) && embed.length === 1 && embed[0] === 'true';
  var forced = embedded && params.get('theme');
  var hasForcedTheme = forced === 'light' || forced === 'dark';

  if (embedded) {
    root.classList.add('policy-embedded');
    document.addEventListener('DOMContentLoaded', function () {
      document.querySelectorAll('main a[href]:not([href^="#"])').forEach(function (link) {
        var target = new URL(link.href);
        if (target.origin !== window.location.origin || !policyPath.test(target.pathname)) return;
        target.searchParams.set('embed', 'true');
        if (hasForcedTheme) target.searchParams.set('theme', forced);
        link.href = target.href;
      });
    });
  }

  if (hasForcedTheme) {
    root.setAttribute('data-theme', forced);
  } else {
    try {
      var t = localStorage.getItem('olygo-theme');
      if (t === 'light' || t === 'dark') root.setAttribute('data-theme', t);
    } catch (e) { /* storage unavailable */ }
  }
  root.classList.remove('no-js');
})();
