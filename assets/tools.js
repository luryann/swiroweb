/* Sums for the free tools. Tested by src/test-tools.cjs. */
(() => {
  const swim = {
    /* "1:02.28", "62.28", "5:30" or "20:15.1" in seconds, or NaN */
    parse: s => {
      const m = String(s).trim().match(/^(?:(\d{1,2}):)?(\d{1,2}|\d{1,3}(?=\.|$))(?:\.(\d{1,2}))?$/)
      if (!m || (m[1] && (m[2].length !== 2 || +m[2] > 59))) return NaN
      return +(m[1] || 0) * 60 + +m[2] + +('0.' + (m[3] || 0))
    },
    show: s => {
      const h = Math.round(s * 100 + 1e-6), m = Math.floor(h / 6000), r = h % 6000
      const sec = String(Math.floor(r / 100)), cc = String(r % 100).padStart(2, '0')
      return m ? `${m}:${sec.padStart(2, '0')}.${cc}` : `${sec}.${cc}`
    },
    /* the 400, 800 and 1500 that go with the 500, 1000 and 1650 in yards */
    LONG: { 500: [400, .8925, 6.4], 1000: [800, .8925, 12.8], 1650: [1500, 1.02, 24] },
    /* seconds added for the extra walls when going to long course */
    walls: (d, stroke) => swim.LONG[d] ? swim.LONG[d][2] : d === 400 ? 6.4 : d / 50 * { free: .8, im: .8, fly: .7, back: .6, breast: 1 }[stroke],
    /* one time in all three courses, with the working, or null when the time is shorter than the wall allowance */
    convert: (t, d, stroke, from) => {
      const w = swim.walls(d, stroke), far = swim.LONG[d], f = far ? far[1] : 1.11, s = swim.show
      const ws = w.toFixed(1)
      let y, sc, l, how
      if (far) { l = from === 'SCY' ? t * f : from === 'SCM' ? t + w : t; y = from === 'SCY' ? t : l / f; sc = from === 'SCM' ? t : l - w
        how = from === 'SCY' ? `${s(t)} × ${f} = ${s(l)} long course, then ${ws} seconds off for short course meters.` : from === 'LCM' ? `${s(t)} ÷ ${f} = ${s(y)} in yards, and ${ws} seconds off for short course meters.` : `${s(t)} + ${ws} = ${s(l)} long course, then ÷ ${f} for yards.`
      } else { sc = from === 'SCY' ? t * 1.11 : from === 'LCM' ? t - w : t; y = from === 'SCY' ? t : sc / 1.11; l = from === 'LCM' ? t : sc + w
        how = from === 'SCY' ? `${s(t)} × 1.11 = ${s(sc)} short course meters, then ${ws} seconds on for long course.` : from === 'LCM' ? `${s(t)} − ${ws} = ${s(sc)} short course meters, then ÷ 1.11 for yards.` : `${s(t)} ÷ 1.11 = ${s(y)} in yards, and ${ws} seconds on for long course.`
      }
      return y > 0 && sc > 0 && l > 0 ? { SCY: y, SCM: sc, LCM: l, how } : null
    },
    /* the next send-off on a five */
    sendoff: (pace, rest) => Math.ceil((pace + rest) / 5 - 1e-9) * 5,
    /* fastest four different people for the legs given, trying every one */
    best: (people, legs, skip) => {
      let top = null
      const go = (i, used, sum) => {
        if (top && sum >= top.sum - 1e-9) return
        if (i === legs.length) { if (!skip || used.join() !== skip) top = { sum, legs: [...used] }; return }
        people.forEach((p, n) => { if (!used.includes(n) && p[legs[i]] > 0) go(i + 1, [...used, n], sum + p[legs[i]]) })
      }
      go(0, [], 0)
      return top
    },
    /* monthly dues that leave the club with its budget after discounts, unpaid bills and card fees */
    dues: v => {
      const need = Math.max(0, v.coaches + v.pool + v.other - v.income), paid = 1 - v.late / 100
      if (!need) return { need, each: 0, fee: 0, off: 0, unpaid: 0, cards: 0, left: 0 }
      const avg = 1 - v.sib / 100 * v.disc / 100
      const each = need / v.months / v.swimmers
      const fee = Math.ceil((each + paid * v.card / 100 * .3) / (paid * avg * (1 - v.card / 100 * .035)) - 1e-9)
      const billed = fee * avg * v.swimmers * v.months, unpaid = billed * v.late / 100
      const cards = (billed - unpaid) * v.card / 100 * .035 + v.swimmers * v.months * paid * v.card / 100 * .3
      return { need, each, fee, off: fee * v.swimmers * v.months - billed, unpaid, cards, left: billed - unpaid - cards - need }
    }
  }
  if (typeof module !== 'undefined') { module.exports = swim; return }

  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n }
  const rows = list => { const t = el('table', 'plain-table'), b = el('tbody'); list.forEach(([a, ...c]) => { const r = el('tr'), h = el('th', '', a); h.scope = 'row'; r.append(h, ...c.map(x => el('td', '', x))); b.append(r) }); t.append(b); return t }
  const big = (label, value, note) => { const d = el('div', 'big'); d.append(el('span', '', label), el('b', '', value)); if (note) d.append(el('small', '', note)); return d }
  const usd = n => n.toLocaleString('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 })
  const NAMES = { SCY: 'Yards', SCM: 'Short course meters', LCM: 'Long course meters' }

  const run = {
    convert: (v, out, sum) => {
      const t = swim.parse(v.time), [d, stroke] = v.event.split(' ')
      const r = t > 0 && swim.convert(t, +d, stroke, v.from), far = swim.LONG[d]
      if (!r) { out.replaceChildren(); sum.textContent = ''; return 'Write the time like 1:02.28 or 28.4.' }
      out.replaceChildren(...['SCY', 'SCM', 'LCM'].filter(c => c !== v.from).map(c => big(`${NAMES[c]}${far ? `, ${c === 'SCY' ? d : far[0]} free` : ''}`, swim.show(r[c]))))
      sum.textContent = r.how
    },
    pace: (v, out, sum) => {
      const t = swim.parse(v.time), d = +v.distance, rep = +v.rep, rest = +v.rest
      if (!(t > 0)) return 'Write the goal like 5:30 or 1:02.28.'
      if (!(rest >= 0 && rest <= 600) || v.rest.trim() === '') return 'Rest should be a number of seconds, such as 15.'
      const p = t / d, on = swim.sendoff(p * rep, rest), step = d > 500 ? 100 : 50, marks = []
      for (let m = step; m < d; m += step) marks.push([String(m), swim.show(p * m)])
      marks.push([String(d), swim.show(t)])
      const o = swim.show(on).slice(0, -3)
      out.replaceChildren(big('For each 100', swim.show(p * 100)), big('For each 50', swim.show(p * 50)), big(`${rep}s on`, on < 60 ? ':' + o.padStart(2, '0') : o, `${(on - p * rep).toFixed(1)} seconds’ rest`), el('h2', 'h3', 'Even splits'), rows(marks))
      sum.textContent = ''
    },
    relay: (v, out) => {
      const people = [], bad = []
      for (let i = 0; i < 8; i++) {
        const p = { name: v['n' + i].trim() || `Swimmer ${i + 1}` }
        for (const s of ['free', 'back', 'breast', 'fly']) { const x = v[s + i].trim(); p[s] = x ? swim.parse(x) : 0; if (x && !(p[s] > 0)) { bad.push(`${p.name}’s ${s}`); p[s] = 0 } }
        people.push(p)
      }
      const one = (title, legs, words) => {
        const box = el('div'); box.append(el('h2', 'h3', title))
        const a = swim.best(people, legs)
        if (a && legs[0] === 'free') a.legs.sort((x, y) => people[x].free - people[y].free)
        if (!a) { box.append(el('p', '', legs[0] === 'free' ? 'You need four swimmers with a free time.' : 'You need four swimmers who can cover the four strokes.')); return box }
        box.append(big('Total', swim.show(a.sum)), rows(a.legs.map((n, i) => [words[i], people[n].name, swim.show(people[n][legs[i]])])))
        if (legs[0] !== 'free') { const b = swim.best(people, legs, a.legs.join()); if (b) box.append(el('p', '', `The next best is ${(b.sum - a.sum).toFixed(2)} slower, with ${b.legs.map(n => people[n].name).join(', ')}.`)) }
        else { const spare = people.map((p, n) => [p, n]).filter(([p, n]) => p.free > 0 && !a.legs.includes(n)).sort((x, y) => x[0].free - y[0].free)[0], slow = Math.max(...a.legs.map(n => people[n].free)); if (spare) box.append(el('p', '', `${spare[0].name} is next, ${(spare[0].free - slow).toFixed(2)} behind the last spot.`)) }
        return box
      }
      out.replaceChildren(one('Medley relay', ['back', 'breast', 'fly', 'free'], ['Back', 'Breast', 'Fly', 'Free']), one('Free relay', ['free', 'free', 'free', 'free'], ['Fastest', 'Second', 'Third', 'Fourth']))
      if (bad.length) return `Can’t read ${bad.join(' or ')}. Write times like 28.4 or 1:02.28.`
    },
    dues: (v, out) => {
      const n = {}
      for (const k in v) { n[k] = +v[k].replace(/[$,%\s]/g, ''); if (v[k].trim() === '' || !(n[k] >= 0)) return 'Every box needs a number. Use 0 if it doesn’t apply.' }
      if (n.swimmers < 1 || n.months < 1 || n.months > 12) return 'You need at least one swimmer, and between 1 and 12 months.'
      if (n.sib > 100 || n.disc > 100 || n.card > 100 || n.late > 90) return 'Percentages can’t be over 100, and dues not collected can’t be over 90.'
      const r = swim.dues(n), yr = [['Needed from dues', usd(r.need)], ['Sibling discounts', usd(r.off)], ['Bills not paid', usd(r.unpaid)], ['Card fees', usd(r.cards)], ['Left over from rounding up', usd(Math.max(0, r.left))]]
      out.replaceChildren(big('Average monthly dues', usd(r.fee), `Dividing the budget by swimmers would have said ${usd(r.each)}.`), el('h2', 'h3', 'Over the year'), rows(yr))
    }
  }
  document.querySelectorAll('[data-tool]').forEach(form => {
    const out = form.querySelector('[data-out]'), sum = form.querySelector('[data-sum]'), msg = form.querySelector('.msg')
    const go = () => { msg.textContent = run[form.dataset.tool](Object.fromEntries(new FormData(form)), out, sum) || '' }
    form.addEventListener('submit', e => e.preventDefault()); form.addEventListener('input', go); go()
  })
})()
