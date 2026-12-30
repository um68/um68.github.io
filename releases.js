// The one place for what isn't released yet. Loaded on every page where the note belongs.
// An app is released: take its line out of `soon`. All new versions are out: set `note` to ''.
(function () {
  var note = 'Some pictures, videos and features on this page belong to new versions that aren’t out yet. They’re coming soon as free updates.';
  var soon = {
    '6851394803': 'Mancala & Oware',
    '6851395753': 'Viking Chess: Hnefatafl & More',
    '6851394474': 'Dots & Boxes: Hex & More',
    '579759530': 'Christmas Puzzle Scrambler',
    '582445031': 'Christmas Slide Puzzle'
  };
  if (note) {
    var p = document.createElement('p');
    p.className = 'release-note'; p.textContent = note;
    document.currentScript.before(p);
  }
  // No links to apps that aren't in the App Store: "Soon" instead of "View".
  function mark() {
    document.querySelectorAll('a[href*="apps.apple.com/app/id"]').forEach(function (a) {
      var id = a.href.match(/id(\d+)/)[1];
      if (!soon[id]) return;
      a.removeAttribute('href');
      a.setAttribute('aria-label', soon[id] + ', coming soon');
      if (a.title) a.title += ' (coming soon)';
      var get = a.matches('.get') ? a : a.querySelector('.get');
      if (get) { get.textContent = 'Soon'; get.classList.add('soon'); }
    });
  }
  document.addEventListener('DOMContentLoaded', function () {
    mark();
    // The demo pages exchange the text below the video.
    var about = document.querySelector('.player .about');
    if (about) new MutationObserver(mark).observe(about, { childList: true, subtree: true });
  });
})();
