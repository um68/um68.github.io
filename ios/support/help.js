// Support pages: one open answer at a time, links to single answers, "Show all", search. The pages also work without it.
(function () {
  var all = [].slice, body = document.body, page = document.querySelector('.page'), results = document.querySelector('.results'),
      input = document.querySelector('.search input'), old = document.title;
  body.classList.add('js');

  // One answer at a time. An open one above closes: the tapped question stays where the finger is.
  document.addEventListener('click', function (e) {
    var summary = e.target.closest('summary');
    if (summary) {
      var item = summary.parentNode, top = summary.getBoundingClientRect().top, opens = !item.open;
      e.preventDefault();
      document.querySelectorAll('.qa[open]').forEach(function (d) { if (d !== item) d.open = false; });
      item.open = opens;
      window.scrollBy(0, summary.getBoundingClientRect().top - top);
      if (!item.closest('.results')) history.replaceState(null, '', opens ? '#' + item.id : location.pathname);
      return;
    }
    var more = e.target.closest('.show-all');
    if (more) { showAll(more.parentNode); return; }
    var copy = e.target.closest('[data-copy]');
    if (copy) {
      var label = copy.querySelector('span'), before = label.textContent;
      navigator.clipboard.writeText(copy.dataset.copy).then(function () { label.textContent = 'Copied'; }, function () { label.textContent = copy.dataset.copy; });
      setTimeout(function () { label.textContent = before; }, 2500);
      return;
    }
    var link = e.target.closest('a[href^="#"]');
    if (link && link.hash === location.hash) { e.preventDefault(); show(); }
  });

  function showAll(list) { list.classList.add('all'); }

  // A link to one answer opens it.
  function show() {
    var item = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (!item) return;
    if (item.matches('.qa')) {
      if (item.matches('.extra')) showAll(item.parentNode);
      document.querySelectorAll('.qa[open]').forEach(function (d) { if (d !== item) d.open = false; });
      item.open = true;
    }
    item.scrollIntoView({ block: 'start' });
  }
  window.addEventListener('hashchange', show);
  show();

  // Under every answer: its own link, to send to somebody.
  page.querySelectorAll('.qa .answer').forEach(function (a) {
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'copy-link'; b.dataset.copy = location.origin + location.pathname + '#' + a.parentNode.id;
    b.innerHTML = '<span>Copy link to this answer</span>';
    a.append(b);
  });

  // The chosen app in view in the side panel, without moving the page
  var side = document.querySelector('.side'), here = side.querySelector('[aria-current]');
  if (here && here.offsetTop > side.clientHeight - 80) side.scrollTop = here.offsetTop - side.clientHeight / 2;

  // Search: the texts are loaded when somebody starts to type.
  var loading;
  function load() {
    return loading = loading || new Promise(function (done) {
      var s = document.createElement('script'); s.src = 'search.js'; s.onload = done; document.head.append(s);
    });
  }
  function plain(html) { return html.replace(/<[^>]+>/g, ' ').toLowerCase(); }
  function find(text) {
    var skip = /^(the|a|an|is|it|i|my|to|do|does|how|what|why|can|in|on|of|and|for|me|with|when|where|are|t|s|app)$/,
        terms = text.toLowerCase().replace(/[’']/g, "'").split(/[^\p{L}\p{N}']+/u).filter(Boolean), useful = terms.filter(function (t) { return !skip.test(t); });
    if (useful.length) terms = useful;
    window.FAQ.forEach(function (f) { f.p = f.p || { q: plain(f.q), a: plain(f.a), t: f.t.toLowerCase() }; });
    var looks = terms.map(function (t) {
      // "notifications" also finds "notification"; a rare word says more than one that is everywhere
      var start = new RegExp('(^|[^\\p{L}])' + (t.length > 4 ? t.replace(/(ies|es|s|ing|ed)$/, '') : t), 'u');
      var many = window.FAQ.filter(function (f) { return start.test(f.p.q) || start.test(f.w) || start.test(f.p.a); }).length;
      return { start: start, weight: Math.log(1 + window.FAQ.length / (1 + many)) };
    });
    return window.FAQ.map(function (f) {
      var hits = 0, score = 0;
      looks.forEach(function (look) {
        var best = 0, start = look.start;
        if (start.test(f.p.q)) best = 6;
        if (start.test(f.w)) best = Math.max(best, 5);
        if (start.test(f.p.t)) best = Math.max(best, 3);
        if (!best && start.test(f.p.a)) best = 1;
        if (best) hits++;
        score += best * look.weight;
      });
      return { f: f, hits: hits, score: score + hits * 5 };
    }).filter(function (r) { return r.hits && r.hits >= Math.ceil(terms.length / 2); })
      .sort(function (a, b) { return b.score - a.score; }).slice(0, 12);
  }
  input.addEventListener('focus', load);
  input.addEventListener('input', function () {
    var text = input.value.trim();
    if (!text) { body.classList.remove('searching'); results.hidden = true; return; }
    load().then(function () {
      if (input.value.trim() !== text) return;
      var list = find(text);
      results.innerHTML = '<h2>' + (list.length ? 'Answers' : 'Nothing found') + '</h2>' + (list.length
        ? '<div class="group faq">' + list.map(function (r) {
            return '<details class="qa"><summary><span>' + r.f.q + '<small>' + r.f.t.replace(/&/g, '&amp;') + '</small></span></summary><div class="answer">' + r.f.a + '<p><a href="' + r.f.u + '">More about this</a></p></div></details>';
          }).join('') + '</div>'
        : '<p class="lead">Try another word, for example <em>sound</em>, <em>restore</em> or <em>invitation</em>. Or <a href="contact.html">write to me</a>.</p>');
      results.hidden = false; body.classList.add('searching');
    });
  });
  results.addEventListener('click', function (e) {
    // To an answer on this very page: the search is over.
    var a = e.target.closest('a[href]');
    if (a && a.hash && a.pathname === location.pathname) { input.value = ''; body.classList.remove('searching'); results.hidden = true; setTimeout(show); }
  });
})();
