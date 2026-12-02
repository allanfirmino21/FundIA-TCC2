// Build da página de conferência offline do painel de auditoria (TCC 2,
// Etapa 3.2). Não altera o build da aplicação (vite.config.js).
// Uso: npx vite build --config vite.offline.config.js
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { fileURLToPath } from 'node:url'

const saida = fileURLToPath(new URL(
  '../avaliacao/reauditoria_auditor_21_2026-12-02/interface/build', import.meta.url))

export default defineConfig({
  plugins: [react()],
  base: './',
  build: {
    outDir: saida,
    emptyOutDir: true,
    rollupOptions: { input: fileURLToPath(new URL('./offline.html', import.meta.url)) },
  },
})
