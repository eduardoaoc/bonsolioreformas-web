# SEO Blueprint — Bonsolio Reformas

**Página:** Home Page\
**Domínio:** `https://bonsolioreformas.com/`\
**Idioma:** Espanhol castelhano (`es-ES`)\
**Palavra-chave principal:** `reformas en Valencia`\
**Objetivo:** Posicionamento orgânico e geração de pedidos de orçamento.

Analisei inicialmente concorrentes como Reformes València, Reformar Valencia, Proyectos Valencia e Todo Reformas Valencia. Existe um padrão de mercado: páginas específicas de serviços, projetos realizados, cobertura geográfica e conteúdo com intenção comercial. Nossa estratégia será competir nesses pontos, acrescentando qualidade técnica, experiência visual e autoridade local. [reformesvalencia.es](https://www.reformesvalencia.es/?utm_source=chatgpt.com)

# 1. Mapeamento de palavras-chave

## 1.1. Palavras-chave principais

| Palavra-chave                            | Prioridade | Página             |
| ---------------------------------------- | ---------- | ------------------ |
| reformas en Valencia                     | Principal  | Home               |
| empresa de reformas en Valencia          | Muito alta | Home               |
| reformas Valencia                        | Muito alta | Home               |
| reformas en Valencia y alrededores       | Alta       | Home               |
| empresas de reformas Valencia            | Alta       | Home               |
| reformas de viviendas en Valencia        | Alta       | Home               |
| presupuesto de reformas Valencia         | Alta       | Home / Contato     |
| reformas integrales en Valencia          | Muito alta | Serviço específico |
| reformas de baños Valencia               | Alta       | Serviço específico |
| reformas de cocinas Valencia             | Alta       | Serviço específico |
| reformas de pisos Valencia               | Alta       | Serviço específico |
| reformas de locales comerciales Valencia | Alta       | Serviço específico |

A Home deve concentrar-se na intenção comercial geral. As páginas de serviços trabalharão intenções específicas, evitando concorrência interna entre URLs.

## 1.2. Palavras-chave semânticas

Termos que devem aparecer naturalmente no conteúdo, conforme os serviços oferecidos.

| Categoria     | Termos                                  |
| ------------- | --------------------------------------- |
| Construção    | Albañilería, obra, rehabilitación       |
| Ambientes     | Vivienda, piso, baño, cocina, local     |
| Instalações   | Electricidad, fontanería, iluminación   |
| Acabamentos   | Pavimentos, revestimientos, pintura     |
| Comercial     | Presupuesto, empresa, profesionales     |
| Processo      | Planificación, ejecución, materiales    |
| Localização   | Valencia, València, alrededores         |
| Transformação | Renovación, distribución, funcionalidad |

Não estabelecer densidade artificial de palavras-chave.

# 2. Metadados da Home Page

## Title tag

```
<title>Reformas en Valencia | Bonsolio Reformas</title>
```

## Meta description

```
<meta name="description" content="Empresa de reformas en Valencia y alrededores. Reformas integrales, baños, cocinas y viviendas. Cuéntanos tu proyecto y solicita tu presupuesto.">
```

## Configurações gerais

| Propriedade       | Valor                           |
| ----------------- | ------------------------------- |
| Canonical         | `https://bonsolioreformas.com/` |
| Language          | `es-ES`                         |
| HTTP Status       | `200`                           |
| Robots            | `index, follow`                 |
| Open Graph Type   | `website`                       |
| Open Graph Locale | `es_ES`                         |
| Site Name         | Bonsolio Reformas               |
| Charset           | UTF-8                           |
| Theme Color       | `#FFC400`                       |

### Implementação completa no `<head>`

```
<html lang="es-ES">

<head>
    <meta charset="UTF-8">

    <meta name="viewport"
          content="width=device-width, initial-scale=1">

    <title>Reformas en Valencia | Bonsolio Reformas</title>

    <meta name="description"
          content="Empresa de reformas en Valencia y alrededores. Reformas integrales, baños, cocinas y viviendas. Cuéntanos tu proyecto y solicita tu presupuesto.">

    <link rel="canonical"
          href="https://bonsolioreformas.com/">

    <meta name="robots"
          content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">

    <meta name="theme-color" content="#FFC400">

    <meta property="og:type" content="website">

    <meta property="og:locale" content="es_ES">

    <meta property="og:site_name"
          content="Bonsolio Reformas">

    <meta property="og:title"
          content="Reformas en Valencia | Bonsolio Reformas">

    <meta property="og:description"
          content="Transformamos viviendas y espacios en Valencia y alrededores. Descubre nuestros servicios y proyectos.">

    <meta property="og:url"
          content="https://bonsolioreformas.com/">

    <meta property="og:image"
          content="https://bonsolioreformas.com/images/og-home.jpg">

    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">

    <meta name="twitter:card"
          content="summary_large_image">

    <meta name="twitter:title"
          content="Reformas en Valencia | Bonsolio Reformas">

    <meta name="twitter:description"
          content="Tu próximo proyecto empieza con Bonsolio Reformas.">

    <meta name="twitter:image"
          content="https://bonsolioreformas.com/images/og-home.jpg">
</head>
```

A imagem social deverá existir antes da publicação.

Não utilizar `meta keywords`. Não possui benefício de posicionamento no Google.

---

# 3. Copywriting completo da Home Page

Os textos abaixo foram desenvolvidos em espanhol castelhano, equilibrando posicionamento, identidade premium e conversão.

## Seção 01 — Header

| Elemento | Texto                 |
| -------- | --------------------- |
| Menu     | Inicio                |
| Menu     | Servicios             |
| Menu     | Proyectos             |
| Menu     | Nosotros              |
| Menu     | Zonas de actuación    |
| Menu     | Blog                  |
| CTA      | Solicitar presupuesto |

## Seção 02 — Hero

**ID:** `hero`

**Eyebrow:**

REFORMAS · DISEÑO · CONSTRUCCIÓN

**H1:**

Reformas en Valencia. Transformamos tus espacios.

**Descrição:**

Somos Bonsolio Reformas, una empresa de reformas en Valencia y alrededores. Transformamos viviendas y espacios con soluciones adaptadas a tus necesidades, cuidando cada detalle del proyecto.

**CTA principal:** Solicitar presupuesto

**CTA secundário:** Descubrir nuestros proyectos

**Microcopy:** Cuéntanos qué espacio quieres transformar.

### Requisitos técnicos

O H1 deve existir no HTML inicial. As animações GSAP devem atuar apenas na apresentação visual.

Não renderizar o título exclusivamente em canvas, SVG ou através de JavaScript executado após o carregamento.

## Seção 03 — Indicadores

**ID:** `experiencia`

**H2:**

La confianza se construye con resultados.

**Descrição:**

Cada espacio cuenta una historia. Nuestro objetivo es ayudarte a transformar el tuyo con una reforma adaptada a tu forma de vivir.

| Indicador              | Valor       |
| ---------------------- | ----------- |
| Proyectos realizados   | Dados reais |
| Años de experiencia    | Dados reais |
| Clientes satisfechos   | Dados reais |
| Valoración de clientes | Dados reais |

Implementar contadores animados somente quando os dados forem disponibilizados pelo cliente. Caso contrário, ocultar os indicadores.

## Seção 04 — Servicios

**ID:** `servicios`

**Eyebrow:** NUESTROS SERVICIOS

**H2:**

Soluciones de reforma para cada espacio.

**Descrição:**

Desde la renovación de una estancia hasta la transformación completa de una vivienda. En Bonsolio Reformas adaptamos cada proyecto a las necesidades de tu espacio.

### H3 — Reformas integrales

Renovamos viviendas completas, mejorando su distribución, funcionalidad y acabados para adaptarlas a tus necesidades.

**Link:** Ver reformas integrales

### H3 — Reformas de baños

Transformamos baños en espacios funcionales y actuales, aprovechando cada metro cuadrado y cuidando los materiales y acabados.

**Link:** Ver reformas de baños

### H3 — Reformas de cocinas

Creamos cocinas pensadas para el día a día, combinando una distribución práctica, funcionalidad y diseño.

**Link:** Ver reformas de cocinas

### H3 — Reformas de viviendas

Renovamos pisos, casas y diferentes espacios del hogar para mejorar su comodidad y aprovechar todo su potencial.

**Link:** Ver reformas de viviendas

### H3 — Reformas de locales comerciales

Adaptamos espacios comerciales a las necesidades de cada actividad, teniendo en cuenta su imagen, distribución y funcionalidad.

**Link:** Ver reformas de locales

### H3 — Pintura y acabados

Cuidamos los detalles que marcan la diferencia mediante soluciones de pintura, revestimientos y acabados adaptados a cada proyecto.

**Link:** Ver pintura y acabados

## Seção 05 — Proyectos

**ID:** `proyectos`

**Eyebrow:** PROYECTOS SELECCIONADOS

**H2:**

Espacios que hablan por sí solos.

**Descrição:**

Descubre diferentes formas de transformar una vivienda. Cada proyecto refleja la importancia de una buena distribución, la elección de materiales y el cuidado de los detalles.

Cada card deverá apresentar:

| Campo       | Exemplo de formato           |
| ----------- | ---------------------------- |
| Número      | 01                           |
| H3          | Reforma integral de vivienda |
| Localização | Município real               |
| Categoria   | Reforma integral             |
| Imagem      | Fotografia real              |
| CTA         | Ver proyecto                 |

Manter as animações de cards sobrepostos, conforme nossa referência da Profitize.

Cada projeto publicado deverá ter uma URL própria.

## Seção 06 — Por qué Bonsolio

**ID:** `porque-bonsolio`

**Eyebrow:** NUESTRA FORMA DE TRABAJAR

**H2:**

Más que una reforma. Una nueva forma de vivir tu espacio.

**Descrição:**

Sabemos que reformar una vivienda es una decisión importante. Por eso, ponemos el foco en entender tus necesidades y encontrar soluciones que aporten valor a tu espacio.

| H3                               | Descrição                                                                                |
| -------------------------------- | ---------------------------------------------------------------------------------------- |
| Atención personalizada           | Escuchamos tus ideas para entender qué necesitas y cómo quieres transformar tu espacio.  |
| Soluciones a medida              | Cada vivienda es diferente. Adaptamos la propuesta a las características de tu proyecto. |
| Cuidado por los detalles         | Prestamos atención a los materiales, la funcionalidad y los acabados.                    |
| Comunicación durante el proyecto | Apostamos por una comunicación clara durante las diferentes etapas de la reforma.        |
| Compromiso con tu espacio        | Buscamos soluciones que mejoren la comodidad y el aprovechamiento de tu vivienda.        |
| Cercanía local                   | Trabajamos en Valencia y en nuestra área de actuación.                                   |

## Seção 07 — Proceso

**ID:** `proceso`

**H2:**

Así comienza tu próxima reforma.

| Etapa | H3                        | Descrição                                                                             |
| ----- | ------------------------- | ------------------------------------------------------------------------------------- |
| 01    | Cuéntanos tu idea         | Explícanos qué quieres cambiar y cuáles son tus necesidades.                          |
| 02    | Estudiamos tu espacio     | Analizamos las características de la vivienda y las posibilidades de reforma.         |
| 03    | Preparamos tu presupuesto | Definimos el alcance de los trabajos y elaboramos una propuesta adaptada al proyecto. |
| 04    | Planificamos la reforma   | Organizamos las diferentes fases de los trabajos.                                     |
| 05    | Transformamos tu espacio  | Ejecutamos los trabajos acordados para dar forma a tu proyecto.                       |
| 06    | Revisamos el resultado    | Comprobamos los trabajos realizados y los detalles finales.                           |

## Seção 08 — Antes y después

**ID:** `antes-despues`

**H2:**

El cambio está en los detalles.

**Descrição:**

Descubre cómo una nueva distribución, diferentes materiales y unos acabados cuidados pueden transformar por completo un espacio.

Utilizar slider interativo com fotografias reais.

## Seção 09 — Nosotros

**ID:** `nosotros`

**Eyebrow:** CONOCE BONSOLIO

**H2:**

Tu empresa de reformas en Valencia.

**Descrição:**

En Bonsolio Reformas creemos que cada espacio tiene potencial para convertirse en algo mejor. Nuestro trabajo consiste en ayudarte a encontrar soluciones que se adapten a tus necesidades, desde pequeñas renovaciones hasta proyectos de reforma integral.

Apostamos por una forma de trabajar cercana, prestando atención a la funcionalidad, los materiales y los detalles que forman parte de cada proyecto.

Trabajamos en Valencia y alrededores, ayudando a nuestros clientes a transformar sus espacios.

**CTA:** Conoce Bonsolio Reformas

## Seção 10 — Opiniones

**ID:** `opiniones`

**H2:**

La experiencia de nuestros clientes.

**Descrição:**

Conoce las experiencias de quienes han confiado en Bonsolio Reformas para transformar sus espacios.

Utilizar avaliações verificáveis. Ocultar a seção caso ainda não existam avaliações disponíveis.

## Seção 11 — Zonas de actuación

**ID:** `zonas`

**Eyebrow:** CERCA DE TI

**H2:**

Reformas en Valencia y alrededores.

**Descrição:**

¿Estás pensando en reformar tu vivienda en Valencia o en alguno de los municipios cercanos? Cuéntanos dónde se encuentra tu proyecto y descubre cómo podemos ayudarte.

### H3 — Valencia capital

Podemos trabalhar referências geográficas como:

- Ruzafa
- Patraix
- Benimaclet
- Campanar
- Quatre Carreres
- El Cabanyal
- Ciutat Vella

### H3 — Municipios cercanos

| Município candidato | URL futura                   |
| ------------------- | ---------------------------- |
| Torrent             | `/zonas/torrent/`            |
| Paterna             | `/zonas/paterna/`            |
| Mislata             | `/zonas/mislata/`            |
| Burjassot           | `/zonas/burjassot/`          |
| Picassent           | `/zonas/picassent/`          |
| Catarroja           | `/zonas/catarroja/`          |
| Albal               | `/zonas/albal/`              |
| Silla               | `/zonas/silla/`              |
| Paiporta            | `/zonas/paiporta/`           |
| Aldaia              | `/zonas/aldaia/`             |
| Alaquàs             | `/zonas/alaquas/`            |
| Manises             | `/zonas/manises/`            |
| Massanassa          | `/zonas/massanassa/`         |
| Bétera              | `/zonas/betera/`             |
| Alboraya            | `/zonas/alboraya/`           |
| Riba-roja de Túria  | `/zonas/riba-roja-de-turia/` |

Publicar somente municípios realmente atendidos. Os links deverão aparecer quando as respectivas páginas estiverem publicadas.

## Seção 12 — Blog

**ID:** `blog`

**H2:**

Ideas para transformar tu hogar.

**Descrição:**

Descubre consejos, materiales, tendencias e información práctica para planificar tu próxima reforma en Valencia.

### Primeiras publicações propostas

| Artigo                                                    | Intenção      |
| --------------------------------------------------------- | ------------- |
| ¿Cuánto cuesta una reforma integral en Valencia?          | Comercial     |
| ¿Qué debes saber antes de reformar tu vivienda?           | Informacional |
| ¿Cuánto cuesta reformar un baño en Valencia?              | Comercial     |
| ¿Qué permisos necesito para reformar mi piso en Valencia? | Informacional |
| ¿Cuánto tiempo tarda una reforma integral?                | Comercial     |
| Cómo elegir una empresa de reformas en Valencia           | Comercial     |

Os preços e informações sobre licenças deverão ser pesquisados e validados antes da publicação.

## Seção 13 — FAQ

**ID:** `preguntas-frecuentes`

**H2:**

Preguntas frecuentes sobre reformas en Valencia.

### H3 — ¿Cuánto cuesta una reforma integral en Valencia?

El precio depende de la superficie de la vivienda, el estado de las instalaciones, los materiales seleccionados y el alcance de los trabajos. Para conocer el coste de tu proyecto, lo más recomendable es solicitar un presupuesto personalizado.

### H3 — ¿Qué tipos de reformas realizáis?

Realizamos diferentes tipos de reformas de viviendas, incluyendo reformas integrales, cocinas, baños y renovaciones de espacios, según las necesidades de cada proyecto.

### H3 — ¿Cuánto tiempo tarda una reforma integral?

La duración depende del tamaño de la vivienda, la complejidad de los trabajos y la disponibilidad de materiales. Cada proyecto requiere una planificación específica.

### H3 — ¿Realizáis reformas fuera de Valencia capital?

Trabajamos en Valencia y diferentes municipios cercanos. Contacta con nosotros para confirmar la disponibilidad en tu localidad.

### H3 — ¿Necesito permisos para reformar mi vivienda?

Depende del tipo de reforma y de la normativa municipal aplicable. Algunas actuaciones requieren una declaración responsable, comunicación previa o licencia urbanística. Es importante comprobar los requisitos antes de comenzar los trabajos.

### H3 — ¿Puedo reformar mi vivienda por fases?

En determinados proyectos es posible organizar los trabajos por etapas. La viabilidad depende del estado de la vivienda, las instalaciones y el alcance de la reforma.

### H3 — ¿Cómo puedo solicitar un presupuesto?

Puedes contactar con Bonsolio Reformas mediante nuestro formulario, teléfono o WhatsApp. Cuéntanos qué quieres reformar y dónde se encuentra tu vivienda para que podamos valorar tu proyecto.

## Seção 14 — Contacto

**ID:** `contacto`

**Eyebrow:** EMPECEMOS

**H2:**

Tu próxima reforma empieza aquí.

**Descrição:**

Cuéntanos qué espacio quieres transformar. Hablemos de tus ideas y de cómo podemos ayudarte a convertirlas en realidad.

**CTA:** Solicitar presupuesto

### Formulário

| Campo                  | Obrigatório            |
| ---------------------- | ---------------------- |
| Nombre                 | Sim                    |
| Teléfono               | Sim                    |
| Correo electrónico     | Não                    |
| Municipio              | Sim                    |
| Tipo de reforma        | Sim                    |
| Cuéntanos tu proyecto  | Não                    |
| Política de privacidad | Confirmação de leitura |

**Mensagem de sucesso:**

Gracias por contactar con Bonsolio Reformas. Hemos recibido tu solicitud.

## Seção 15 — Footer

**Descrição institucional:**

Bonsolio Reformas. Empresa de reformas en Valencia y alrededores. Transformamos viviendas y espacios con soluciones adaptadas a cada proyecto.

**Colunas:** Empresa, Servicios, Zonas de actuación, Contacto e informações legais.

---

# 4. Hierarquia semântica HTML

```
<body>

    <header>
        <nav aria-label="Navegación principal"></nav>
    </header>

    <main id="main-content">

        <section id="hero">
            <h1>Reformas en Valencia. Transformamos tus espacios.</h1>
        </section>

        <section id="experiencia">
            <h2>La confianza se construye con resultados.</h2>
        </section>

        <section id="servicios">
            <h2>Soluciones de reforma para cada espacio.</h2>

            <article>
                <h3>Reformas integrales</h3>
            </article>
        </section>

        <section id="proyectos">
            <h2>Espacios que hablan por sí solos.</h2>
        </section>

        <section id="porque-bonsolio">
            <h2>Más que una reforma.</h2>
        </section>

        <section id="proceso">
            <h2>Así comienza tu próxima reforma.</h2>
        </section>

        <section id="antes-despues">
            <h2>El cambio está en los detalles.</h2>
        </section>

        <section id="nosotros">
            <h2>Tu empresa de reformas en Valencia.</h2>
        </section>

        <section id="opiniones">
            <h2>La experiencia de nuestros clientes.</h2>
        </section>

        <section id="zonas">
            <h2>Reformas en Valencia y alrededores.</h2>
        </section>

        <section id="blog">
            <h2>Ideas para transformar tu hogar.</h2>
        </section>

        <section id="preguntas-frecuentes">
            <h2>Preguntas frecuentes sobre reformas en Valencia.</h2>
        </section>

        <section id="contacto">
            <h2>Tu próxima reforma empieza aquí.</h2>
        </section>

    </main>

    <footer></footer>

</body>
```

Utilizar um H1 principal. Todos os textos precisam estar acessíveis no HTML renderizado. Não utilizar headings apenas para determinar tamanho de fonte.

---

# 5. SEO técnico — Backend

Esta parte é fundamental. O SEO não deve ficar limitado aos componentes do frontend.

## 5.1. Arquitetura de serviços SEO

Adaptar à stack existente, sem reescrever desnecessariamente o projeto.

```
SEO/
├── SeoManager
├── MetadataResolver
├── CanonicalResolver
├── SitemapGenerator
├── RobotsGenerator
├── StructuredDataBuilder
├── RedirectManager
├── SocialMetadataBuilder
├── LlmsTxtGenerator
└── IndexabilityValidator
```

### Responsabilidades

| Serviço               | Responsabilidade                    |
| --------------------- | ----------------------------------- |
| SeoManager            | Centralização das configurações SEO |
| MetadataResolver      | Title e description                 |
| CanonicalResolver     | URLs canônicas                      |
| SitemapGenerator      | Sitemap XML dinâmico                |
| RobotsGenerator       | Diretivas para crawlers             |
| StructuredDataBuilder | JSON-LD                             |
| RedirectManager       | Redirecionamentos permanentes       |
| SocialMetadataBuilder | Open Graph e Twitter Cards          |
| LlmsTxtGenerator      | Arquivo experimental para IA        |
| IndexabilityValidator | Validação de páginas indexáveis     |

## 5.2. Banco de dados

Preparar o backend para futuras publicações e páginas locais.

### Tabela `seo_metadata`

| Campo              | Tipo sugerido    |
| ------------------ | ---------------- |
| id                 | BIGINT           |
| seoable_type       | VARCHAR          |
| seoable_id         | BIGINT           |
| meta_title         | VARCHAR          |
| meta_description   | TEXT             |
| canonical_url      | VARCHAR nullable |
| primary_keyword    | VARCHAR          |
| secondary_keywords | JSON             |
| robots_index       | BOOLEAN          |
| robots_follow      | BOOLEAN          |
| og_title           | VARCHAR nullable |
| og_description     | TEXT nullable    |
| og_image_id        | BIGINT nullable  |
| structured_data    | JSON nullable    |
| created_at         | TIMESTAMP        |
| updated_at         | TIMESTAMP        |

Relacionamento polimórfico para páginas, artigos, serviços, projetos e municípios.

As palavras-chave armazenadas servirão para gestão editorial. Não deverão gerar `meta keywords`.

### Tabela `pages`

| Campo              | Tipo sugerido  |
| ------------------ | -------------- |
| id                 | BIGINT         |
| title              | VARCHAR        |
| slug               | VARCHAR UNIQUE |
| page_type          | VARCHAR        |
| content            | JSON           |
| status             | ENUM           |
| published_at       | TIMESTAMP      |
| content_updated_at | TIMESTAMP      |
| created_at         | TIMESTAMP      |
| updated_at         | TIMESTAMP      |

Tipos de página:

```
home
institutional
service
location
project
article
legal
```

Status:

```
draft
published
archived
```

### Tabela `redirects`

| Campo            | Tipo sugerido  |
| ---------------- | -------------- |
| id               | BIGINT         |
| source_path      | VARCHAR UNIQUE |
| destination_path | VARCHAR        |
| status_code      | SMALLINT       |
| is_active        | BOOLEAN        |
| created_at       | TIMESTAMP      |

Quando um slug publicado for alterado, gerar automaticamente um redirect 301 da URL antiga.

Evitar loops e cadeias de redirecionamentos.

### Tabela `media`

| Campo        | Tipo sugerido    |
| ------------ | ---------------- |
| id           | BIGINT           |
| filename     | VARCHAR          |
| storage_path | VARCHAR          |
| mime_type    | VARCHAR          |
| alt_text     | VARCHAR nullable |
| caption      | TEXT nullable    |
| width        | INTEGER          |
| height       | INTEGER          |
| size_bytes   | BIGINT           |
| created_at   | TIMESTAMP        |
| updated_at   | TIMESTAMP        |

### Tabela `business_settings`

| Campo               | Finalidade                 |
| ------------------- | -------------------------- |
| business_name       | Nome comercial             |
| legal_name          | Razão social               |
| tax_id              | NIF/CIF                    |
| phone               | Telefone                   |
| whatsapp            | WhatsApp                   |
| email               | E-mail                     |
| address             | Endereço, quando aplicável |
| postal_code         | Código postal              |
| locality            | Município                  |
| region              | Comunidade autônoma        |
| country             | País                       |
| opening_hours       | Horário                    |
| service_areas       | Áreas atendidas            |
| social_profiles     | Redes oficiais             |
| google_business_url | Perfil empresarial         |
| logo_id             | Logotipo                   |

Essa tabela será a fonte central das informações empresariais. Evitar dados divergentes entre footer, páginas, metadados e JSON-LD.

---

# 6. Structured Data — JSON-LD

Utilizaremos `GeneralContractor` como entidade principal da empresa.

Implementação inicial da Home:

```
<script type="application/ld+json">
{
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "GeneralContractor",
            "@id": "https://bonsolioreformas.com/#business",
            "name": "Bonsolio Reformas",
            "url": "https://bonsolioreformas.com/",
            "description": "Empresa de reformas en Valencia y alrededores.",
            "areaServed": {
                "@type": "City",
                "name": "Valencia"
            }
        },
        {
            "@type": "WebSite",
            "@id": "https://bonsolioreformas.com/#website",
            "url": "https://bonsolioreformas.com/",
            "name": "Bonsolio Reformas",
            "inLanguage": "es-ES",
            "publisher": {
                "@id": "https://bonsolioreformas.com/#business"
            }
        },
        {
            "@type": "WebPage",
            "@id": "https://bonsolioreformas.com/#webpage",
            "url": "https://bonsolioreformas.com/",
            "name": "Reformas en Valencia | Bonsolio Reformas",
            "description": "Empresa de reformas en Valencia y alrededores.",
            "inLanguage": "es-ES",
            "isPartOf": {
                "@id": "https://bonsolioreformas.com/#website"
            },
            "about": {
                "@id": "https://bonsolioreformas.com/#business"
            },
            "mainEntity": {
                "@id": "https://bonsolioreformas.com/#business"
            }
        }
    ]
}
</script>
```

## Expansão dinâmica

Quando os dados estiverem disponíveis, adicionar:

| Propriedade               | Condição                         |
| ------------------------- | -------------------------------- |
| telephone                 | Telefone confirmado              |
| email                     | E-mail confirmado                |
| logo                      | Imagem oficial disponível        |
| image                     | Fotografias reais                |
| address                   | Endereço legítimo e publicável   |
| geo                       | Localização empresarial válida   |
| sameAs                    | Redes sociais oficiais           |
| openingHoursSpecification | Horários reais                   |
| areaServed                | Municípios confirmados           |
| hasOfferCatalog           | Serviços efetivamente oferecidos |

Não inventar endereço comercial em Valencia.

Não implementar avaliações artificiais ou `AggregateRating` com a finalidade de gerar estrelas para a própria empresa no Google.

A configuração inicial é semanticamente válida como base, mas não contém todas as propriedades exigidas para elegibilidade aos recursos específicos de LocalBusiness do Google. [Google for Developers](https://developers.google.com/search/docs/appearance/structured-data/local-business?utm_source=chatgpt.com)

---

# 7. Sitemap XML

## Endpoint

```
GET /sitemap.xml
```

Inicialmente:

```
<?xml version="1.0" encoding="UTF-8"?>

<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">

    <url>
        <loc>https://bonsolioreformas.com/</loc>
    </url>

</urlset>
```

Conforme o crescimento:

```
/sitemap.xml
/sitemaps/pages.xml
/sitemaps/services.xml
/sitemaps/locations.xml
/sitemaps/projects.xml
/sitemaps/articles.xml
/sitemaps/images.xml
```

### Regras de geração

| Condição                     | Sitemap |
| ---------------------------- | ------- |
| Página publicada e indexável | Incluir |
| Página em rascunho           | Excluir |
| Página com noindex           | Excluir |
| Página administrativa        | Excluir |
| URL redirecionada            | Excluir |
| URL com erro 404             | Excluir |
| URL não canônica             | Excluir |

O campo `lastmod` deverá representar alterações significativas no conteúdo. Não atualizar todas as datas automaticamente a cada requisição.

---

# 8. Robots.txt

```
User-agent: *
Disallow: /admin/
Disallow: /dashboard/
Disallow: /api/
Disallow: /preview/

Sitemap: https://bonsolioreformas.com/sitemap.xml
```

Adaptar os caminhos à estrutura real do projeto.

Não bloquear arquivos CSS, JavaScript ou imagens necessários à renderização.

O `robots.txt` não protege informações privadas. Áreas administrativas precisam de autenticação e autorização no backend.

---

# 9. SEO para inteligência artificial

Google AI Overviews, ChatGPT, Gemini, Perplexity e outros mecanismos.

A documentação atual do Google confirma que os fundamentos tradicionais de SEO continuam sendo a base para descoberta em mecanismos generativos. Não existe markup especial obrigatório para aparecer nas respostas de IA. [Google for Developers](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide?content_language=English\&utm_source=chatgpt.com)

## Arquivos recomendados

| Arquivo       | Prioridade             |
| ------------- | ---------------------- |
| sitemap.xml   | Obrigatório no projeto |
| robots.txt    | Obrigatório no projeto |
| JSON-LD       | Alta                   |
| llms.txt      | Experimental           |
| llms-full.txt | Opcional               |
| aiomap.xml    | Não prioritário        |

## Implementação do llms.txt

```
# Bonsolio Reformas

> Empresa de reformas en Valencia y alrededores, España.

Bonsolio Reformas ofrece soluciones de reforma
adaptadas a las necesidades de viviendas y espacios.

## Información principal

- [Inicio](https://bonsolioreformas.com/)

## Ámbito geográfico

Valencia, Comunitat Valenciana, España.

## Idioma

Español de España.
```

O backend deverá adicionar automaticamente os serviços, projetos, artigos e municípios quando forem publicados.

Não incluir conteúdo privado ou URLs inexistentes.

---

# 10. SEO de imagens

Todas as fotografias devem possuir nomes descritivos.

| Incorreto       | Correto                        |
| --------------- | ------------------------------ |
| IMG_2034.jpg    | reforma-cocina-valencia.webp   |
| foto1.png       | reforma-bano-valencia.webp     |
| image-final.jpg | reforma-integral-vivienda.webp |
| DSC003.jpg      | salon-reformado-torrent.webp   |

Exemplo:

```
<img
    src="/images/reforma-cocina-valencia.webp"
    alt="Cocina reformada con mobiliario blanco y encimera de madera"
    width="1200"
    height="800"
    loading="lazy"
    decoding="async">
```

### Pipeline de processamento

| Recurso        | Implementação             |
| -------------- | ------------------------- |
| Formatos       | AVIF e WebP               |
| Responsividade | `srcset` e `sizes`        |
| Compressão     | Automática                |
| Dimensões      | Width e height explícitos |
| Lazy loading   | Imagens abaixo da dobra   |
| Hero           | Carregamento prioritário  |
| CDN            | Quando disponível         |
| Alt text       | Descritivo e contextual   |

Imagens decorativas devem utilizar `alt=""`.

Não adicionar Valencia artificialmente a todas as descrições.

---

# 11. Performance e animações GSAP

Nossa identidade visual deve ser preservada sem sacrificar performance.

| Métrica                       | Meta     |
| ----------------------------- | -------- |
| LCP                           | ≤ 2,5 s  |
| INP                           | ≤ 200 ms |
| CLS                           | ≤ 0,1    |
| Lighthouse SEO                | 100      |
| Lighthouse Performance Mobile | 90+      |
| Lighthouse Accessibility      | 95+      |
| Lighthouse Best Practices     | 95+      |

### Requisitos de implementação

| Componente    | Regra                                   |
| ------------- | --------------------------------------- |
| Preloader     | Não bloquear o conteúdo principal       |
| GSAP          | Priorizar transform e opacity           |
| ScrollTrigger | Inicializar quando necessário           |
| Hero          | Não utilizar lazy loading na imagem LCP |
| Fontes        | WOFF2 e font-display swap               |
| JavaScript    | Code splitting                          |
| CSS           | Minificação                             |
| Cache         | Assets versionados                      |
| Mobile        | Sem overflow horizontal                 |
| Animações     | Respeitar prefers-reduced-motion        |
| Conteúdo      | Acessível sem animações                 |
| HTML          | SSR ou pré-renderização                 |

Testar obrigatoriamente nos seguintes breakpoints:

```
320px
375px
390px
414px
768px
1024px
1440px
1920px
```

---

# 12. Links internos da Home

| Origem   | Texto âncora               | Destino                           |
| -------- | -------------------------- | --------------------------------- |
| Serviços | Reformas integrales        | `/servicios/reformas-integrales/` |
| Serviços | Reformas de baños          | `/servicios/reformas-banos/`      |
| Serviços | Reformas de cocinas        | `/servicios/reformas-cocinas/`    |
| Serviços | Reformas de viviendas      | `/servicios/reformas-viviendas/`  |
| Serviços | Reformas de locales        | `/servicios/reformas-locales/`    |
| Projetos | Ver nuestros proyectos     | `/proyectos/`                     |
| Nosotros | Conoce Bonsolio Reformas   | `/nosotros/`                      |
| Zonas    | Reformas en Torrent        | `/zonas/torrent/`                 |
| Zonas    | Reformas en Paterna        | `/zonas/paterna/`                 |
| Blog     | Descubre nuestros consejos | `/blog/`                          |
| CTA      | Solicitar presupuesto      | `/#contacto`                      |

Todos os links devem utilizar elementos `<a href="">` rastreáveis.

**Não criar links para páginas ainda inexistentes.** Enquanto não forem publicadas, utilizar as respectivas seções da Home.

---

# 13. Analytics e conversões

Preparar o projeto para Google Analytics 4, Google Tag Manager e Search Console.

## Eventos

| Evento                     | Gatilho                        |
| -------------------------- | ------------------------------ |
| `generate_lead`            | Formulário enviado com sucesso |
| `whatsapp_click`           | Clique no WhatsApp             |
| `phone_click`              | Clique no telefone             |
| `email_click`              | Clique no e-mail               |
| `quote_cta_click`          | Clique em orçamento            |
| `view_service`             | Visualização de serviço        |
| `view_project`             | Visualização de projeto        |
| `view_location`            | Visualização de página local   |
| `form_start`               | Início do formulário           |
| `form_error`               | Erro no envio                  |
| `before_after_interaction` | Interação antes/depois         |

Não transmitir nomes, telefones ou e-mails ao GA4.

Implementar consentimento de cookies adequado, com ferramentas não essenciais bloqueadas antes do consentimento aplicável.

## Segurança do formulário

| Requisito     | Implementação                       |
| ------------- | ----------------------------------- |
| Validação     | Backend e frontend                  |
| Antispam      | Honeypot ou Turnstile               |
| Rate limiting | Limitar abusos                      |
| CSRF          | Quando aplicável                    |
| Sanitização   | Dados recebidos                     |
| Persistência  | Banco de dados                      |
| Notificação   | E-mail comercial                    |
| Privacidade   | Política e finalidade de tratamento |
| Analytics     | Conversão após sucesso real         |