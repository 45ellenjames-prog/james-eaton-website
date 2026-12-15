# Eaton on Marketing: www.james-eaton.com

Static website built with Astro. Hosted free on Cloudflare Pages, edited online with Pages CMS.

## Writing a new post
1. Go to https://app.pagescms.org and sign in with GitHub.
2. Open this site, then **Blog posts → Add an entry**.
3. Fill in the title, date, summary, category, tags and cover image, then write the post.
4. Press **Save**. The site rebuilds and the post is live in about a minute.

Tick **Draft** to save a post without publishing it.

## Changing site details
`src/site.ts` holds your email, LinkedIn link, category descriptions and the newsletter form address.

## Where things live
- Posts: `src/content/blog/*.md` (the file name is the web address)
- Images: `public/images/`
- Pages: `src/pages/` · layout and header/footer: `src/layouts/Base.astro`

## Hosting settings (Cloudflare Pages)
- Build command: `npm run build`
- Output folder: `dist`
- Environment variable: `NODE_VERSION` = `22`
