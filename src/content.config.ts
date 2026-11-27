import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const journal = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/journal' }),
  schema: z.object({
    titre: z.string(),
    date: z.coerce.date(),
    pole: z.enum(['meca', 'elec', 'info', 'equipe']),
    resume: z.string(),
    image: z.string().optional(),
    imageAlt: z.string().optional(),
    casse: z.boolean().default(false),
    brouillon: z.boolean().default(false),
  }),
});

export const collections = { journal };
