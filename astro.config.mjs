import { defineConfig } from 'astro/config'
import vercel from '@astrojs/vercel'

export default defineConfig({
  site: 'https://krishna-tholudur.vercel.app',
  adapter: vercel(),
  devToolbar: { enabled: false },
})
