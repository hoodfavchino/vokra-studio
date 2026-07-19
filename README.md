# Vokra — The Detail Standard

An open-source car-detailing knowledge base: clean, no-BS guides and product
comparisons for people who want their ride showroom clean. Built as a fast,
database-free static site and published at **[vokra.studio](https://vokra.studio)**.

The whole site — content, layouts, and build pipeline — is open source under the
MIT license. Fork it, learn from it, or use it as a template for your own
content site.

## What's here

- **7+ detailing guides & comparisons** (ceramic coating, foam cannons,
  microfiber towels, clay bar how-tos, product versus articles) written in MDX
- **Astro** static site — zero database, zero hosting cost, free SSL
- **GitHub Actions** pipeline that auto-builds and deploys on every push
- `add_articles.py` — a small helper script for scaffolding new article stubs

## Tech stack

| Piece        | Choice                          |
|--------------|---------------------------------|
| Framework    | [Astro](https://astro.build) 6  |
| Content      | MDX (`@astrojs/mdx`)            |
| SEO          | `@astrojs/sitemap`             |
| Hosting      | GitHub Pages + custom domain    |
| CI/CD        | GitHub Actions                  |

## Run it locally

```bash
npm install
npm run dev      # local dev server
npm run build    # production build to ./dist
npm run preview  # preview the built site
```

## Project layout

```
src/content/blog/   # the articles (MDX)
src/layouts/        # BaseLayout + BlogPost
src/pages/          # home, blog index, about, dynamic [slug]
public/             # images, CNAME
add_articles.py     # article scaffolding helper
```

## Roadmap

See [`PLAN.md`](./PLAN.md) and [`TODO.md`](./TODO.md) for the content and growth
plan. Near term: expand the guide library, interlink for SEO, and keep the build
pipeline fully hands-off.

## License

[MIT](./LICENSE) © 2026 Ivan Ariel Mercado

> Vokra is an independent project and is not affiliated with any product brand
> mentioned in its guides. Articles may contain affiliate links.
