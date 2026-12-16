// Shared by the static pages. Previews must never load Google's production tag.
(() => {
  'use strict';
  if (location.origin !== 'https://blurts.app') {
    window.gtag = () => {};
    return;
  }

  const tagId = 'G-9QP1NHP4F2';
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { window.dataLayer.push(arguments); };
  window.gtag('js', new Date());
  window.gtag('config', tagId);
  const script = document.createElement('script');
  script.async = true;
  script.src = 'https://www.googletagmanager.com/gtag/js?id=' + tagId;
  document.head.appendChild(script);

  function placement(link) {
    if (link.closest('.site-nav, nav')) return 'navigation';
    if (link.closest('.hero')) return 'hero';
    if (link.closest('#start')) return 'home_close';
    if (link.closest('.article-cta, .download-cta')) return 'article_end';
    if (link.closest('.related')) return 'related';
    if (link.closest('.article-body, .post-content')) return 'article_body';
    if (link.closest('footer')) return 'footer';
    return 'content';
  }

  function trackLink(event) {
    if (event.defaultPrevented || (event.type === 'auxclick' && event.button !== 1)) return;
    const link = event.target.closest?.('a[href]');
    if (!link) return;
    const url = new URL(link.href, location.href);
    // Use published page metadata. Never include a query string, input or link text.
    const canonical = document.querySelector('link[rel="canonical"]')?.href;
    const article = canonical?.match(/\/blog\/([a-z0-9-]+)\.html$/)?.[1];
    const params = {placement: placement(link), page_language: document.documentElement.lang};
    if (article) params.article_slug = article;

    if (url.origin === 'https://apps.apple.com' && /\/id6759391044\/?$/.test(url.pathname)) {
      window.gtag('event', 'app_store_click', {...params, store_platform: 'ios'});
    } else if (url.origin === 'https://play.google.com' && url.pathname === '/store/apps/details'
               && url.searchParams.get('id') === 'com.blurts.app') {
      window.gtag('event', 'google_play_click', {...params, store_platform: 'android'});
    } else if (url.origin === location.origin) {
      if (url.hash === '#start') {
        window.gtag('event', 'get_blurts_click', params);
      } else if (article) {
        const guide = link.closest('[data-product-link]')?.dataset.productLink;
        if (guide && url.pathname.endsWith('/blog/' + guide + '.html')) {
          window.gtag('event', 'article_product_click', {...params, product_guide: guide});
        } else if (link.closest('.voice-more') && /^\/(?:[a-z]{2}(?:-[A-Z]{2})?\/)?$/.test(url.pathname) && !url.hash) {
          window.gtag('event', 'article_product_click', {...params, product_guide: 'homepage'});
        } else if (link.closest('.related')) {
          const destination = url.pathname.match(/\/blog\/(voice-to-tasks|shared-grocery-list|(?:notion|google-tasks|microsoft-planner)-integration)\.html$/);
          if (destination) window.gtag('event', 'article_product_click', {...params, product_guide: destination[1]});
        }
      }
    }
  }
  document.addEventListener('click', trackLink);
  document.addEventListener('auxclick', trackLink);
})();
