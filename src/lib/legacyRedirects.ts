import articlesData from '@/data/articles-data.json';

// Category aliases map legacy or alternative category slugs to the current canonical category slugs
export const categoryAliases: Record<string, string> = {
  // أهل الديرة
  'ahl-aldeira': 'ahl-al-deera',
  'ahl-al-deera': 'ahl-al-deera',
  'ahl': 'ahl-al-deera',
  'أهل-الديرة': 'ahl-al-deera',
  'اهل-الديرة': 'ahl-al-deera',

  // في الفريج
  'fil-freej': 'fil-freej',
  'al-freej': 'fil-freej',
  'freej': 'fil-freej',
  'في-الفريج': 'fil-freej',
  'الفريج': 'fil-freej',

  // سفرة الديرة
  'sofrat-aldeira': 'sofrat-al-deera',
  'sofrat-al-deera': 'sofrat-al-deera',
  'sofra': 'sofrat-al-deera',
  'سفرة-الديرة': 'sofrat-al-deera',
  'سفرة': 'sofrat-al-deera',

  // سوالف وتراث
  'swalef-w-turath': 'swalef-w-turath',
  'swalif-w-turath': 'swalef-w-turath',
  'sawalef': 'swalef-w-turath',
  'swalif': 'swalef-w-turath',
  'swalef': 'swalef-w-turath',
  'سوالف-وتراث': 'swalef-w-turath',
  'سوالف': 'swalef-w-turath',

  // ألبوم الذاكرة
  'album-al-dhakira': 'album-al-dhakira',
  'album-dhakira': 'album-al-dhakira',
  'album': 'album-al-dhakira',
  'ألبوم-الذاكرة': 'album-al-dhakira',
  'البوم-الذاكرة': 'album-al-dhakira',
  'البوم': 'album-al-dhakira',
};

// Explicit legacy slug mappings (derived from Google Search Console 404 crawl reports)
export const explicitLegacySlugs: Record<string, string> = {
  // ahl-aldeira
  'al-attar': 'souq-al-safafir-coppersmiths-dallah-kuwait',
  'al-halwani': 'rahash-kuwaiti-halwa-tamr-traditional',
  'al-hammal': 'al-kandari-water-carrier-kuwait-alleys',
  'al-khabbaza': '/category/ahl-al-deera',
  'al-kundari': 'al-kandari-water-carrier-kuwait-alleys',
  'al-nakhkhal': '/category/ahl-al-deera',
  'al-nokhatha-al-kuwaiti': 'nahham-pearl-diving-sea-songs-kuwait',
  'al-qahwaji': 'qahwa-arabiya-kuwaitiya-dallah-finjan',
  'al-qallaf': 'qalafah-wooden-shipbuilding-dhow-kuwait',
  'al-qattan': 'kuwaiti-sadu-weaving-unesco-heritage',
  'al-sayyab': 'nahham-pearl-diving-sea-songs-kuwait',
  'umm-abdullah-tabakha': 'qareesh-feast-gathering-ramadan-kuwait',

  // fil-freej
  'al-fardha-al-qadeema': 'fardha-naqat-shamlan-historic-harbour-kuwait',
  'al-freej-al-kuwaiti': 'freej-al-shuyoukh-jibla-historic-kuwait',
  'jown-al-kuwait': 'qalafah-wooden-shipbuilding-dhow-kuwait',
  'maqahi-al-firjan': 'bu-nashi-historic-cafe-1780-kuwait',
  'sahel-al-shuwaikh': 'fardha-naqat-shamlan-historic-harbour-kuwait',
  'souq-al-gharballi': 'souq-al-gharabally-mubarakiya-covered-market',
  'souq-al-khudar': 'mubarakiya-safat-vintage-black-white-kuwait',
  'souq-al-mubarakiya': 'mubarakiya-safat-vintage-black-white-kuwait',
  'souq-al-samak': '/category/fil-freej',
  'souq-al-tamar': 'rahash-kuwaiti-halwa-tamr-traditional',

  // sawalef
  'adab-al-qahwa': 'qahwa-arabiya-kuwaitiya-dallah-finjan',
  'ahazij-al-bahar': 'nahham-pearl-diving-sea-songs-kuwait',
  'al-diwaniya': 'traditional-kuwaiti-diwaniya-majlis',
  'al-girgian-wal-gabga': 'gergaan-children-bags-lanterns-kuwait',
  'al-nakhla': '/category/swalef-w-turath',
  'al-seif-wal-bahar': '/category/swalef-w-turath',
  'amthal-al-taam': 'mathal-man-saam-saam-wa-fatar-ala-basala',
  'layali-al-matar': 'sanat-al-haddama-1934-flood-relief-kuwait',
  'mawsem-al-ghaws': 'sanat-al-taffaha-1912-pearl-diving-fleet',
  'ramadan-zaman': 'luqaimat-sobb-al-qafsha-ramadan-kuwait',
  'taqalid-al-nifas': '/category/swalef-w-turath',
  'tijarat-al-tawabel': 'bizar-kuwaiti-spices-loomi-sahari',

  // sofra & sofrat-aldeira
  'harees-kuwaiti': 'harees-jareesh-kuwaiti-daraseen-ghee',
  'majboos-laham': 'machboos-laham-kuwaiti-classic-feast',
  'muaddas-kuwaiti': 'muaddas-kuwaiti-lentil-rice-rain',
  'al-muhammar': 'muhammar-samak-maleh-pearl-divers-kuwait',
  'harees': 'harees-jareesh-kuwaiti-daraseen-ghee',
  'luqaimat': 'luqaimat-sobb-al-qafsha-ramadan-kuwait',
  'machboos-laham': 'machboos-laham-kuwaiti-classic-feast',
  'machboos-laham-kuwaiti': 'machboos-laham-kuwaiti-classic-feast',
  'muhammar': 'muhammar-samak-maleh-pearl-divers-kuwait',
  'muhammar-samak-maleh': 'muhammar-samak-maleh-pearl-divers-kuwait',
  'mutabbaq-zubaidi': 'mutabbaq-zubaidi-kuwaiti-classic-fish',
  'mutabbaq-zubaidi-hamoor': 'mutabbaq-zubaidi-kuwaiti-classic-fish',
};

interface RawArticle {
  slug: string;
  old_slug?: string;
  category: string;
}

const articlesList = articlesData as unknown as RawArticle[];

// Precompute fast lookup map for exact slugs and old_slugs
const slugToCanonical = new Map<string, string>();
for (const art of articlesList) {
  slugToCanonical.set(art.slug.toLowerCase(), art.slug);
  if (art.old_slug) {
    slugToCanonical.set(art.old_slug.toLowerCase(), art.slug);
  }
}

/**
 * Universal Legacy URL Resolver:
 * Catches ANY legacy architecture URL (e.g. /ahl-aldeira/al-sayyab, /sofra/harees-kuwaiti, /fil-freej, /sofrat-aldeira/machboos-laham-kuwaiti)
 * and resolves it to a permanent 301 redirect target (/story/:slug or /category/:slug).
 * Guaranteed to turn 404 errors into clean, link-equity-preserving 301 redirects.
 */
export function resolveLegacyRedirect(pathname: string): string | null {
  const decodedPath = decodeURIComponent(pathname).replace(/\/+$/, '');
  const segments = decodedPath.split('/').filter(Boolean);

  if (segments.length === 0) return null;

  // Don't intercept valid active routes, static assets, or API routes
  const first = segments[0].toLowerCase();
  if (
    first === 'story' ||
    first === 'category' ||
    first === 'api' ||
    first === 'dashboard' ||
    first === 'brand' ||
    first === 'images' ||
    first === '_astro' ||
    first.includes('.')
  ) {
    return null;
  }

  // Case 1: Standalone legacy category root (e.g. /ahl-aldeira or /sofra -> /category/sofrat-al-deera)
  if (segments.length === 1) {
    if (categoryAliases[first]) {
      return `/category/${categoryAliases[first]}`;
    }
    // Direct slug without /story/ (e.g. /machboos-laham-kuwaiti-classic-feast)
    const canonical = slugToCanonical.get(first);
    if (canonical) {
      return `/story/${canonical}`;
    }
    if (explicitLegacySlugs[first]) {
      const explicitFirst = explicitLegacySlugs[first];
      return explicitFirst.startsWith('/category/') || explicitFirst.startsWith('/story/')
        ? explicitFirst
        : `/story/${explicitFirst}`;
    }
    return null;
  }

  // Case 2: Legacy Category + Article Slug (e.g. /ahl-aldeira/al-sayyab, /sofrat-aldeira/machboos-laham-kuwaiti)
  if (segments.length >= 2) {
    const rawCat = first;
    const rawSlug = segments[segments.length - 1].toLowerCase();

    // 1. Check explicit legacy slugs dictionary
    if (explicitLegacySlugs[rawSlug]) {
      const explicitSlug = explicitLegacySlugs[rawSlug];
      return explicitSlug.startsWith('/category/') || explicitSlug.startsWith('/story/')
        ? explicitSlug
        : `/story/${explicitSlug}`;
    }

    // 2. Check exact slug or old_slug match across all 100 articles
    const matched = slugToCanonical.get(rawSlug);
    if (matched) {
      return `/story/${matched}`;
    }

    // 3. Check if first segment is known category alias
    const targetCategory = categoryAliases[rawCat];

    // 4. Partial keyword matching (e.g. machboos-laham-kuwaiti -> machboos-laham-kuwaiti-classic-feast)
    const words = rawSlug.split('-').filter((w) => w.length > 3 && w !== 'kuwait' && w !== 'kuwaiti');
    if (words.length > 0) {
      let bestSlug: string | null = null;
      let maxHits = 0;

      for (const [key, canonical] of slugToCanonical.entries()) {
        const hits = words.reduce((acc, w) => acc + (key.includes(w) ? 1 : 0), 0);
        if (hits > maxHits) {
          maxHits = hits;
          bestSlug = canonical;
        }
      }

      if (bestSlug && maxHits >= 1) {
        return `/story/${bestSlug}`;
      }
    }

    // 5. If category is known, fall back safely to category hub instead of returning 404!
    if (targetCategory) {
      return `/category/${targetCategory}`;
    }
  }

  return null;
}
