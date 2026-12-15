import rss from '@astrojs/rss';
import { getCollection } from 'astro:content';
import { SITE, isLive } from '../site';

export async function GET(context) {
  const posts = (await getCollection('blog', isLive)).sort((a, b) => +b.data.date - +a.data.date);
  return rss({
    title: SITE.name,
    description: SITE.description,
    site: context.site,
    items: posts.map((p) => ({
      title: p.data.title,
      pubDate: p.data.date,
      description: p.data.description,
      link: `/blog/${p.id}/`,
      categories: [p.data.category, ...p.data.tags].filter(Boolean),
    })),
  });
}
