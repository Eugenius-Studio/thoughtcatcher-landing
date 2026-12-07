/* The page is already translated in HTML. This only enhances its language switcher. */
(function () {
  var menu = document.querySelector('.language-menu');
  if (!menu) return;
  var utility = /\/(?:payment-success\.html|payment-cancel\.html|connection\/notion\.html)$/.test(location.pathname);
  function updateLanguageLinks() {
    menu.querySelectorAll('a[hreflang]').forEach(function (link) {
      var url = new URL(link.href);
      url.hash = location.hash;
      // Preserve callback/session state only between equivalent same-origin utility pages.
      if (utility && url.origin === location.origin) url.search = location.search;
      link.href = url.href;
    });
  }
  updateLanguageLinks();
  window.addEventListener('hashchange', updateLanguageLinks);
  document.addEventListener('click', function (event) {
    if (!menu.contains(event.target)) menu.open = false;
  });
  menu.addEventListener('keydown', function (event) {
    if (event.key === 'Escape') {
      menu.open = false;
      menu.querySelector('summary').focus();
    }
  });
}());
