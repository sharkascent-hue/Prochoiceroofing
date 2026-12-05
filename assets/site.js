/* Pro Choice Roofing — shared behaviour.
   Degrades gracefully: without GSAP or Lenis everything is still visible and usable. */
(function () {
  /* ===== EDIT CONTACT DETAILS HERE (updates every page) ===== */
  var CONFIG = {
    phone: '087 438 5708', phoneHref: 'tel:+353874385708',
    whatsapp: 'https://wa.me/353874385708',
    email: 'prochoiceroofers@gmail.com',
    address: '20 Mount Eustace Crescent, Dublin 15, D15 RY6R',
    // Paste a Web3Forms access key here (free at web3forms.com) to have forms send straight to the inbox.
    // Left blank, forms open the visitor's email app with everything filled in.
    formEndpoint: 'https://api.web3forms.com/submit',
    formKey: '9fb70526-a837-4b5c-90fa-363e09d5e549'
  };
  /* ============================================================ */
  const html = document.documentElement;
  html.classList.add('js');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(pointer: fine)').matches;
  const touch = !fine;
  const G = typeof gsap !== 'undefined';
  const ST = G && typeof ScrollTrigger !== 'undefined';
  if (ST) gsap.registerPlugin(ScrollTrigger);
  if (touch) html.classList.add('touch');
  if (G && ST && !touch && !reduce) html.classList.add('gsap');
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const rand = (a, b) => a + Math.random() * (b - a);

  if (html.classList.contains('intro')) $$('.hero video.bg').forEach(v => v.pause());
  /* phones get the portrait version of the hero video */
  $$('video[data-poster-m]').forEach(v => { if (innerWidth <= 760) v.poster = v.dataset.posterM; });

  /* config fill */
  $$('[data-cfg]').forEach(el => {
    const k = el.dataset.cfg;
    if (k === 'phone') { el.textContent = CONFIG.phone; if (el.tagName === 'A') el.href = CONFIG.phoneHref; }
    else if (k === 'email') { el.textContent = CONFIG.email; if (el.tagName === 'A') el.href = 'mailto:' + CONFIG.email; }
    else if (k === 'year') el.textContent = new Date().getFullYear();
    else if (k in CONFIG) el.textContent = CONFIG[k];
  });
  $$('a[data-href="phone"]').forEach(a => a.href = CONFIG.phoneHref);
  $$('a[data-href="whatsapp"]').forEach(a => a.href = CONFIG.whatsapp);
  $$('a[data-href="email"]').forEach(a => a.href = 'mailto:' + CONFIG.email);

  /* smooth scroll (desktop only) */
  let lenis = null;
  if (!reduce && fine && typeof Lenis !== 'undefined') {
    lenis = new Lenis({ lerp: 0.1, smoothWheel: true });
    if (G) { lenis.on('scroll', () => ST && ScrollTrigger.update()); gsap.ticker.add(t => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0); }
    else { const raf = t => { lenis.raf(t); requestAnimationFrame(raf); }; requestAnimationFrame(raf); }
  }
  const lockScroll = on => { if (lenis) on ? lenis.stop() : lenis.start(); };

  /* header */
  const hdr = $('.hdr');
  const onScroll = () => hdr && hdr.classList.toggle('solid', scrollY > 40);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* mobile menu */
  const burger = $('.burger');
  if (burger) burger.addEventListener('click', () => {
    const open = html.classList.toggle('menu-open');
    burger.setAttribute('aria-expanded', open); lockScroll(open);
  });
  $$('.mnav a').forEach(a => a.addEventListener('click', () => { html.classList.remove('menu-open'); lockScroll(false); }));
  // Services opens as a drop-down in the phone menu
  $$('.mtog').forEach(b => b.addEventListener('click', () => {
    const acc = b.closest('.macc'), open = !acc.classList.contains('open');
    acc.classList.toggle('open', open); b.setAttribute('aria-expanded', String(open));
  }));

  /* phones: floating call/WhatsApp buttons wait until the visitor scrolls, so they never cover the first screen's buttons */
  const fabOn = () => html.classList.toggle('fab-on', scrollY > innerHeight * 0.5);
  addEventListener('scroll', fabOn, { passive: true }); fabOn();

  /* bottom bar "Get a quote": jump to the open form under the headline, or open the drop-down where a page has none */
  $$('[data-quote-hero]').forEach(b => b.addEventListener('click', e => {
    const f = $('.hform');
    if (!f) return;            // the drop-down handler below takes it
    e.preventDefault(); e.stopImmediatePropagation();
    f.scrollIntoView({ behavior: 'smooth', block: 'center' });
    setTimeout(() => { const i = $('input[name=phone]', f); if (i) i.focus({ preventScroll: true }); }, 450);
  }));
  $$('[data-quote-hero]').forEach(b => { if (!$('.hform')) b.setAttribute('data-quote', ''); });

  /* quote panel: drops down from under the header (like vantageroofing.ie) */
  const qd = $('#qdrop');
  const setQ = open => {
    if (!qd) return;
    html.classList.toggle('qdrop-open', open); qd.setAttribute('aria-hidden', String(!open));
    $$('.qbtn').forEach(b => b.setAttribute('aria-expanded', String(open)));
    if (open) { html.classList.remove('menu-open'); if (burger) burger.setAttribute('aria-expanded', 'false'); lockScroll(false); }
    if (open && fine) setTimeout(() => { const f = $('input:not(.hp)', qd); if (f) f.focus({ preventScroll: true }); }, 380);
  };
  $$('[data-quote]').forEach(b => b.addEventListener('click', e => {
    e.preventDefault();
    const sel = qd && $('select[name=service]', qd); if (sel && b.dataset.svc) sel.value = b.dataset.svc;
    setQ(b.classList.contains('qbtn') ? !html.classList.contains('qdrop-open') : true);
  }));
  $$('[data-qclose]').forEach(b => b.addEventListener('click', () => setQ(false)));
  document.addEventListener('click', e => { if (html.classList.contains('qdrop-open') && !e.target.closest('.hdr, [data-quote]')) setQ(false); });
  addEventListener('keydown', e => { if (e.key === 'Escape') { setQ(false); closeLb(); } });
  if (location.hash === '#quote') setQ(true);

  /* job clips play while on screen */
  $$('video[data-autoplay]').forEach(v => new IntersectionObserver(es => es[0].isIntersecting ? v.play().catch(() => {}) : v.pause(), { threshold: 0.25 }).observe(v));

  /* Google Analytics / Ads: lead events, plus the cookie banner that controls consent */
  const track = (name, params) => { if (typeof gtag === 'function') gtag('event', name, params || {}); };
  document.addEventListener('click', e => {
    const a = e.target.closest('a[href]'); if (!a) return;
    const h = a.getAttribute('href');
    if (h.startsWith('tel:')) track('click_to_call', { link_text: a.textContent.trim().slice(0, 40) });
    else if (h.includes('wa.me')) track('whatsapp_click');
    else if (h.startsWith('mailto:')) track('email_click');
  });
  const cc = $('#cc');
  if (cc) {
    let saved = null; try { saved = localStorage.getItem('pcr_consent'); } catch (e) {}
    const choose = yes => {
      try { localStorage.setItem('pcr_consent', yes ? 'yes' : 'no'); } catch (e) {}
      const v = yes ? 'granted' : 'denied';
      if (typeof gtag === 'function') { gtag('consent', 'update', { ad_storage: v, ad_user_data: v, ad_personalization: v, analytics_storage: v }); gtag('set', 'ads_data_redaction', !yes); }
      cc.classList.remove('on'); html.classList.remove('cc-on'); setTimeout(() => { cc.hidden = true; }, 350);
    };
    const show = () => { cc.hidden = false; requestAnimationFrame(() => { cc.classList.add('on'); html.classList.add('cc-on'); }); };
    $$('[data-cc]', cc).forEach(b => b.addEventListener('click', () => choose(b.dataset.cc === 'yes')));
    $$('[data-ccopen]').forEach(a => a.addEventListener('click', e => { e.preventDefault(); show(); }));
    if (saved !== 'yes' && saved !== 'no') { if (window.__intro_done || !$('#loader')) setTimeout(show, 800); else addEventListener('intro:done', () => setTimeout(show, 800), { once: true }); }
  }

  /* forms */
  $$('form[data-form]').forEach(form => {
    const msg = $('.fmsg', form);
    const say = (t, ok) => { if (!msg) return; msg.textContent = t; msg.className = 'fmsg ' + (ok ? 'ok' : 'err'); };
    form.addEventListener('submit', async e => {
      e.preventDefault();
      // Name and phone are a must: block blanks, spaces only and made-up numbers before anything is sent.
      const nameEl = form.elements.name, phoneEl = form.elements.phone, ferr = $('.ferr', form);
      let fullPhone = '';
      if (nameEl && phoneEl) {
        [nameEl, phoneEl].forEach(el => { el.classList.remove('bad'); el.closest('label').classList.remove('bad'); });
        const nm = nameEl.value.trim().replace(/\s+/g, ' ');
        // Irish numbers: +353 is fixed, so we want the 9 digits after it (85 123 4567).
        // Also accept 085 123 4567 or +353 85 123 4567, and 8-digit Dublin landlines (1 234 5678).
        let digits = phoneEl.value.replace(/\D/g, '');
        if (digits.indexOf('00353') === 0) digits = digits.slice(5);
        else if (digits.indexOf('353') === 0 && digits.length > 10) digits = digits.slice(3);
        if (digits.charAt(0) === '0') digits = digits.slice(1);
        const okPhone = (digits.length === 9 || (digits.length === 8 && digits.charAt(0) === '1')) && !/^(\d)\1+$/.test(digits);
        const problem = !/[A-Za-z\u00C0-\u024F]{2,}/.test(nm) ? [nameEl, 'Please enter your name.']
          : !okPhone ? [phoneEl, 'Please enter your 9-digit number after +353, e.g. 85 123 4567.']
          : null;
        if (problem) {
          problem[0].classList.add('bad'); problem[0].closest('label').classList.add('bad');
          if (ferr) { ferr.textContent = problem[1]; ferr.hidden = false; }
          problem[0].focus();
          return;
        }
        if (ferr) ferr.hidden = true;
        nameEl.value = nm;
        const nice = digits.length === 9 ? digits.replace(/^(\d{2})(\d{3})(\d{4})$/, '$1 $2 $3') : digits.replace(/^(\d)(\d{3})(\d{4})$/, '$1 $2 $3');
        phoneEl.value = nice;
        fullPhone = '+353 ' + nice;
      }
      // Email is optional: blank is fine, but if given it must look like a real address.
      const emailEl = form.elements.email;
      if (emailEl) {
        const em = emailEl.value.trim();
        emailEl.classList.remove('bad'); emailEl.closest('label').classList.remove('bad');
        if (em && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em)) {
          emailEl.classList.add('bad'); emailEl.closest('label').classList.add('bad');
          if (ferr) { ferr.textContent = 'Please check your email address, or leave it blank.'; ferr.hidden = false; }
          emailEl.focus();
          return;
        }
        emailEl.value = em;
      }
      let bad = null;
      $$('[required]', form).forEach(f => {
        const ok = f.value.trim() && f.checkValidity();
        f.closest('label').classList.toggle('bad', !ok);
        if (!ok && !bad) bad = f;
      });
      if (bad) { say('Please fill in the highlighted fields.'); bad.focus(); return; }
      if ($('.hp', form) && $('.hp', form).value) return;
      const data = Object.fromEntries(new FormData(form).entries()); delete data.botcheck;
      if (fullPhone) data.phone = fullPhone;
      const subject = 'Website enquiry: ' + [data.service || 'Roofing quote', data.area, data.name || data.phone].filter(Boolean).join(' – ');
      const body = Object.entries(data).filter(([, v]) => v).map(([k, v]) => k.charAt(0).toUpperCase() + k.slice(1) + ': ' + v).join('\n');
      const btn = $('button[type=submit]', form); const label = btn.innerHTML;
      if (CONFIG.formEndpoint && CONFIG.formKey) {
        btn.disabled = true; btn.textContent = 'Sending…';
        try {
          const r = await fetch(CONFIG.formEndpoint, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify({ access_key: CONFIG.formKey, subject, from_name: 'Pro Choice Roofing website', ...data }) });
          const j = await r.json().catch(() => ({}));
          if (!r.ok || j.success === false) throw new Error();
          track('generate_lead', { form: form.dataset.name || (form.closest('#qdrop') ? 'quote drop-down' : (form.querySelector('h3') || {}).textContent || 'form'), service: data.service || '' });
          form.reset(); say('Thanks, we have your request. We aim to respond within 24 hours. If it’s urgent, call ' + CONFIG.phone + '.', true);
        } catch (err) { say('Sorry, that didn’t send. Please call ' + CONFIG.phone + ' or email ' + CONFIG.email + '.'); }
        btn.disabled = false; btn.innerHTML = label;
      } else {
        location.href = 'mailto:' + CONFIG.email + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
        say('Your email app should now open with your details filled in. Just press send. Or call us on ' + CONFIG.phone + '.', true);
      }
    });
    $$('input,select,textarea', form).forEach(f => f.addEventListener('input', () => { f.classList.remove('bad'); if (f.closest('label')) f.closest('label').classList.remove('bad'); if ((f.name === 'name' || f.name === 'phone' || f.name === 'email') && $('.ferr', form)) $('.ferr', form).hidden = true; }));
  });

  /* before / after sliders: drag anywhere on the photo (mouse or finger) */
  $$('.compare').forEach(c => {
    const r = $('input', c);
    const set = v => { r.value = v; c.style.setProperty('--p', v + '%'); };
    r.addEventListener('input', () => set(r.value)); set(r.value);
    let drag = false, sx = 0, sy = 0, lock = null;
    const at = x => { const b = c.getBoundingClientRect(); set(Math.round(Math.min(Math.max((x - b.left) / b.width, 0), 1) * 1000) / 10); };
    c.addEventListener('pointerdown', e => { drag = true; sx = e.clientX; sy = e.clientY; lock = e.pointerType === 'mouse' ? 'x' : null; if (lock) { at(e.clientX); c.setPointerCapture(e.pointerId); } e.preventDefault(); });
    c.addEventListener('pointermove', e => {
      if (!drag) return;
      if (!lock) { const dx = Math.abs(e.clientX - sx), dy = Math.abs(e.clientY - sy); if (dx < 6 && dy < 6) return; lock = dx > dy ? 'x' : 'y'; if (lock === 'x') c.setPointerCapture(e.pointerId); }
      if (lock === 'x') at(e.clientX);
    });
    const end = e => { if (drag && !lock && e.type === 'pointerup') at(e.clientX); drag = false; lock = null; };
    c.addEventListener('pointerup', end); c.addEventListener('pointercancel', end);
  });

  /* photo viewer: tap any photo to see it full size */
  const photos = [...$$('.gal a, .tile').map(a => ({ src: a.href, alt: ($('img', a) || {}).alt || '', el: a })),
    ...$$('.collage img, .ph img').map(img => ({ src: img.currentSrc || img.src, alt: img.alt, el: img }))];
  let lb = $('.lb'), lbI = 0;
  if (photos.length && !lb) {
    lb = document.createElement('div'); lb.className = 'lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-label', 'Photo viewer');
    const ic = d => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="${d}"/></svg>`;
    lb.innerHTML = `<button class="x" aria-label="Close">${ic('M18 6L6 18M6 6l12 12')}</button><button class="pv" aria-label="Previous">${ic('M15 18l-6-6 6-6')}</button><img alt=""><button class="nx" aria-label="Next">${ic('M9 18l6-6-6-6')}</button>`;
    document.body.appendChild(lb);
  }
  function showLb(i) { lbI = (i + photos.length) % photos.length; const im = $('img', lb); im.src = photos[lbI].src; im.alt = photos[lbI].alt; }
  function closeLb() { if (lb && lb.classList.contains('on')) { lb.classList.remove('on'); lockScroll(false); } }
  if (lb && photos.length) {
    photos.forEach((ph, i) => { ph.el.classList.add('zoom'); ph.el.addEventListener('click', e => { e.preventDefault(); showLb(i); lb.classList.add('on'); lockScroll(true); }); });
    $('.x', lb).addEventListener('click', closeLb);
    $('.pv', lb).addEventListener('click', () => showLb(lbI - 1));
    $('.nx', lb).addEventListener('click', () => showLb(lbI + 1));
    lb.addEventListener('click', e => { if (e.target === lb) closeLb(); });
    addEventListener('keydown', e => { if (!lb.classList.contains('on')) return; if (e.key === 'ArrowLeft') showLb(lbI - 1); if (e.key === 'ArrowRight') showLb(lbI + 1); });
    let tx0 = null; lb.addEventListener('touchstart', e => tx0 = e.touches[0].clientX, { passive: true });
    lb.addEventListener('touchend', e => { if (tx0 == null) return; const dx = e.changedTouches[0].clientX - tx0; if (Math.abs(dx) > 50) showLb(lbI + (dx < 0 ? 1 : -1)); tx0 = null; });
  }

  /* rain */
  function rainOn(host, o = {}) {
    if (reduce) return null;
    const cv = document.createElement('canvas'); cv.className = 'rain'; cv.setAttribute('aria-hidden', 'true');
    host.insertBefore(cv, host.firstElementChild ? host.firstElementChild.nextSibling : null);
    const ctx = cv.getContext('2d'); let w, h, drops = [], vis = true, raf;
    const dpr = 1;
    const size = () => { w = cv.clientWidth; h = cv.clientHeight; cv.width = w * dpr; cv.height = h * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const n = Math.round(w * h / 10000 * (o.density || 1)); drops = Array.from({ length: n }, () => ({ x: rand(0, w), y: rand(0, h), l: rand(10, 24), v: rand(9, 16) * (o.speed || 1), a: rand(.08, .28) * (o.alpha || 1) })); };
    size(); let lw = innerWidth; addEventListener('resize', () => { if (innerWidth !== lw) { lw = innerWidth; size(); } }); // ignore the phone toolbar showing/hiding
    const tick = () => {
      ctx.clearRect(0, 0, w, h); ctx.lineWidth = 1;
      for (const d of drops) {
        ctx.strokeStyle = (o.color || 'rgba(170,215,255,') + d.a + ')';
        ctx.beginPath(); ctx.moveTo(d.x, d.y); ctx.lineTo(d.x - d.l * .18, d.y + d.l); ctx.stroke();
        d.y += d.v; d.x -= d.v * .18;
        if (d.y > h) { d.y = -d.l; d.x = rand(0, w * 1.15); }
      }
      if (vis || o.always) raf = requestAnimationFrame(tick);
    };
    if (!o.always) new IntersectionObserver(es => { const was = vis; vis = es[0].isIntersecting; if (vis && !was) raf = requestAnimationFrame(tick); }).observe(host);
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }
  if (!touch && innerWidth > 1020) $$('[data-rain]').forEach(el => rainOn(el)); // desktop only: wasted work on small screens

  /* split headings into words */
  function splitWords(el) {
    if (el.dataset.splitDone) return $$('.w > span', el);
    const walk = node => {
      [...node.childNodes].forEach(n => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(part => {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(' ')); return; }
            const w = document.createElement('span'); w.className = 'w'; w.style.cssText = 'display:inline-block;overflow:hidden;vertical-align:bottom;padding-bottom:.08em;margin-bottom:-.08em';
            const i = document.createElement('span'); i.style.display = 'inline-block'; i.textContent = part;
            w.appendChild(i); frag.appendChild(w);
          });
          node.replaceChild(frag, n);
        } else if (n.nodeType === 1 && !n.classList.contains('w')) walk(n);
      });
    };
    walk(el); el.dataset.splitDone = '1';
    return $$('.w > span', el);
  }

  /* hero entrance */
  let heroDone = false;
  function heroIn() {
    if (heroDone) return; heroDone = true;
    const hero = $('.hero, .phero'); if (!hero) return;
    // the hero video waits until the page has loaded, so it never competes with the first paint
    const play = () => $$('video', hero).forEach(v => v.play().catch(() => {}));
    if (document.readyState === 'complete') setTimeout(play, touch ? 800 : 0);
    else addEventListener('load', () => setTimeout(play, touch ? 800 : 0), { once: true });
    if (!G || reduce) return;
    const tl = gsap.timeline({ defaults: { ease: 'power3.out' } });
    const h = $('h1', hero);
    if (h) { if (touch) tl.from(h, { opacity: 0, y: 26, duration: 0.9, clearProps: 'all' }, 0.1); else tl.from(splitWords(h), { yPercent: 110, duration: 1, stagger: 0.045, clearProps: 'all' }, 0.05); }
    const gb = $('.gbadge', hero); if (gb) tl.from(gb, { opacity: 0, y: -12, scale: 0.96, duration: 0.7, clearProps: 'all' }, 0);
    const eb = $('.eyebrow, .crumb', hero); if (eb) tl.from(eb, { opacity: 0, x: -20, duration: 0.8, clearProps: 'all' }, 0.1);
    const lead = $('.lead', hero); if (lead) tl.from(lead, { opacity: 0, y: 20, duration: 0.9, clearProps: 'all' }, 0.45);
    const btns = $$('.btn-row .btn', hero); if (btns.length) tl.from(btns, { opacity: 0, y: 16, duration: 0.7, stagger: 0.1, clearProps: 'all' }, 0.6);
    const trust = $('.trust', hero); if (trust) tl.from(trust, { opacity: 0, y: 14, duration: 0.8, clearProps: 'all' }, 0.85);
    const vc = $('.vcard', hero); if (vc) tl.from(vc, { opacity: 0, y: 30, scale: 0.96, duration: 1.1, ease: 'power3.out', clearProps: 'all' }, 0.15);
    const fr = $('.vwrap .frame', hero); if (fr) tl.from(fr, { opacity: 0, scale: 1.05, duration: 1, clearProps: 'all' }, 0.9);
    const pill = $('.vwrap .pill', hero); if (pill) tl.from(pill, { opacity: 0, y: 20, scale: 0.92, duration: 0.7, ease: 'back.out(1.6)', clearProps: 'all' }, 1.2);
    const tag = $('.vwrap .tag', hero); if (tag) tl.from(tag, { opacity: 0, x: -14, duration: 0.6, clearProps: 'all' }, 1.1);
    const bg = $('img.bg', hero); if (bg && !touch) tl.from(bg, { scale: 1.12, duration: 1.8, ease: 'power2.out', clearProps: 'transform' }, 0);
    const sc = $('.scroll', hero); if (sc) tl.from(sc, { opacity: 0, duration: 0.8 }, 1.3);
  }

  /* scroll animations */
  function ioFx() {
    const els = $$('[data-reveal]').filter(el => !el.closest('.hero, .phero'));
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return; const el = e.target;
      if (el.dataset.reveal === 'group') [...el.children].forEach((c, i) => { c.style.transitionDelay = (i * 70) + 'ms'; });
      el.classList.add('in'); io.unobserve(el);
    }), { rootMargin: '0px 0px -6% 0px', threshold: 0.01 });
    els.forEach(el => io.observe(el));
    $$('[data-reveal]').filter(el => el.closest('.hero, .phero')).forEach(el => el.classList.add('in'));
  }
  function scrollFx() {
    if (reduce) { $$('[data-reveal]').forEach(el => el.classList.add('in')); return; }
    if (touch || !ST) { ioFx(); return; }
    gsap.defaults({ ease: 'power3.out' });
    $$('[data-reveal]').forEach(el => {
      el.classList.add('in');
      if (el.closest('.hero, .phero')) return;
      if (el.dataset.reveal === 'group') gsap.from(el.children, { y: 44, opacity: 0, duration: 1, stagger: 0.1, clearProps: 'transform,opacity', scrollTrigger: { trigger: el, start: 'top 88%' } });
      else gsap.from(el, { y: 44, opacity: 0, duration: 1, clearProps: 'transform,opacity', scrollTrigger: { trigger: el, start: 'top 90%' } });
    });
    $$('[data-split]').forEach(el => { if (el.closest('.hero, .phero')) return; gsap.from(splitWords(el), { yPercent: 110, duration: 0.9, stagger: 0.03, clearProps: 'all', scrollTrigger: { trigger: el, start: 'top 86%' } }); });
    $$('[data-clip]').forEach(el => {
      const img = $('img', el);
      const tl = gsap.timeline({ scrollTrigger: { trigger: el, start: 'top 85%' } });
      tl.from(el, { y: 50, opacity: 0, duration: 1.1, ease: 'power3.out', clearProps: 'transform,opacity' }, 0);
      if (img) tl.from(img, { scale: 1.12, duration: 1.6, ease: 'power3.out', clearProps: 'transform' }, 0);
    });
    $$('.weather .big').forEach(el => gsap.to(el, { xPercent: -14, ease: 'none', scrollTrigger: { trigger: el.parentElement, start: 'top bottom', end: 'bottom top', scrub: true } }));
    $$('[data-count]').forEach(el => { const n = +el.dataset.count; const o = { v: 0 }; gsap.to(o, { v: n, duration: 1.6, ease: 'power2.out', onUpdate: () => el.textContent = Math.round(o.v), scrollTrigger: { trigger: el, start: 'top 90%' } }); });
  }

  scrollFx();
  // the intro (inlined in the home page) tells us when the page is being revealed
  const afterIntro = () => { heroIn(); if (ST) ScrollTrigger.refresh(); };
  if (!$('#loader') || window.__intro_done) afterIntro();
  else { if (window.__intro_open) heroIn(); else addEventListener('intro:open', heroIn, { once: true }); addEventListener('intro:done', afterIntro, { once: true }); }
})();
