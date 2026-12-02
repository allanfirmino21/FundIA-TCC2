// Conferência offline do painel de auditoria (TCC 2, revisão v6, Etapa 3.2).
// Renderiza o componente Analise real com respostas gravadas em
// avaliacao/reauditoria_auditor_21_2026-12-02/interface/respostas/, sem
// chamar a API. Uso: offline.html?r=<nome da resposta>&todos=1 (opcional).
// Não faz parte da aplicação; construído só por vite.offline.config.js.
import { StrictMode, useEffect } from 'react'
import { createRoot } from 'react-dom/client'
import '@fontsource-variable/inter'
import '@fontsource-variable/fraunces'
import './index.css'
import Analise from './components/Analise.jsx'

const respostas = import.meta.glob(
  '../../avaliacao/reauditoria_auditor_21_2026-12-02/interface/respostas/*.json',
  { eager: true, import: 'default' })
const porNome = Object.fromEntries(Object.entries(respostas).map(
  ([caminho, r]) => [caminho.split('/').pop().replace('.json', ''), r]))

const params = new URLSearchParams(window.location.search)
const nome = params.get('r')

function Pagina() {
  useEffect(() => {
    document.querySelectorAll('details.auditoria').forEach((d) => { d.open = true })
    if (params.get('todos')) {
      const caixa = document.querySelector('.filtro-auditoria input')
      if (caixa && !caixa.checked) caixa.click()
    }
    // Captura estática: sem animações; com so=auditoria, só o painel de auditoria.
    const estilo = document.createElement('style')
    estilo.textContent = '*{animation:none!important;transition:none!important}'
    document.head.appendChild(estilo)
    if (params.get('so') === 'auditoria') {
      let no = document.querySelector('details.auditoria')
      while (no && no.tagName !== 'MAIN') {
        for (const irmao of no.parentElement.children) {
          if (irmao !== no && !irmao.classList.contains('aviso-versao')) irmao.style.display = 'none'
        }
        no = no.parentElement
      }
    }
    document.title = `offline: ${nome}`
  }, [])
  if (!nome || !porNome[nome]) {
    return (
      <main className="conteudo">
        <h1>Respostas gravadas</h1>
        <ul>{Object.keys(porNome).sort().map((n) => (
          <li key={n}><a href={`?r=${n}`}>{n}</a></li>))}</ul>
      </main>
    )
  }
  return (
    <div className="layout">
      <main className="conteudo">
        <p className="aviso-versao">Conferência offline: {porNome[nome]._conferencia_offline}</p>
        <Analise resultado={porNome[nome]} />
      </main>
    </div>
  )
}

createRoot(document.getElementById('root')).render(
  <StrictMode><Pagina /></StrictMode>,
)
