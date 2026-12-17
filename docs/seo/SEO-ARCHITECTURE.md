# SEO Architecture — Foundation V1 / revisión V2

## Auditoria da origem (V1, histórico)

- Repositório: `eduardoaoc/bonsolioreformas-web`, branch `main`, commit `649040725565fc3787c7b930ce9477afb007b3cf`.
- Snapshot obtido pelo GitHub: todos os 15 blobs foram confrontados com o SHA Git retornado pela API.
- Stack efetivamente presente: HTML estático (`index.html`), CSS (`css/style.css`), JavaScript (`js/main.js`), Geist local WOFF2, imagens locais, Lenis 1.3.27 por CDN, IntersectionObserver, animações CSS e cards sticky. Não existe GSAP, Laravel, Inertia, banco, API, CMS, package.json, migrations ou testes no commit atual.
- O HTML inicial já entrega todo o conteúdo; não é necessário SSR adicional. Não migramos frameworks.
- Problemas anteriores: canonical `.es`, favicon e social image inexistentes; dados fictícios em Schema/FAQ/rodapé; headings de projetos não semânticos; imagens sem alt/dimensões; indicadores e avaliações não verificados.

## Snapshot revisado — V2 (17/12/2026)

- Branch `feat/seo-foundation-v1`, commit `a1e721228e1ec4c1aeafc8df16271553ec1b7b03`; 94/94 blobs confrontados com os SHA do GitHub.
- Stack atual: HTML/CSS/JavaScript estáticos, DM Sans e Instrument Serif locais, Lenis 1.3.27 via CDN, CSS/IntersectionObserver/Web Animations. Não há GSAP nem backend Laravel nesse repositório.
- Seções adicionadas pelo projeto desde V1: Nosotros, imagem/mapa de cobertura, formulário WhatsApp e template de Opiniones. Preservada a ordem atual e os hooks de animação.
- `business.track_record` contém limites inferiores confirmados pelo cliente: anos de experiência e clientes satisfeitos; `verified: true`, `source: "client-provided"`. Não equivale a uma auditoria independente. `SeoManager.about()` gera os elementos existentes, e as variantes de description usam as mesmas informações via `description_with_track_record`/`og_description_with_track_record`. Sem confirmação, badge e reivindicações desaparecem, usando copy neutra.
- `business.metrics` permanece vazio: o bloco adicional de indicadores NÃO é ativado nesta fase.
- O contato WhatsApp confirmado é representado por ContactPoint com URL e idioma; não inferimos um número de chamadas, endereço ou avaliações.
- Todos os oito elementos fotográficos/mapa têm AVIF/WebP e dimensões. O arquivo original é preservado. Para regenerar só as novas imagens: `python scripts/optimize_images.py --only sobre-bonsolio.webp mapa-valencia.webp`.
- O formulário é client-side: validação, aviso de privacidade, mensagem WhatsApp e fallback sem JS. Não armazena leads, não envia dados a um backend; não há migrations. `form_start`, `form_error` e `whatsapp_click` são eventos sem dados pessoais, condicionados ao consentimento e à configuração. O clique não é lead confirmado.

## Decisão arquitetural

A fundação é estática e reaproveitável, com geração no build em Python. Não há servidor de aplicação novo e não há banco de dados nesta fase. O JSON declarativo equivale aos registros editoriais previstos pelo Blueprint, sem criar um segundo backend fictício.

| Entidade lógica | Implementação |
| --- | --- |
| Pages + SeoMetadata | `seo/site.json` → `pages` (estado editorial, metadados, slug, canonical, robots, data significativa, social) |
| BusinessSettings | `seo/site.json` → `business` (somente campos comprovados) |
| Media | `seo/site.json` → `media` (dimensões, alt, variantes, sizes) |
| Redirects | `seo/site.json` → `redirects` (origem, destino e status 301) |
| SeoManager | `scripts/build_seo.py` (validação, resolução, renderização, Structured Data, robots, sitemap, llms.txt, redirects) |
| Otimização de imagens | `scripts/optimize_images.py` (AVIF/WebP com alpha, dimensões, OG, arquivos originais preservados) |
| Publicação estática | `scripts/build_dist.py` (exporta somente páginas publicadas; exclui configs, docs e código interno) |
| Analytics | `js/analytics.js`, preparado mas desligado. Consentimento explícito via CMP antes de carregar GA4/GTM. |

A edição editorial do corpo permanece no `index.html`; os marcadores `<!-- SEO:... START/END -->` são gerados automaticamente. Não editar diretamente o conteúdo entre marcadores. As entidades do Schema usam `#business`, `#website` e `#webpage` com o domínio canônico. Para futuras páginas, `structured_data` permite incluir nós verificados com IDs únicos (Service, OfferCatalog, Article/BlogPosting, BreadcrumbList, ImageObject, VideoObject). Não há `AggregateRating` artificial. A entidade GeneralContractor básica é uma base semântica; não garante elegibilidade a resultados locais ricos.

## Comandos

```bash
python -m pip install -r requirements-seo.txt
python scripts/optimize_images.py  # somente quando novas imagens forem adicionadas
python scripts/build_seo.py
python scripts/build_seo.py --check
python -m unittest discover -s tests -p 'test_*.py' -v
node --test tests/test_contact.cjs  # Node 18+; lógica de formulário, sem browser
python scripts/build_dist.py dist
python scripts/serve_preview.py dist --port 8000
```

A versão `dist` é a única apropriada para publicar no webroot. Não publicar a pasta `.git`, documentação, testes, configurações ou scripts. Os originais das imagens ainda acompanham o output para fallback; o navegador escolhe AVIF/WebP por `picture` onde compatível. Servir com MIME types corretos (`image/avif`, `image/webp`), cache e compressão; não redirecionar todos os 404 para a Home. Validar o host HTTPS e o redirecionamento de www/http para a origem sem www.

## Nova página (futura fase, após aprovação)

1. Criar um arquivo `servicios/exemplo/index.html` usando URLs de assets absolutas (`/css/style.css`, etc.), `lang="es-ES"`, e marcadores `SEO:HEAD START/END`. Inserir conteúdo real e links acessíveis.
2. Registrar no `pages` com `path: "/servicios/exemplo/"`, `file: "servicios/exemplo/index.html"`, `type: "service"`, `status: "draft"`, `index: false`, `follow: true`, título e descrição próprios.
3. Revisar conteúdo e dados. Configurar `canonical: null` para auto-resolução. Só marcar `status: "published"`, `index: true` e `content_updated_at` com a data efetiva de alteração quando a página estiver pronta. O build exige arquivo físico e exclui rascunhos, noindex, canonical alternativo e redirects. O export elimina rascunhos e arquivos internos. A validação HTTP real deve ser feita no host após deploy.
4. Executar os testes e adicionar apenas links que resolvam a página publicada. O sitemap e llms.txt são gerados automaticamente.
5. Alteração de slug publicado: `python scripts/rename_page.py /antigo/ /novo/`. Atualiza o caminho da página e redirecionamentos no registro, achatando cadeias; revise links internos e gere os arquivos novamente. O `_redirects` é compatível com Netlify. Em Apache/LiteSpeed/Nginx, configurar regras 301 equivalentes no host e testar; `scripts/serve_preview.py` implementa 301 reais no preview, não é um servidor de produção.

## Evolução para backend

Se o backend Laravel for reintroduzido, migrar os registros para `pages`, `seo_metadata`, `redirects`, `media` e `business_settings`, seguindo o modelo do Blueprint. A camada deverá gerar metadata/HTML no servidor, validar permissões, controlar publicação e registrar `content_updated_at`. Não foram criadas migrations Laravel em um repositório que não contém Laravel. A API e o formulário seguro (CSRF, rate limit, honeypot, persistência de leads, notificações e política de privacidade) dependem dessa fase; a Home já tem um formulário de preparação de mensagem WhatsApp, sem persistência de leads.

## Analytics e consentimento

Nenhum ID está configurado. Depois de confirmar o CMP e a política de privacidade, editar `ga4_id` OU `gtm_id` e tokens de verificação Google/Bing. A CMP chama `BonsolioAnalytics.setConsent(true)` só após consentimento afirmativo, e `false` na rejeição/revogação. O listener envia apenas nomes de eventos permitidos; não envia campos de contato, números, textos ou query strings. Em GTM, configurar consentimento obrigatório em cada tag, desativar coleta automática de dados pessoais e eventos automáticos de formulários/cliques que possam capturar URLs com parâmetros, e rever os templates. Não há evento `generate_lead` automático: deve ser invocado somente após o backend confirmar sucesso real. A instalação desta camada não equivale a uma CMP nem a uma integração ativa do Analytics.
