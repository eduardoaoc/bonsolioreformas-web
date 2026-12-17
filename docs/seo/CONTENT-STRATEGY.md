# Content strategy — Home

Objetivo: **reformas en Valencia**. Intenção comercial abrangente, em espanhol de Espanha. Páginas específicas e municípios somente quando publicados e aprovados. Nenhuma nova seção foi criada. A ordem real do commit foi preservada, embora divirja da ordem sugerida no Blueprint.

## Auditoria das seções (ordem real)

| Seção | Classificação | Ação V1 |
| --- | --- | --- |
| Header | Existente, otimização SEO | Navegação acessível, CTA e âncoras reais. Sem links para páginas ausentes. |
| Hero | Existente, otimização SEO | H1 único e exato; kicker e texto local. Mesma arte, monograma, fundo, botões e escala visual principal. Subtítulo integrante do H1 em escala subordinada. |
| Servicios | Existente, otimização SEO | 4 cards existentes, textos naturais. Sem adicionar serviços/cartões novos. |
| Por qué Bonsolio | Existente, melhorias | 6 diferenciais editoriais, sem garantias, equipe própria ou estatísticas não comprovadas. |
| Proceso | Existente, otimização SEO | 4 etapas existentes, compactando os 6 passos do Blueprint sem alterar o layout. |
| Proyectos | Existente, melhorias | 4 cards sobrepostos preservados; rótulos compatíveis com imagens de inspiração, sem bairro, medida ou prazo fictício. H3 e alt contextual. |
| Zonas | Existente, melhorias | Valencia confirmada pelo briefing; municípios não confirmados omitidos. Solicita consulta de disponibilidade. |
| Indicadores | Existente, indisponível para publicação | Template original em `seo/templates/indicators.html`; renderização automática quando houver métricas `verified: true`. Sem dados inventados. |
| FAQ | Existente, otimização SEO | 6 itens existentes, headings e accordion nativo. Removidas faixas de preço, prazo, garantias e alegações não verificadas. |
| Contacto/Footer | Formulário após o FAQ | O formulário prepara a mensagem no navegador e abre o WhatsApp configurado em `business.whatsapp`. Sem JavaScript, o link direto continua disponível. O visitante confirma o envio no WhatsApp. |
| Opiniones | Prévia local após o formulário | Os exemplos aparecem apenas em localhost, loopback ou arquivo local. O export público exclui os exemplos. |
| Antes y después | Inexistente e recomendada | Aguarda autorização individual e pares de fotos reais. |
| Nosotros | Inexistente e recomendada | Aguarda autorização individual e história/dados reais. |
| Blog | Inexistente e opcional (estratégico) | Aguarda autorização individual e artigos originais. |

## Seções a desenvolver — não implementadas

| Seção | Objetivo / SEO / conversão | Posição proposta | Composição visual e interação | Prioridade / dependências |
| --- | --- | --- | --- | --- |
| **Nosotros** | Confiança, relevância institucional para empresa de reformas en Valencia, apresentação de responsáveis e método; reduz incerteza antes do orçamento. H2 `Tu empresa de reformas en Valencia.`; texto do Blueprint e link de contato real. | Após Proceso ou após galeria, conforme aprovação. | Bloco editorial em fundo contínuo, duas colunas (mobile: uma), retrato real e tipografia Geist atual. Entrada sutil por scroll e redução de movimento. | Alta. Nome/razão social, história, equipe, fotos reais, autorização. |
| **Antes y después** | Evidência visual de capacidade; reforça intenção de reformas integrais, cocina e baño; demonstra transformação e aumenta confiança. H2 `El cambio está en los detalles.`. | Logo após Proyectos. | Slider comparativo horizontal, labels Antes/Después, descrição específica, teclado e toque, dimensões fixas para CLS; não substituir fotos atuais. | Alta. Pares reais do mesmo ângulo e permissão; evitar manipulação que induza erro. |
| **Blog** | Cobrir dúvidas informacionais e comerciais, internal linking para serviços publicados, ganho de conteúdo útil e leads. H2 `Ideas para transformar tu hogar.`. | Antes de FAQ (seguindo Blueprint). | 3 cards editoriais, fotografia real, título/descrição breves, link textual para artigos que existem. Entrada discreta; sem carousel obrigatório. | Média. Artigos originais, autor/data, fontes de preços e licenças atualizadas, aprovação editorial. |
| **Formulário de orçamento** (funcionalidade faltante em Contacto, não uma seção nova) | Conversão e captura de lead qualificado; integra objetivo comercial do SEO. | Dentro de Contacto, mantendo rodapé. | Formulário compacto mobile-first, labels, validação e estados de envio; dados tratados apenas em backend. | Alta. Canais oficiais, política de privacidade, backend seguro e mecanismo antispam; consentimento aplicável. |

### Pendências em elementos já existentes

- Indicadores: confirmar valores e significado, não usar percentagem genérica.
- Projetos: enviar fotografias e fatos (tipo, município, escopo), identificar fotos ilustrativas. Criar URLs próprias apenas na fase seguinte.
- Para ativar o link do Google, preencha `business.google_business_url` em `seo/site.json` com a URL pública confirmada da ficha. Sem URL, o ícone é apenas ilustrativo na prévia.
- Para publicar depoimentos autorizados, preencha `business.reviews` com `author`, `quote`, `source` (HTTPS) e `verified: true`. Os campos `service`, `location` e `rating` (inteiro de 1 a 5) são opcionais. A média considera apenas as opiniões exibidas e aparece quando todas têm nota. Não há sincronização com o Google.
- Execute `python scripts/build_seo.py` e exporte com `python scripts/build_dist.py dist` em uma pasta nova. Sem depoimentos verificados, a página exportada mostra apenas o link, se configurado.
- Zonas: confirmar lista efetiva de municípios. Nenhuma página local foi criada.
- Servicios: Blueprint também propõe cartões Reforma de viviendas e Pintura y acabados. Não estavam no grid de 4 cartões e não foram adicionados; confirmar serviços antes da inclusão.
- Contacto: telefone/WhatsApp oficial, e-mail, redes, dados legais e avisos de privacidade. Sem esses dados, **não publicar a página como pronta para captação de leads**.

## Mapeamento de copy e heading

- H1: `Reformas en Valencia. Transformamos tus espacios.`
- Serviços: `Soluciones de reforma para cada espacio.`
- Projetos: `Espacios que hablan por sí solos.`
- Por qué: `Más que una reforma. Una nueva forma de vivir tu espacio.`
- Proceso: `Así comienza tu próxima reforma.`
- Zonas: `Reformas en Valencia y alrededores`.
- FAQ: `Preguntas frecuentes sobre reformas en Valencia`.
- Contato: `Tu próxima reforma empieza aquí.`

Não há meta keywords, stuffing, ou texto oculto para ranqueamento. O conteúdo é renderizado no HTML inicial.
