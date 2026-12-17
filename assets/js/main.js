/* Osoul — interaction */
(function () {
  var d = document;

  /* mobile menu */
  var burger = d.getElementById('burger');
  var menu = d.getElementById('mmenu');
  if (burger && menu) {
    burger.addEventListener('click', function () {
      var open = menu.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  /* sticky header shadow */
  var head = d.querySelector('header.site');
  if (head) {
    var onScroll = function () {
      head.classList.toggle('stuck', window.scrollY > 8);
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* reveal on scroll */
  var rv = [].slice.call(d.querySelectorAll('.band, .prow, .model, .pr, .step, .tcard, .stats, .ctaband, .pagehead'));
  rv.forEach(function (el) { el.classList.add('rv'); });
  if (reduce || !('IntersectionObserver' in window)) {
    rv.forEach(function (el) { el.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    rv.forEach(function (el) { io.observe(el); });
  }

  /* counters settle to the exact printed value */
  var counters = [].slice.call(d.querySelectorAll('[data-count]'));
  function settle(el) {
    var raw = el.getAttribute('data-count');
    var m = raw.match(/^([\d.,]+)(.*)$/);
    if (!m) return;
    var target = parseFloat(m[1].replace(/,/g, ''));
    var suffix = m[2] || '';
    var decimals = (m[1].split('.')[1] || '').length;
    var grouped = m[1].indexOf(',') > -1;
    if (reduce) { el.textContent = raw; return; }
    var start = null, dur = 1100;
    function fmt(v) {
      var s = v.toFixed(decimals);
      if (grouped) s = s.replace(/\B(?=(\d{3})+(?!\d))/g, ',');
      return s + suffix;
    }
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / dur, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt(target * eased);
      if (p < 1) requestAnimationFrame(step);
      else el.textContent = raw;
    }
    requestAnimationFrame(step);
    /* safety net: the printed value always lands, even if frames are throttled */
    setTimeout(function () { el.textContent = raw; }, dur + 400);
  }
  if (counters.length) {
    if (reduce || !('IntersectionObserver' in window)) {
      counters.forEach(function (el) { el.textContent = el.getAttribute('data-count'); });
    } else {
      var co = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) { settle(e.target); co.unobserve(e.target); }
        });
      }, { threshold: 0.5 });
      counters.forEach(function (el) { co.observe(el); });
    }
  }

  /* progress bars */
  var bars = [].slice.call(d.querySelectorAll('.pg-bar span'));
  function fillBars() {
    bars.forEach(function (b) {
      var w = b.parentNode.parentNode.querySelector('.pg-head b');
      if (!w) return;
      b.style.width = parseInt(w.textContent, 10) + '%';
    });
  }
  if (bars.length) setTimeout(fillBars, 120);

  /* lead form -> ready WhatsApp message, on device only */
  var form = d.getElementById('lead');
  var preview = d.getElementById('preview');
  var pvtext = d.getElementById('pvtext');
  var ferr = d.getElementById('ferr');
  var copyBtn = d.getElementById('copy');

  /* preselect a project from ?project=slug */
  var params = new URLSearchParams(window.location.search);
  var wanted = params.get('project');
  if (wanted && form) {
    var sel = form.querySelector('select[name="project"]');
    var map = { ruba: 'رُبى', mirsat: 'مِرساة', murabba: 'مُربَّع' };
    if (sel && map[wanted]) sel.value = map[wanted];
  }

  if (form) {
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var f = form.elements;
      var name = (f.name.value || '').trim();
      var phone = (f.phone.value || '').replace(/[^\d]/g, '');
      if (name.length < 3 || phone.length < 10) {
        ferr.hidden = false;
        (name.length < 3 ? f.name : f.phone).focus();
        return;
      }
      ferr.hidden = true;
      var lines = [
        'طلب مكالمة تعريفية — أصول للاستثمار العقاري',
        'الاسم: ' + name,
        'الموبايل: ' + phone,
        'نموذج الاستثمار: ' + f.model.value,
        'الميزانية التقريبية: ' + f.budget.value,
        'المشروع: ' + f.project.value,
        'الوقت المناسب: ' + f.when.value
      ];
      if ((f.note.value || '').trim()) lines.push('ملاحظة: ' + f.note.value.trim());
      lines.push('— رسالة مُجهَّزة من نموذج الموقع (عرض تجريبي)');
      pvtext.textContent = lines.join('\n');
      preview.hidden = false;
      preview.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' });
    });
  }

  if (copyBtn) {
    copyBtn.addEventListener('click', function () {
      var text = pvtext.textContent;
      var done = function () {
        copyBtn.textContent = 'تم النسخ';
        setTimeout(function () { copyBtn.textContent = 'نسخ'; }, 1800);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done, function () {});
      } else {
        var ta = d.createElement('textarea');
        ta.value = text; d.body.appendChild(ta); ta.select();
        try { d.execCommand('copy'); done(); } catch (e) {}
        d.body.removeChild(ta);
      }
    });
  }
})();
