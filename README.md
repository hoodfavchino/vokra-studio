# Vokra — The Detail Standard

An open-source car-detailing knowledge base: clean, no-BS guides and product
comparisons for people who want their ride showroom clean. Built as a fast,
database-free static site and published at **[vokra.studio](https://vokra.studio)**.

The whole site — content, layouts, and build pipeline — is open source under the
MIT license. Fork it, learn from it, or use it as a template for your own
content site.

## What's here

- **7 in-depth detailing guides & comparisons** (ceramic coatings, foam cannons,
  microfiber towels, clay-bar how-tos, brand and product versus articles) in MDX
- **Reusable `ProductCard` component** for consistent affiliate product blocks
- **FTC-compliant** affiliate disclosure + privacy policy pages
- **Astro** static site — zero database, zero hosting cost, free SSL
- Static output in `./dist` — deploy to any static host (GitHub Pages, Cloudflare Pages, Netlify)

## Tech stack

| Piece        | Choice                          |
|--------------|---------------------------------|
| Framework    | [Astro](https://astro.build) 6  |
| Content      | MDX (`@astrojs/mdx`)            |
| SEO          | `@astrojs/sitemap`             |
| Hosting      | Static — GitHub Pages / Cloudflare Pages |

## Run it locally

```bash
npm install
npm run dev      # local dev server
npm run build    # production build to ./dist
npm run preview  # preview the built site
```

## Project layout

```
src/content/blog/       # the articles (MDX)
src/components/          # ProductCard.astro (reusable affiliate card)
src/layouts/            # BaseLayout + BlogPost
src/pages/              # home, blog index, about, disclosure, privacy, dynamic [slug]
src/styles/             # global.css
public/                 # images, CNAME
```

## Affiliate configuration

Affiliate links are generated in one place. Open
[`src/components/ProductCard.astro`](./src/components/ProductCard.astro) and set
`AFFILIATE_TAG` to your approved Amazon Associates tag — every product link on the
site updates automatically. Links render with `rel="sponsored nofollow noopener"`
and every article carries a visible affiliate-disclosure banner.

## License

[MIT](./LICENSE) © 2026 Ivan Ariel Mercado

> Vokra is an independent project and is not affiliated with any product brand
> mentioned in its guides. Articles may contain affiliate links.
