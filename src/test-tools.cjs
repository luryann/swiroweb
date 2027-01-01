/* node src/test-tools.cjs */
const s = require('../assets/tools.js'), eq = require('node:assert/strict').equal
const c = (t, d, k, f) => { const r = s.convert(s.parse(t), d, k, f); return [r.SCY, r.SCM, r.LCM].map(s.show).join(' ') }
eq(c('1:00.00', 100, 'free', 'SCY'), '1:00.00 1:06.60 1:08.20'); eq(c('55.00', 100, 'free', 'SCY'), '55.00 1:01.05 1:02.65')
eq(c('2:10.00', 200, 'free', 'SCY'), '2:10.00 2:24.30 2:27.50'); eq(c('5:30.00', 500, 'free', 'SCY'), '5:30.00 4:48.13 4:54.53')
eq(c('30.00', 50, 'breast', 'SCY'), '30.00 33.30 34.30'); eq(c('1:00.00', 100, 'back', 'SCY'), '1:00.00 1:06.60 1:07.80'); eq(c('4:30.00', 400, 'im', 'SCY'), '4:30.00 4:59.70 5:06.10')
eq(c('17:00.00', 1650, 'free', 'SCY').split(' ')[2], '17:20.40')
/* a dot typed for the colon ("2.30") is under the wall allowance: no times, never negative ones */
for (const [x, d, k, f] of [['2.30', 200, 'breast', 'LCM'], ['1', 200, 'breast', 'LCM'], ['2.30', 500, 'free', 'LCM'], ['2.30', 500, 'free', 'SCY']]) eq(s.convert(s.parse(x), d, k, f), null, `${x} ${d} ${f}`)
for (const [d, k] of [[50, 'fly'], [200, 'breast'], [400, 'im'], [500, 'free'], [1000, 'free'], [1650, 'free']]) for (const f of ['SCY', 'SCM', 'LCM']) { /* there and back again */
  const a = s.convert(333, d, k, f); for (const g of ['SCY', 'SCM', 'LCM']) eq(Math.abs(s.convert(a[g], d, k, g)[f] - 333) < 1e-9, true) }
for (const x of ['', 'abc', '1:75.00', '1:2', '-3', '1:02:03', '1.2.3', '::']) eq(s.parse(x), NaN, x)
eq(s.parse('1:02.28'), 62.28); eq(s.parse('28.4'), 28.4); eq(s.parse('75'), 75); eq(s.parse('20:15.1'), 1215.1); eq(s.show(59.999), '1:00.00'); eq(s.show(60), '1:00.00')
eq(s.sendoff(66, 15), 85); eq(s.sendoff(65, 15), 80)
/* the relay search against trying every order the slow way */
for (let n = 0; n < 300; n++) {
  const L = ['back', 'breast', 'fly', 'free'], p = Array.from({ length: 4 + n % 5 }, () => Object.fromEntries(L.map(k => [k, Math.random() < .2 ? 0 : 25 + Math.round(Math.random() * 1500) / 100])))
  let m = Infinity; p.forEach((a, i) => p.forEach((b, j) => p.forEach((d, k) => p.forEach((e, l) => { if (new Set([i, j, k, l]).size === 4 && a.back && b.breast && d.fly && e.free) m = Math.min(m, a.back + b.breast + d.fly + e.free) }))))
  const got = s.best(p, L); eq(got ? got.sum.toFixed(2) : 'none', m < Infinity ? m.toFixed(2) : 'none')
}
const v = { swimmers: 90, months: 10, coaches: 78000, pool: 54000, other: 9000, income: 12000, sib: 25, disc: 15, late: 3, card: 75 }, r = s.dues(v)
eq(r.fee, 158); eq(r.left >= 0 && r.left < 900, true); eq(s.dues({ ...v, income: 999999 }).fee, 0)
console.log('tools ok')
