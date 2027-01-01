/* swiro marketing site. No dependencies. The two demos run the product's own Go
   code (assets/demo/swiro.wasm, built by src/build-demo.sh). */
(() => {
  const here = new URL('.', document.currentScript.src).href  // the assets folder, wherever the site is served from
  const $ = (s, c = document) => c.querySelector(s)
  const $$ = (s, c = document) => [...c.querySelectorAll(s)]
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches
  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n }

  /* menu */
  const menu = $('.menu-btn')
  menu?.addEventListener('click', () => menu.setAttribute('aria-expanded', String(document.body.classList.toggle('menu-open'))))
  addEventListener('keydown', e => { if (e.key === 'Escape' && document.body.classList.contains('menu-open') && !$('.drop-menu[open]')) { menu.click(); menu.focus() } })

  const drops = $$('.drop-menu'), shut = but => drops.forEach(d => { if (d !== but) d.open = false })
  drops.forEach(d => d.addEventListener('toggle', () => { if (d.open) shut(d) }))
  addEventListener('click', e => { if (!e.target.closest('.drop-menu')) shut() })
  addEventListener('keydown', e => { const d = e.key === 'Escape' && drops.find(x => x.open); if (d) { shut(); $('summary', d).focus() } })

  /* engine: loaded the first time someone reaches for a demo, or when the page goes quiet */
  let engine
  const script = src => new Promise((ok, no) => { const s = el('script'); s.src = src; s.onload = ok; s.onerror = no; document.head.append(s) })
  const load = () => engine ||= (async () => {
    await script(here + 'demo/wasm_exec.js')
    const go = new Go()
    const res = await fetch(here + 'demo/swiro.wasm')
    if (!res.ok) throw new Error('demo did not load')
    const { instance } = await WebAssembly.instantiate(await res.arrayBuffer(), go.importObject)
    go.run(instance)
  })().catch(e => { engine = null; throw e })

  /* ── workout ── */
  const ZONES = ['REC', 'EN1', 'EN2', 'EN3', 'SP1', 'SP2', 'SP3']
  const ZONE_NAME = { REC: 'Easy', EN1: 'Aerobic', EN2: 'Threshold', EN3: 'VO2', SP1: 'Race pace', SP2: 'Lactate', SP3: 'Sprint', none: 'No zone' }
  const STROKE = { free: 'free', back: 'back', breast: 'breast', fly: 'fly', im: 'IM', choice: 'choice', kick: 'kick', pull: 'pull', drill: 'drill' }
  const GEAR = { pull_buoy: 'pull buoy', drag_suit: 'drag suit', tempo_trainer: 'tempo trainer' }
  const KIND = { warmup: 'Warmup', pre_set: 'Pre-set', main: 'Main set', kick: 'Kick', pull: 'Pull', drill: 'Drill', cooldown: 'Cooldown', custom: 'Set' }
  const clock = s => s >= 60 ? `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}` : `:${String(s).padStart(2, '0')}`

  const setRow = (s, pad) => {
    const row = el('li', pad ? 'set in-round' : 'set')
    const what = el('span', 'what')
    what.append(el('b', '', `${s.repeats > 1 ? s.repeats + ' × ' : ''}${s.distance}${s.stroke ? ' ' + STROKE[s.stroke] : ''}`))
    const extra = [s.notes, s.equipment?.length && 'with ' + s.equipment.map(g => GEAR[g] || g).join(' and ')].filter(Boolean).join(', ')
    if (extra) what.append(' ', el('small', '', extra))
    row.append(what)
    if (s.zone) { const z = el('span', 'zone', ZONE_NAME[s.zone]); z.dataset.z = s.zone; row.append(z) }
    row.append(el('span', 'when', s.interval_seconds ? 'on ' + clock(s.interval_seconds) : s.rest_seconds ? clock(s.rest_seconds) + ' rest' : ''))
    return row
  }
  const addSets = (list, sets, pad) => sets.forEach(s => {
    if (!s.sets?.length) return list.append(setRow(s, pad))
    const head = el('li', 'round'); head.append(el('b', '', `${s.repeats} rounds of`))
    if (s.rest_seconds) head.append(el('span', 'when', clock(s.rest_seconds) + ' rest'))
    list.append(head); addSets(list, s.sets, true)
  })
  /* one entry per pool length, in the order they are swum */
  const lengths = (sets, pool, zone = '') => sets.flatMap(s => {
    const z = s.zone || zone
    const once = s.sets?.length ? lengths(s.sets, pool, z) : Array(Math.max(1, Math.round(s.distance / pool))).fill(z || 'none')
    return Array(s.repeats || 1).fill(once).flat()
  })

  $$('[data-workout]').forEach(box => {
    const text = $('textarea', box), out = $('.result', box), strip = $('.strip', box), key = $('.zone-key', box)
    const total = $('[data-total]', box), meta = $('[data-meta]', box), errs = $('.errors', box), sets = $('.sets', box)
    let shown = 0, raf
    const count = to => {
      cancelAnimationFrame(raf)
      if (still) { total.textContent = to.toLocaleString('en-US'); shown = to; return }
      const from = shown, t0 = performance.now()
      const f = t => { const k = Math.min(1, (t - t0) / 350); shown = Math.round(from + (to - from) * (1 - (1 - k) ** 3)); total.textContent = shown.toLocaleString('en-US'); if (k < 1) raf = requestAnimationFrame(f) }
      raf = requestAnimationFrame(f)
    }
    const draw = r => {
      const course = $('input[name=course]:checked', box).value, unit = r.totals.unit === 'm' ? 'meters' : 'yards'
      count(r.totals.distance)
      const min = Math.round(r.totals.estimated_seconds / 60)
      meta.textContent = `${unit}, ${r.totals.lengths} lengths` + (min ? `, about ${min} minutes` : '')
      sets.replaceChildren(...(r.sections || []).map((s, i) => {
        const sec = el('section'), h = el('h3', '', s.title || KIND[s.kind] || 'Set')
        h.append(el('span', '', r.totals.by_section[i].distance.toLocaleString('en-US')))
        const ul = el('ul'); addSets(ul, s.sets || []); sec.append(h, ul); return sec
      }))
      errs.replaceChildren(...(r.errors || []).map(e => el('li', '', `Line ${e.line}, “${e.text}”: ${e.message}`)))
      const swum = lengths((r.sections || []).flatMap(s => s.sets || []), course === 'LCM' ? 50 : 25).slice(0, 800)
      // Neighbouring lengths at the same effort are one block, as wide as its share of the practice.
      const runs = []
      swum.forEach(z => { const r = runs.at(-1); if (r && r.z === z) r.n++; else runs.push({ z, n: 1 }) })
      strip.replaceChildren(...runs.map(({ z, n }) => { const i = el('i'); i.dataset.z = z; i.style.flexGrow = n; return i }))
      if (key) key.replaceChildren(...[...ZONES, 'none'].filter(z => swum.includes(z)).map(z => { const k = el('span', '', ZONE_NAME[z]); k.dataset.z = z; return k }))
    }
    let asked = 0
    const parse = async () => {
      const mine = ++asked
      try { await load() } catch { errs.replaceChildren(el('li', '', 'The demo didn’t load. Check your connection and type again.')); return }
      if (mine !== asked) return
      draw(JSON.parse(swiroWorkout(text.value, $('input[name=course]:checked', box).value)))
    }
    shown = JSON.parse($('script[type="application/json"]', box).textContent).totals.distance
    draw(JSON.parse($('script[type="application/json"]', box).textContent))
    text.addEventListener('input', parse)
    $$('input[name=course]', box).forEach(i => i.addEventListener('change', parse))
    box.addEventListener('pointerenter', () => load().catch(() => {}), { once: true })
    text.addEventListener('focus', () => load().catch(() => {}), { once: true })
    $$('[data-fill]', box).forEach(b => b.addEventListener('click', () => {
      text.value = b.dataset.fill; parse(); if (!b.dataset.fill) text.focus()
    }))
  })

  /* ── meet file ── */
  const day = iso => new Date(iso).toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric', timeZone: 'UTC' })
  const hour = t => { if (!t) return ''; let [h, m] = t.split(':').map(Number); return `${h % 12 || 12}:${String(m).padStart(2, '0')} ${h < 12 ? 'AM' : 'PM'}` }
  const MSTROKE = { free: 'Free', back: 'Back', breast: 'Breast', fly: 'Fly', im: 'IM', free_relay: 'Free Relay', medley_relay: 'Medley Relay' }
  $$('[data-meet]').forEach(box => {
    const input = $('input[type=file]', box), drop = $('.drop', box), msg = $('.meet-msg', box), view = $('.meet-view', box)
    const age = $('[name=age]', box), list = $('.events', box), tally = $('.tally', box)
    let meet
    const ok = e => {
      const a = +age.value, g = $('[name=sex]:checked', box).value
      return (e.Gender === g || e.Gender === 'X') && (!e.MinAge || a >= e.MinAge) && (!e.MaxAge || a <= e.MaxAge)
    }
    const filter = () => {
      if (!meet) return
      const g = $('[name=sex]:checked', box).value === 'F' ? 'girl' : 'boy', hit = meet.Events.filter(ok)
      $('output', box).textContent = age.value
      tally.textContent = `${/^(8|11|18)$/.test(age.value) ? 'An' : 'A'} ${age.value}-year-old ${g} can swim ${hit.length} of the ${meet.Events.length} events.`
      const by = new Map(); hit.forEach(e => by.set(e.SessionNumber, [...(by.get(e.SessionNumber) || []), e]))
      list.replaceChildren(...[...by].map(([n, es]) => {
        const s = (meet.Sessions || []).find(x => x.SessionNumber === n), sec = el('section')
        sec.append(el('h4', '', s ? [s.SessionDate && day(s.SessionDate), hour(s.StartTime)].filter(Boolean).join(', ') : 'Events'))
        const ul = el('ul')
        es.forEach(e => { const li = el('li'); li.append(el('span', 'num', e.EventNumber), el('b', '', `${e.Distance} ${MSTROKE[e.Stroke] || e.Stroke}`), el('span', 'fee', e.EntryFeeCents ? '$' + (e.EntryFeeCents / 100).toFixed(2) : '')); ul.append(li) })
        sec.append(ul); return sec
      }))
    }
    const read = async files => {
      msg.textContent = 'Reading the file…'
      try {
        await load()
        const args = []
        for (const f of files) { if (f.size > 25e6) throw new Error('big'); args.push(f.name, new Uint8Array(await f.arrayBuffer())) }
        const r = JSON.parse(swiroMeet(...args))
        if (r.error || !r.meet?.Events?.length) { msg.textContent = 'That isn’t a meet event file. Look for one ending in .hyv or .ev3, or the .zip the host sent.'; return }
        meet = r.meet; msg.textContent = ''
        $('.meet-name', box).textContent = meet.MeetName || files[0].name
        $('.meet-info', box).textContent = [meet.Location, meet.MeetStartDate && day(meet.MeetStartDate), `${meet.Events.length} events`].filter(Boolean).join(', ')
        view.hidden = false; box.classList.add('has-meet'); filter()
      } catch (e) { msg.textContent = e.message === 'big' ? 'That file is over 25 MB. Meet event files are usually much smaller.' : 'The demo didn’t load. Check your connection and try again.' }
    }
    const sample = async () => read([new File([await (await fetch(here + 'demo/redwood-winter-invitational.ev3')).arrayBuffer()], 'redwood-winter-invitational.ev3')]).catch(() => {})
    input.addEventListener('change', () => { if (input.files.length) read([...input.files]); input.value = '' })
    $('[data-sample]', box).addEventListener('click', () => sample().catch(() => { msg.textContent = 'The sample didn’t load. Try again.' }))
    ;['dragenter', 'dragover'].forEach(t => box.addEventListener(t, e => { e.preventDefault(); drop.classList.add('over') }))
    ;['dragleave', 'drop'].forEach(t => box.addEventListener(t, e => { e.preventDefault(); drop.classList.remove('over') }))
    box.addEventListener('drop', e => { if (e.dataTransfer.files.length) read([...e.dataTransfer.files]) })
    box.addEventListener('input', filter)
    /* open the sample as the section comes near, so there is something to play with */
    new IntersectionObserver((en, ob) => { if (en.some(x => x.isIntersecting)) { ob.disconnect(); if (!meet) sample().catch(() => { msg.textContent = '' }) } }, { rootMargin: '300px' }).observe(box)
  })

  /* ── recordings: play in view, pause out of it, always stoppable ── */
  $$('.clip').forEach(c => {
    const v = $('video', c), b = $('button', c), bar = $('.bar i', c)
    new IntersectionObserver((en, ob) => { if (en.some(x => x.isIntersecting)) { ob.disconnect(); v.poster = v.dataset.small && matchMedia('(max-width:700px)').matches ? v.dataset.small : v.dataset.poster } }, { rootMargin: '900px' }).observe(v)
    let stopped = still
    const sync = () => { b.setAttribute('aria-label', v.paused ? 'Play recording' : 'Pause recording'); c.classList.toggle('playing', !v.paused) }
    b.addEventListener('click', () => { if (v.paused) { stopped = false; v.play().catch(() => {}) } else { stopped = true; v.pause() } })
    v.addEventListener('play', sync); v.addEventListener('pause', sync)
    v.addEventListener('timeupdate', () => { if (v.duration) bar.style.transform = `scaleX(${v.currentTime / v.duration})` })
    new IntersectionObserver(([e]) => { if (e.isIntersecting) { if (!stopped) v.play().catch(() => {}) } else v.pause() }, { threshold: .45 }).observe(v)
    sync()
  })

  /* ── cost ── */
  $$('[data-cost]').forEach(box => {
    const usd = n => n.toLocaleString('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 })
    const go = () => {
      const fam = +$('[name=families]', box).value, bill = +$('[name=bill]', box).value, card = +$('[name=card]', box).value / 100
      const plan = $('[name=plan]:checked', box).value * 1, paying = Math.round(fam * card), fee = paying * (bill * .029 + .3)
      $('[data-o=families]', box).textContent = fam; $('[data-o=bill]', box).textContent = usd(bill); $('[data-o=card]', box).textContent = Math.round(card * 100) + '%'
      $('[data-o=plan]', box).textContent = usd(plan); $('[data-o=fee]', box).textContent = usd(fee); $('[data-o=sum]', box).textContent = usd(plan + fee)
      $('[data-o=each]', box).textContent = ((plan + fee) / fam).toLocaleString('en-US', { style: 'currency', currency: 'USD' })
    }
    box.addEventListener('submit', e => e.preventDefault()); box.addEventListener('input', go); go()
  })

  /* ── waitlist form: writes the email for them ── */
  const form = $('form.ask')
  form?.addEventListener('submit', e => {
    e.preventDefault()
    const d = new FormData(form)
    const body = ['Hi, please add our club to the swiro waitlist.', '', 'Name: ' + d.get('name'), 'Club: ' + d.get('club'), 'We use now: ' + (d.get('system') || 'not sure'), d.get('note') && '\r\n' + d.get('note')].filter(x => x !== null && x !== '').join('\r\n')
    location.href = `mailto:${form.dataset.to}?subject=${encodeURIComponent('Waitlist: ' + d.get('club'))}&body=${encodeURIComponent(body)}`
    $('.form-msg', form).textContent = `Your email app should have a message ready to send. If nothing opened, write to ${form.dataset.to}.`
  })
})()
