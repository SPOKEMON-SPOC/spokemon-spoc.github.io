import rss from '@astrojs/rss';
import { getCollection } from 'astro:content';

export async function GET(context) {
  const articles = (await getCollection('journal', ({ data }) => !data.brouillon))
    .sort((a, b) => b.data.date.valueOf() - a.data.date.valueOf());
  return rss({
    title: 'Journal de bord SPOKEMON',
    description: "L'avancement du SPOC, étape par étape.",
    site: context.site,
    customData: '<language>fr-fr</language>',
    items: articles.map((a) => ({
      title: a.data.titre,
      pubDate: a.data.date,
      description: a.data.resume,
      link: `/journal/${a.id}/`,
    })),
  });
}
