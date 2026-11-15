import { defineMiddleware } from 'astro:middleware';
import { resolveLegacyRedirect } from '@/lib/legacyRedirects';

export const onRequest = defineMiddleware(async (context, next) => {
  const url = context.url;
  const host = context.request.headers.get('host') || url.host;
  const proto = context.request.headers.get('x-forwarded-proto') || url.protocol.replace(':', '');

  const isWww = host.startsWith('www.');
  const isHttp = proto === 'http' && !host.includes('localhost') && !host.includes('127.0.0.1');

  // Check for legacy URL architecture redirects (e.g. /ahl-aldeira/al-sayyab -> /story/...)
  const legacyTarget = resolveLegacyRedirect(url.pathname);
  if (legacyTarget) {
    const cleanHost = host.replace(/^www\./i, '');
    const targetUrl = `https://${cleanHost}${legacyTarget}${url.search}`;
    return context.redirect(targetUrl, 301);
  }

  // Force non-www and HTTPS in production
  if (isWww || isHttp) {
    const cleanHost = host.replace(/^www\./i, '');
    const targetUrl = `https://${cleanHost}${url.pathname}${url.search}`;
    return context.redirect(targetUrl, 301);
  }

  return next();
});
