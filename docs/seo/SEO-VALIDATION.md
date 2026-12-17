# SEO Validation — revisão V2, 17/12/2026

Base: branch `feat/seo-foundation-v1`, commit `a1e721228e1ec4c1aeafc8df16271553ec1b7b03`, repositório `eduardoaoc/bonsolioreformas-web`. Snapshot conferido contra o GitHub (94/94 SHA de blobs). Não foi alterado o framework, o CSS, o código de animações nem as fotos originais.

## Resultados executados

| Verificação | Real |
|---|---|
| Testes antes | 18/18 aprovados |
| Testes depois | 20/20 Python + 4/4 Node aprovados |
| `python scripts/build_seo.py --check` | HTML, sitemap.xml, robots.txt, llms.txt e _redirects atualizados e idempotentes |
| `node --check js/*.js` (cada arquivo) | Sintaxe aprovada |
| `git diff --check` | Aprovado |
| HTML inicial | es-ES, 1 H1, 8 H2 e 26 H3 nas seções publicáveis de main, excluídos templates e dialogs |
| Title | 40 caracteres, mantido: Reformas en Valencia \| Bonsolio Reformas |
| Description | 139 caracteres; serviços, experiência, clientes e CTA |
| Canonical / OG URL | https://bonsolioreformas.com/ |
| Links e assets | Validação de IDs, âncoras, caminhos de assets e variantes; sem erros nos testes |
| JSON-LD | Um script; GeneralContractor, WebSite, WebPage e ContactPoint WhatsApp aninhado; IDs estáveis; sem ratings, fundação ou endereço inventados |
| Sitemap | XML válido; uma URL publicada canônica indexável, lastmod 2026-12-17; exclusão automática de draft/noindex/canonical alternativo |
| HTTP em preview estático | /, sitemap.xml, robots.txt, llms.txt e OG: 200; inexistente: 404; redirect de fixture: 301 |
| Formulário | Config, campos obrigatórios, destino WhatsApp, fallback e privacidade testados estaticamente; 4 testes JS reais em VM Node para validação, opt-in, URL codificada e eventos sem PII. Interação em navegador pendente. |
| Testemunhos | Prévia local inerte no HTML base e removida no export público; sem exemplos publicados |
| Responsividade e screenshots antes/depois | Não executados: o executável /usr/bin/chromium é um wrapper e o binário de destino está ausente no executor. Capturas das 8 larguras aguardam Chromium. |
| Lighthouse e Core Web Vitals | Não medidos. Não atribuir pontuações ou tempos. |
| GitHub | Permissão pull:true, push:false; alterações implementadas na cópia exata e entregues em patch, não publicadas. |

## Métricas do código (arquivos, não tempos de carregamento)

| Métrica | Antes | Depois |
|---|---:|---:|
| Testes automatizados | 18 | 24 |
| URLs indexáveis no sitemap | 1 | 1 |
| Imagens no conteúdo principal | 8 | 8 |
| Elementos picture responsivos | 7 | 8 |
| Imagens com AVIF e WebP explicitamente em source | 5 | 8 |
| HTML-fonte (bytes, inclui template local) | 47.826 | 49.352 |
| HTML compactado gzip local (bytes) | 10.470 | 10.809 |
| CSS (bytes) | 45.711 | 45.711 |
| CSS gzip local (bytes) | 11.067 | 11.067 |
| JS first-party total (bytes, 4 arquivos) | 23.505 | 23.673 |
| JS gzip local (bytes, arquivos somados) | — | 8.506 |

Aumento de HTML decorre dos srcsets e marcadores, não de novas seções. Os números gzip foram calculados em memória; a transferência real depende do servidor/CDN. Lenis externo não está incluído nessa soma. 52 variantes AVIF/WebP disponíveis no repositório, incluindo variantes de blocos condicionais. O mapa original WebP (175.456 bytes) passa a oferecer AVIF 480px (23.221 bytes, cerca de 87% menor) e AVIF 840px (51.783 bytes, cerca de 70% menor). A variante selecionada depende do viewport e DPR. Originais preservados.

## Verificação visual pendente

Preservados os elementos existentes, classes, ordem das seções, sistema tipográfico, fundo, cards e animações; o mapa recebeu um wrapper picture, e a copy pode alterar naturalmente a quantidade de linhas. Não se pode certificar ausência de regressão visual sem browser. O título da hero ainda alterna municípios em runtime; confirmá-los antes de publicação e decidir se o movimento deve ser separado do H1 estável.

Para reproduzir:

1. `python -m pip install -r requirements-seo.txt`; `python -m playwright install chromium`.
2. Antes de aplicar o patch: servir o snapshot de origem (ex.: `python -m http.server 5050`); executar em outro terminal `python tests/browser_smoke.py --url http://127.0.0.1:5050/ --out test-results/before --baseline`.
3. Aplicar patch e executar `python scripts/build_seo.py --check`; gerar a pasta pública em um novo diretório: `python scripts/build_dist.py dist-v2`.
4. Servir `python scripts/serve_preview.py dist-v2 --port 5051` e executar `python tests/browser_smoke.py --url http://127.0.0.1:5051/ --out test-results/after`.
5. Verificar 320/375/390/414/768/1024/1440/1920px: overflow, textos, cards sticky, menu, teclado, scroll, FAQ, form e console. Comparar também as capturas com o snapshot original. O smoke test cobre movimento reduzido, sem JS, navegação e uma interação em scroll normal.
6. Rodar Lighthouse mobile no ambiente com navegador e host definitivo. Verificar a validação de dados estruturados externa, HTTPS, www/http, headers, cache, indexabilidade, Search Console e Bing após deploy. LCP ≤2,5s, INP ≤200ms, CLS ≤0,1 e objetivos Lighthouse são metas, não resultados certificados.

## Pendências

Não existe backend, CMS, persistência de leads ou migrations nessa stack. O WhatsApp é o contato confirmado. Os dados 10+ anos e mais de 200 clientes satisfeitos foram fornecidos pelo cliente, não auditados externamente; não equivalem a avaliação agregada. Confirmar dados legais, canais, cobertura, projetos e avaliações autênticos, política de privacidade/CMP antes da publicação. O repositório já contém o patch V1 de aproximadamente 6,1 MiB; `dist` o exclui e `.gitignore` evita novos patches acidentais; o arquivo já rastreado não foi removido.
