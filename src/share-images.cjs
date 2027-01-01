/* Draws the 1200x630 picture each page shows when its link is shared, into assets/og/.
   node src/share-images.cjs   (needs the admin app's packages; then run site.py again) */
const fs = require('fs'), path = require('path'), { chromium } = require('../../admin/node_modules/playwright')
const root = path.join(__dirname, '..'), out = path.join(root, 'assets/og')
const urls = [...fs.readFileSync(path.join(root, 'sitemap.xml'), 'utf8').matchAll(/<loc>https:\/\/[^/]+(\/[^<]*)<\/loc><lastmod/g)].map(m => m[1])
const logo = fs.readFileSync(path.join(root, 'assets/logo-black.svg')).toString('base64')
const font = fs.readFileSync(path.join(root, 'assets/fonts/inter-tight-latin-600-normal.woff2')).toString('base64')
const tone = u => u.startsWith('/tools/') ? '#88c0f9' : u.startsWith('/guides/') ? '#eef5f1' : '#74d2be'
;(async () => {
  fs.mkdirSync(out, { recursive: true })
  const b = await chromium.launch(), todo = [...urls]
  await Promise.all([1, 2, 3, 4].map(async () => {
    const p = await b.newPage({ viewport: { width: 1200, height: 630 } })
    for (let u; (u = todo.pop());) {
      const h1 = /<h1>(.*?)<\/h1>/.exec(fs.readFileSync(path.join(root, u, 'index.html'), 'utf8'))[1]
      await p.setContent(`<style>@font-face{font-family:T;src:url(data:font/woff2;base64,${font})}body{margin:0;width:1200px;height:630px;box-sizing:border-box;padding:72px 76px;background:${tone(u)};color:#1a1f1c;font:600 ${h1.length > 52 ? 78 : 92}px/1 T;letter-spacing:-.035em;display:flex;flex-direction:column;justify-content:space-between}div{text-wrap:balance}img{height:58px;align-self:start}</style><div>${h1}</div><img src="data:image/svg+xml;base64,${logo}">`)
      await p.evaluate(() => document.fonts.ready)
      await p.screenshot({ path: path.join(out, (u.replace(/^\/|\/$/g, '').replace(/\//g, '-') || 'home') + '.png') })
    }
  }))
  await b.close(); console.log(urls.length, 'share images')
})()
