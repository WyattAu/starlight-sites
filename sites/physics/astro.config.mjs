import mdx from '@astrojs/mdx'
import sitemap from '@astrojs/sitemap'
import solidJs from '@astrojs/solid-js'
import starlight from '@astrojs/starlight'
import tailwindcss from '@tailwindcss/vite'
import { defineConfig } from 'astro/config'
import compress from 'astro-compress'
import rehypeKatex from 'rehype-katex'
import remarkMath from 'remark-math'
import { cloudflareAnalytics } from '../../shared/config/analytics.mjs'
import { clientOnlyDirectives } from '../../shared/integrations/client-only-directives'
import lazyImages from '../../shared/integrations/lazy-images/index.mjs'

export default defineConfig({
  site: 'https://physics.wyattau.com',
  output: 'static',
  integrations: [
    starlight({
      title: 'Physics',
      pagefind: false,
      expressiveCode: { themes: ['dracula', 'github-light'] },
      description:
        'Free physics study notes and revision guide with worked examples covering classical mechanics, electromagnetism, quantum mechanics, and more.',

      components: {
        PageFrame: './src/components/starlight/PageFrame.astro',
        Header: './src/components/starlight/Header.astro',
        Hero: './src/components/starlight/Hero.astro',
        ThemeProvider: './src/components/starlight/ThemeProvider.astro',
        Head: './src/components/starlight/Head.astro',
        PageTitle: './src/components/starlight/PageTitle.astro',
        SiteTitle: './src/components/starlight/SiteTitle.astro',
        Footer: './src/components/starlight/Footer.astro',
        MarkdownContent: './src/components/starlight/MarkdownContent.astro',
        Search: './src/components/starlight/Search.astro',
      },
      defaultLocale: 'root',
      locales: {
        root: { label: 'English', lang: 'en' },
        zh: { label: '简体中文', lang: 'zh' },
      },
      sidebar: [
        { label: 'Study Hub', slug: 'hub' },
        { label: 'Introduction', slug: 'intro' },
        {
          label: 'The Course',
          items: [{ autogenerate: { directory: 'course' } }],
          collapsed: false,
        },
        { label: 'Practice Test', slug: 'practice-test-mega' },
        {
          label: 'Classical Mechanics',
          items: [{ autogenerate: { directory: '1-classical-mechanics' } }],
          collapsed: true,
        },
        {
          label: 'Thermal Physics',
          items: [{ autogenerate: { directory: '2-thermal-physics' } }],
          collapsed: true,
        },
        {
          label: 'Electromagnetism',
          items: [{ autogenerate: { directory: '3-electromagnetism' } }],
          collapsed: true,
        },
        {
          label: 'Optics And Waves',
          items: [{ autogenerate: { directory: '4-optics-and-waves' } }],
          collapsed: true,
        },
        {
          label: 'Quantum Mechanics',
          items: [{ autogenerate: { directory: '5-quantum-mechanics' } }],
          collapsed: true,
        },
        {
          label: 'Solid State Physics',
          items: [{ autogenerate: { directory: '6-solid-state-physics' } }],
          collapsed: true,
        },
        {
          label: 'Particle Physics And Cosmology',
          items: [{ autogenerate: { directory: '7-particle-physics-and-cosmology' } }],
          collapsed: true,
        },
        { label: 'About', slug: 'about' },
        { label: 'Glossary', slug: 'glossary' },
      ],
      head: [
        ...cloudflareAnalytics(),
        { tag: 'script', attrs: { type: 'module', src: '/web-vitals.js' } },
        { tag: 'link', attrs: { rel: 'manifest', href: '/manifest.json' } },
        { tag: 'meta', attrs: { name: 'theme-color', content: '#4cc9f0' } },
        {
          tag: 'link',
          attrs: {
            rel: 'preload',
            href: '/fonts/Inter-latin.woff2',
            as: 'font',
            type: 'font/woff2',
            crossorigin: true,
          },
        },
        {
          tag: 'link',
          attrs: {
            rel: 'preload',
            href: '/fonts/JetBrainsMono-latin.woff2',
            as: 'font',
            type: 'font/woff2',
            crossorigin: true,
          },
        },
        {
          tag: 'link',
          attrs: {
            rel: 'stylesheet',
            href: '/katex/katex.min.css',
          },
        },
        {
          tag: 'meta',
          attrs: {
            property: 'og:image',
            content: 'https://physics.wyattau.com/img/social-card.svg',
          },
        },
        {
          tag: 'script',
          attrs: { type: 'application/ld+json' },
          content: JSON.stringify({
            '@context': 'https://schema.org',
            '@type': 'WebSite',
            name: 'Physics',
            description: 'Free physics study notes and revision guide with worked examples',
            url: 'https://physics.wyattau.com',
            publisher: {
              '@type': 'Organization',
              name: "Wyatt's Notes",
              url: 'https://wyattsnotes.wyattau.com',
            },
          }),
        },
      ],
      customCss: [
        './src/styles/custom.css',
        './src/styles/site-nav.css',
        './src/styles/design-system.css',
        './src/styles/themes.css',
        './src/styles/components.css',
        './src/styles/utilities.css',
      ],
    }),
    mdx({ remarkPlugins: [remarkMath], rehypePlugins: [rehypeKatex] }),
    solidJs(),
    sitemap(),
    compress(),
  ],
  vite: {
    plugins: [tailwindcss()],
    resolve: {
      alias: {
        '@components': new URL('./src/components', import.meta.url).pathname,
        '@': new URL('./src', import.meta.url).pathname,
      },
    },
  },
  markdown: {
    remarkPlugins: [remarkMath, clientOnlyDirectives],
    rehypePlugins: [rehypeKatex, lazyImages],
  },
})
