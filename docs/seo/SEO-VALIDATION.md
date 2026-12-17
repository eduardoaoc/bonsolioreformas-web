# SEO Validation — 16/12/2026

## Resultado real

| Validação | Resultado |
| --- | --- |
| Snapshot GitHub: commit 649040725565fc3787c7b930ce9477afb007b3cf | 15/15 SHA de blobs conferidos |
| `python scripts/build_seo.py --check` | Passou: index.html, sitemap.xml, robots.txt, llms.txt, _redirects |
| `python -m unittest discover -s tests -p 'test_*.py' -v` | 15 testes passaram |
| `node --check js/main.js` e `node --check js/analytics.js` | Passaram |
| `git diff --check` | Passou |
| HTML inicial | lang, H1 exato, H2/H3, canonical, OG/Twitter e ligações internas validados por parser |
| JSON-LD | 1 script, 3 entidades, IDs estáveis e referências resolvidas; nenhuma informação fictícia; validação semântica/Google Rich Results externa ainda não executada |
| Sitemap | XML parseável, 1 URL publicada e canônica, lastmod fixo de alteração real; draft/noindex/canonical alternativo excluídos |
| HTTP em preview estático | /, sitemap.xml, robots.txt, llms.txt, imagem OG: 200; rota inexistente: 404; redirect de fixture: 301 |
| Imagens | 42 variantes AVIF/WebP de 7 originais; 30 variantes usadas nos 5 `<picture>` existentes, 12 para imagens do bloco Indicadores quando ativado; OG 1200×630 |
| Hero 480px AVIF | 37.576 bytes (original PNG 1.925.267 bytes); redução de aproximadamente 98% em mobile, variante escolhida depende de DPR |
| Hero 768px AVIF | 76.043 bytes, aproximadamente 96% menor que o PNG |
| Hero 1254px AVIF | 170.564 bytes, aproximadamente 91% menor que o PNG |
| Capturas antes/depois (320/375/390/414/768/1024/1440/1920) | **Não executadas**: `/usr/bin/chromium` existe somente como wrapper, binário ausente. Tentativa de `playwright install chromium` retornou HTTP 403. |
| Lighthouse / LCP / INP / CLS | **Não medidos**. Metas do Blueprint permanecem metas, não resultados certificados. |
| Backend/formulário | Não existentes na arquitetura atual. Não implementados nesta fase sem endpoints/contatos/privacidade. |
| GitHub | Leitura permitida, escrita negada (`push: false`). O patch foi produzido sobre snapshot exato; não houve push/PR/deploy. |

## Regressão visual

Preservados os tokens de cor, fundo contínuo, imagens originais, classes, semântica de `data-stack`, sticky cards, Lenis, Geist e animações de entrada. O H1 recebeu uma linha subordinada para completar o texto solicitado; ajustes pontuais em flex/heading de projetos, resumo FAQ, fonte em 320px, acessibilidade e suporte `picture`. Os blocos estatísticas e testemunhos não são publicados sem dados verificados; seus templates permanecem. A alteração intencional de copy e remoção de afirmações falsas muda a altura de algumas seções. Não é possível certificar igualdade visual sem capturas no navegador.

## Reprodução local da comparação

1. Instalar `python -m pip install -r requirements-seo.txt` e `python -m playwright install chromium`.
2. Antes de aplicar o patch, servir o snapshot de origem (ex.: `python -m http.server 8001`) e executar `python tests/browser_smoke.py --url http://127.0.0.1:8001/ --out test-results/before --baseline` a partir da cópia com os testes.
3. Aplicar o patch, gerar e servir o export: `python scripts/build_dist.py dist`; `python scripts/serve_preview.py dist --port 8000`.
4. Executar `python tests/browser_smoke.py --url http://127.0.0.1:8000/ --out test-results/after`.
5. Conferir as capturas lado a lado: hero, seções, cards sticky no scroll, menu, quebra de texto, console e navegação. As capturas em `test-results` não são publicadas. O teste verifica overflow, H1, imagens, menu, FAQ, execução reduzida e JS desativado; a conferência visual humana continua necessária.
6. Executar Lighthouse mobile no ambiente com navegador e host definitivo; usar PageSpeed Insights/CrUX quando o domínio estiver acessível e houver dados. Validar LCP, INP, CLS e SEO sem inventar pontuação.

**Gate de publicação:** antes de publicar, confirmar canais de contato oficiais, dados empresariais, privacidade/consentimento, e concluir revisão visual real.
