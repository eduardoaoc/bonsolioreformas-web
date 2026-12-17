# Estratégia de conteúdo — Home, revisão V2

Idioma: es-ES. Intenção principal: encontrar uma empresa de reformas em Valencia e solicitar orçamento. Palavra-chave primária: reformas en Valencia. Secundárias: reformas integrales, reformas de baños, reformas de cocinas, reformas de locales comerciales. Sem metas de densidade artificial.

## Inventário e decisões atuais

| Ordem/elemento | Estado | Função editorial/SEO |
|---|---|---|
| Header | Existente, completo | Links internos por âncoras; CTA de orçamento. |
| Hero | Existente, otimizado | H1 único e proposta comercial concisa; mantém composição e animação atual. |
| Servicios | Existente, otimizado | Quatro H3 com descrições distintas de cada serviço. Cards ainda usam placeholders visuais; fotografias reais pendentes. |
| Por qué elegirnos | Existente, otimizado | Seis diferenciais: atenção, qualidade-preço, acabamentos, planejamento, funcionalidade e comunicação. |
| Proceso | Existente, otimizado | Quatro etapas claras, sem duplicação em Nosotros. |
| Sobre nosotros | Existente, otimizado | Trajetória, 10+ anos de experiência, mais de 200 clientes atendidos e satisfeitos (dados informados pelo cliente); quatro valores em vez de recontar o processo. |
| Proyectos | Existente, otimizado | Quatro cards atuais, claramente identificados como referências visuais; não são apresentados como obras entregues. |
| Zonas | Existente, otimizado | Valencia; mapa orientativo e consulta de disponibilidade nos municípios vizinhos, sem URLs locais vazias. |
| Preguntas frecuentes | Existente, otimizado | Seis perguntas sobre custo, prazo, zona, documentação, serviços e execução em fases. Sem preços e prazos inventados. |
| Contacto | Existente, otimizado | Formulário de orçamento direcionado ao WhatsApp +34 642 933 588. A mensagem é preparada no dispositivo e o visitante confirma seu envio. |
| Opiniones | Existente, precisa de dados reais | Template de prévia local após contato, removido no export público. Não há estrelas falsas publicadas nem AggregateRating. |
| Footer | Existente, otimizado | Texto institucional curto e canais confirmados. |
| Indicadores separados | Preparado, não publicado | Não duplicar os indicadores já apresentados em Nosotros. |
| Antes y después | Inexistente, recomendado | Evidência visual de transformação, depende de pares autênticos. |
| Blog | Inexistente, estratégico/opcional na Home | Recomenda-se página /blog/ independente quando houver conteúdo original, não criar agora. |

## Próximas fases — não implementadas

| Elemento | Objetivo, composição, posição | Prioridade e dependências |
|---|---|---|
| Antes y después | Reforçar confiança e evidência concreta. Após Proyectos; comparação visual acessível por teclado e toque, com labels e descrição específica. | Alta: fotos reais do mesmo ângulo e autorização. |
| Projetos reais | Transformar referências atuais em estudos de caso, mantendo cards; links para páginas de projetos apenas quando publicadas. | Alta: imagens autorizadas, município, tipo e escopo real. |
| Opiniones | Publicar depoimentos autênticos e link à ficha do Google, dentro da seção já criada. | Alta: depoimentos autorizados e URL da ficha. |
| Blog independente | Cobrir dúvidas de intenção informacional, apoiar páginas de serviço e gerar links internos. Índice editorial próprio; link discreto na navegação/rodapé quando houver artigos publicados. Não alongar a Home agora. | Média: conteúdo original, autores, datas, fontes, aprovação. |
| Serviços específicos | Uma página útil por serviço confirmado; portfólio relevante, FAQ, orçamento, links para a Home. | Alta após aprovação: escopo, fotos, conteúdo próprio. |
| Municípios | Páginas locais somente quando existir cobertura efetiva e conteúdo próprio, sem duplicação em massa. | Média: municípios confirmados e evidências locais. |

## Dados pendentes

- Razão social/NIF, canais de chamadas e e-mail, endereço publicável se houver, redes, horário e ficha Google Business.
- Municípios atendidos além de Valencia; o mapa é ilustrativo. A animação atual alterna nomes de municípios no H1 após o carregamento; foi preservada por pedido de integridade visual. Recomenda-se confirmar a lista de cobertura e avaliar separadamente um H1 estável também em runtime.
- Fotos reais de serviços, obras e equipe; fontes dos depoimentos. Não inferir média de estrelas dos mais de 200 clientes.
- Informação legal e política de privacidade definitiva, consentimento/CMP, configuração GA4/GTM e tokens de verificação.
- Histórico detalhado (fundação, responsáveis, especialidades): não inventar.

## Conteúdo gerado

A experiência e o número de clientes vêm de `business.track_record`, assim como as descrições de metadata com prova social. Ausência do registro confirmado remove essas alegações na geração. Reviews e perfil do Google são configurados em `business.reviews` e `business.google_business_url`. O export remove a prévia local. Atualize `content_updated_at` só quando o conteúdo publicado mudar e rode `python scripts/build_seo.py`.
