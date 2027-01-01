/* swiro marketing site. No dependencies. The two demos run the product's own Go
   code (assets/demo/swiro.wasm, built by src/build-demo.sh). */
(() => {
  const here = new URL('.', document.currentScript.src).href  // the assets folder, wherever the site is served from
  const $ = (s, c = document) => c.querySelector(s)
  const $$ = (s, c = document) => [...c.querySelectorAll(s)]
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches
  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n }

  /* Moves a box from one height to another instead of letting it jump. A new move takes over from one still running. */
  const sliding = new WeakMap()
  const move = (box, from, to) => {
    const run = box.animate([{ height: from + 'px', overflow: 'hidden' }, { height: to + 'px', overflow: 'hidden' }], { duration: to > from ? 280 : 200, easing: 'cubic-bezier(.16,1,.3,1)' })
    sliding.set(box, run)
    return run
  }
  const slide = (box, change) => {
    if (still) return change()
    const from = box.offsetHeight
    sliding.get(box)?.cancel()
    change()
    const to = box.offsetHeight
    if (from !== to) move(box, from, to)
  }

  /* menu */
  const menu = $('.menu-btn')
  menu?.addEventListener('click', () => {
    const open = menu.getAttribute('aria-expanded') !== 'true'
    menu.setAttribute('aria-expanded', String(open))
    slide($('.top'), () => document.body.classList.toggle('menu-open', open))
  })

  /* footer lists: folded on a phone, always open elsewhere */
  const phone = matchMedia('(max-width:700px)'), groups = $$('.foot details')
  const fold = () => groups.forEach(d => { d.open = !phone.matches; $('summary', d).tabIndex = phone.matches ? 0 : -1 })
  phone.addEventListener('change', fold); fold()

  /* questions, footer lists, and the menu's lists on a small screen */
  const narrow = matchMedia('(max-width:1080px)')
  $$('.qa details, .foot details, .drop-menu').forEach(d => $('summary', d).addEventListener('click', e => {
    if (still || (d.matches('.drop-menu') && !narrow.matches)) return
    e.preventDefault()
    if (!d.open || d.classList.contains('closing')) return slide(d, () => { d.classList.remove('closing'); d.open = true })
    const from = d.offsetHeight
    sliding.get(d)?.cancel()
    d.classList.add('closing')
    move(d, from, $('summary', d).offsetHeight + d.offsetHeight - d.clientHeight).onfinish = () => { d.open = false; d.classList.remove('closing') }
  }))
  addEventListener('keydown', e => { if (e.key === 'Escape' && document.body.classList.contains('menu-open') && !$('.drop-menu[open]')) { menu.click(); menu.focus() } })

  const drops = $$('.drop-menu'), shut = but => drops.forEach(d => { if (d !== but) d.open = false })
  // On a small screen the lists are stacked, and closing one would move the one being read.
  drops.forEach(d => d.addEventListener('toggle', () => { if (d.open && !narrow.matches) shut(d) }))
  addEventListener('click', e => { if (!narrow.matches && !e.target.closest('.drop-menu')) shut() })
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

  const detail = s => [s.notes, s.equipment?.length && 'with ' + s.equipment.map(g => GEAR[g] || g).join(' and '), s.groups?.length && 'for ' + s.groups.join(' and ')].filter(Boolean).join(', ')
  /* a set or a round: what it is, then its effort and timing */
  const line = (cls, title, s) => {
    const row = el('li', cls)
    const what = el('span', 'what')
    what.append(el('b', '', title + (s.stroke ? ' ' + STROKE[s.stroke] : '')))
    const extra = detail(s)
    if (extra) what.append(' ', el('small', '', extra))
    row.append(what)
    if (s.zone) { const z = el('span', 'zone', ZONE_NAME[s.zone]); z.dataset.z = s.zone; row.append(z) }
    row.append(el('span', 'when', s.interval_seconds ? 'on ' + clock(s.interval_seconds) : s.rest_seconds ? clock(s.rest_seconds) + ' rest' : ''))
    return row
  }
  const setRow = (s, pad) => line(pad ? 'set in-round' : 'set', `${s.repeats > 1 ? s.repeats + ' × ' : ''}${s.duration_seconds ? (s.duration_seconds % 60 ? clock(s.duration_seconds) : s.duration_seconds / 60 + ' min') : s.distance}`, s)
  const addSets = (list, sets, pad) => sets.forEach(s => {
    if (!s.sets?.length) return list.append(setRow(s, pad))
    list.append(line('round', `${s.repeats} ${s.repeats === 1 ? 'round' : 'rounds'} of`, s)); addSets(list, s.sets, true)
  })
  /* A round typed before its sets arrives with no distance and nothing under it, so it is left out until it has some. */
  const filled = sets => sets.flatMap(s => {
    const inner = filled(s.sets || [])
    return inner.length ? [{ ...s, sets: inner }] : s.distance || s.duration_seconds ? [s] : []
  })
  /* one entry per pool length, in the order they are swum, up to as many as the strip can show */
  const MOST = 800, upTo = n => Math.min(MOST, n)
  const lengths = (sets, pool, group, zone = '') => sets.flatMap(s => {
    if (s.duration_seconds || (group && s.groups?.length && !s.groups.some(g => g.toLowerCase() === group))) return []
    const z = s.zone || zone
    const once = s.sets?.length ? lengths(s.sets, pool, group, z) : Array(upTo(Math.max(1, Math.round(s.distance / pool)))).fill(z || 'none')
    return Array(upTo(s.repeats || 1)).fill(once).flat().slice(0, MOST)
  })

  $$('[data-workout]').forEach(box => {
    const text = $('textarea', box), out = $('.result', box), strip = $('.strip', box), key = $('.zone-key', box)
    const total = $('[data-total]', box), meta = $('[data-meta]', box), errs = $('.errors', box), sets = $('.sets', box)
    let shown = 0, raf, first = true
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
      // With sets marked #Gold or #Silver, the big number is the group that swims furthest.
      const groups = r.totals.by_group || [], lead = groups.reduce((a, g) => !a || g.distance > a.distance ? g : a, null)
      meta.textContent = `${unit}${lead ? ' for ' + lead.group : ''}, ${r.totals.lengths} lengths` + (min ? `, about ${min} minutes` : '') +
        groups.filter(g => g !== lead).map(g => `. ${g.distance.toLocaleString('en-US')} for ${g.group}`).join('')
      const sections = (r.sections || []).map(s => ({ ...s, sets: filled(s.sets || []) }))
      const unfilled = JSON.stringify(sections.map(s => s.sets)) !== JSON.stringify((r.sections || []).map(s => s.sets || []))
      slide(sets, () => sets.replaceChildren(...sections.map((s, i) => {
        const sec = el('section'), h = el('h3', '', s.title || KIND[s.kind] || 'Set')
        h.append(el('span', '', r.totals.by_section[i].distance.toLocaleString('en-US')))
        const ul = el('ul'); addSets(ul, s.sets); sec.append(h, ul); return sec
      })))
      // Line 0 is a check on the whole practice, worded for the app: sections[0].sets[0].distance: must be …
      const problem = e => {
        if (e.line) return `Line ${e.line}${e.text ? `, “${e.text}”` : ''}: ${e.message}`
        if (unfilled && /\.distance: /.test(e.message)) return 'A round has no sets yet. Add them on the lines under it, indented.'
        const said = e.message.replace(/^sections[^:]*?(?:\.(\w+))?: /, (_, field) => field ? field.replace(/_/g, ' ') + ' ' : '')
        return said[0].toUpperCase() + said.slice(1)
      }
      errs.replaceChildren(...(r.errors || []).map(e => el('li', '', problem(e))))
      const swum = lengths(sections.flatMap(s => s.sets), course === 'LCM' ? 50 : 25, lead?.group.toLowerCase()).slice(0, MOST)
      // Neighbouring lengths at the same effort are one block, as wide as its share of the practice.
      const runs = []
      swum.forEach(z => { const r = runs.at(-1); if (r && r.z === z) r.n++; else runs.push({ z, n: 1 }) })
      // Blocks are kept between edits, so the strip stretches to fit the new practice.
      while (strip.children.length > runs.length) strip.lastChild.remove()
      runs.forEach(({ z, n }, k) => {
        let i = strip.children[k]
        if (!i) { i = el('i'); i.style.flexGrow = first ? n : 0; strip.append(i); i.offsetWidth }
        i.dataset.z = z; i.style.flexGrow = n
      })
      first = false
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
    /* what the reader skipped, or where the two files disagree */
    const notes = el('ul', 'meet-notes'); msg.after(notes)
    const say = (text, warnings) => {
      const all = warnings || [], shown = all.slice(0, 5)
      if (all.length > shown.length) shown.push(`and ${all.length - shown.length} more`)
      msg.textContent = text; notes.hidden = !shown.length
      notes.replaceChildren(...shown.map(w => el('li', '', w)))
    }
    say('')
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
      slide(list, () => list.replaceChildren(...[...by].map(([n, es]) => {
        const s = (meet.Sessions || []).find(x => x.SessionNumber === n), sec = el('section')
        sec.append(el('h4', '', s ? [s.SessionDate && day(s.SessionDate), hour(s.StartTime)].filter(Boolean).join(', ') : 'Events'))
        const ul = el('ul')
        es.forEach(e => { const li = el('li'); li.append(el('span', 'num', e.EventNumber), el('b', '', `${e.Distance} ${MSTROKE[e.Stroke] || e.Stroke}`), el('span', 'fee', e.EntryFeeCents ? '$' + (e.EntryFeeCents / 100).toFixed(2) : '')); ul.append(li) })
        sec.append(ul); return sec
      })))
    }
    const read = async files => {
      say('Reading the file…')
      try {
        await load()
        const args = []
        for (const f of files) { if (f.size > 25e6) throw new Error('big'); args.push(f.name, new Uint8Array(await f.arrayBuffer())) }
        const r = JSON.parse(swiroMeet(...args))
        if (r.error || !r.meet?.Events?.length) { say('That isn’t a meet event file. Look for one ending in .hyv or .ev3, or the .zip the host sent.'); return }
        meet = r.meet; say(r.warnings?.length ? 'Check these in the file:' : '', r.warnings)
        $('.meet-name', box).textContent = meet.MeetName || files[0].name
        $('.meet-info', box).textContent = [meet.Location, meet.MeetStartDate && day(meet.MeetStartDate), `${meet.Events.length} events`].filter(Boolean).join(', ')
        view.hidden = false; box.classList.add('has-meet'); filter()
      } catch (e) { say(e.message === 'big' ? 'That file is over 25 MB. Meet event files are usually much smaller.' : 'The demo didn’t load. Check your connection and try again.') }
    }
    const sample = async () => read([new File([await (await fetch(here + 'demo/redwood-winter-invitational.ev3')).arrayBuffer()], 'redwood-winter-invitational.ev3')]).catch(() => {})
    input.addEventListener('change', () => { if (input.files.length) read([...input.files]); input.value = '' })
    $('[data-sample]', box).addEventListener('click', () => sample().catch(() => say('The sample didn’t load. Try again.')))
    ;['dragenter', 'dragover'].forEach(t => box.addEventListener(t, e => { e.preventDefault(); drop.classList.add('over') }))
    ;['dragleave', 'drop'].forEach(t => box.addEventListener(t, e => { e.preventDefault(); drop.classList.remove('over') }))
    box.addEventListener('drop', e => { if (e.dataTransfer.files.length) read([...e.dataTransfer.files]) })
    box.addEventListener('input', filter)
    /* open the sample as the section comes near, so there is something to play with */
    new IntersectionObserver((en, ob) => { if (en.some(x => x.isIntersecting)) { ob.disconnect(); if (!meet) sample().catch(() => say('')) } }, { rootMargin: '300px' }).observe(box)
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
