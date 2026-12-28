# Bonsolio Reformas — publicação na VPS

Hostinger KVM 2, Ubuntu 26.04 LTS. Site HTML/CSS/JS estático, sem banco, sem
servidor Python em produção. Nginx + Let's Encrypt; os demais serviços da VPS
não devem ser alterados. O IP informado: 2.24.53.150.

## 1. DNS

No provedor de DNS do domínio (Hostinger, se os nameservers forem da Hostinger):

| Tipo | Nome | Valor |
| ---- | ---- | ----- |
| A | @ | 2.24.53.150 |
| CNAME | www | bonsolioreformas.com |

Se houver A/AAAA/CNAME conflitante no mesmo nome, ajuste somente esses registros.
Não altere MX/TXT de e-mail. Não adicione AAAA sem IPv6 configurado no servidor.
Confirme com `nslookup bonsolioreformas.com` e `nslookup www.bonsolioreformas.com`.
Em caso de proxy DNS/CDN, ajuste a estratégia de validação antes de emitir TLS.

## 2. Verificação da VPS

No PowerShell do Windows:

```powershell
ssh root@2.24.53.150
```

Não encerre serviços existentes. No Ubuntu, rode:

```bash
ss -lntp | grep -E ':(80|443)\b' || true
command -v nginx || true
systemctl is-active nginx apache2 2>/dev/null || true
command -v docker && docker ps
ufw status
```

Se as portas 80/443 estiverem ocupadas por Apache, Caddy, Traefik ou outros
proxies, não instale outro listener: adaptar o site à infraestrutura existente.
Se já houver Nginx, confira `nginx -T` e não substitua configurações de outros
domínios. Estes comandos assumem Nginx Ubuntu, não um container/painel.

Em uma VPS livre, ou com Nginx compatível já instalado:

```bash
apt update
apt install -y nginx certbot unzip
mkdir -p /var/www/bonsolioreformas/releases /var/www/bonsolio-acme
```

Permita entrada TCP 80/443 no firewall da Hostinger. Se UFW estiver ativo,
`ufw allow 80/tcp` e `ufw allow 443/tcp`. Não habilite/reconfigure o firewall
sem preservar o acesso SSH.

## 3. Enviar o release

No Windows, baixe `bonsolio-vps-release.zip` na pasta atual:

```powershell
scp .\bonsolio-vps-release.zip root@2.24.53.150:/root/
```

No Ubuntu:

```bash
BASE=/var/www/bonsolioreformas
RELEASE="$BASE/releases/$(date -u +%Y%m%d-%H%M%S)"
mkdir "$RELEASE"
unzip -q /root/bonsolio-vps-release.zip -d "$RELEASE"
test -f "$RELEASE/public/index.html"
test -f "$RELEASE/nginx/site-common.conf"
chmod -R u=rwX,go=rX "$RELEASE"
ln -s "$RELEASE" "$BASE/.current-new"
mv -Tf "$BASE/.current-new" "$BASE/current"
```

Os arquivos servidos estão somente em `current/public`. Mantenha a pasta
`releases` para rollback. Não copie o repositório, .git, configs ou docs para o
document root. A prévia fictícia de opiniões não acompanha o HTML publicado.

## 4. Ativar HTTP temporário

Antes, confirme que não existe um vhost com esse mesmo domínio. Faça backup
de qualquer configuração existente da Bonsolio. Não remova outros sites.

```bash
cp /var/www/bonsolioreformas/current/nginx/http-bootstrap.conf /etc/nginx/sites-available/bonsolioreformas.conf
ln -s /etc/nginx/sites-available/bonsolioreformas.conf /etc/nginx/sites-enabled/bonsolioreformas.conf
nginx -t && systemctl reload nginx
curl -I --resolve bonsolioreformas.com:80:127.0.0.1 http://bonsolioreformas.com/
curl -I --resolve bonsolioreformas.com:80:127.0.0.1 http://bonsolioreformas.com/nao-existe/
```

O modo temporário deve retornar 200 na Home, 404 em uma rota inexistente e
`X-Robots-Tag: noindex`. O DNS precisa apontar para a VPS antes de solicitar
o certificado.

## 5. HTTPS

Com DNS propagado e portas 80/443 acessíveis, obter o certificado para ambos:

```bash
certbot certonly --webroot -w /var/www/bonsolio-acme --cert-name bonsolioreformas.com -d bonsolioreformas.com -d www.bonsolioreformas.com
```

Informe um e-mail de administração real e aceite os termos na hora. O método
webroot mantém o Nginx ativo. Depois de confirmar a emissão:

```bash
cp /etc/nginx/sites-available/bonsolioreformas.conf /root/bonsolio-http-bootstrap.conf
cp /var/www/bonsolioreformas/current/nginx/https-production.conf /etc/nginx/sites-available/bonsolioreformas.conf
nginx -t && systemctl reload nginx
```

Se a validação do Nginx falhar, restaure o backup HTTP, não reinicie a força.
Certbot utiliza um timer/systemd ou outro mecanismo de renovação conforme o
pacote instalado. Confira e simule:

```bash
systemctl list-timers --all | grep certbot
certbot renew --dry-run
```

Para recarregar Nginx após renovações, instalar o hook (se não existir um
equivalente):

```bash
mkdir -p /etc/letsencrypt/renewal-hooks/deploy
printf '#!/bin/sh\nnginx -t && systemctl reload nginx\n' > /etc/letsencrypt/renewal-hooks/deploy/bonsolio-reload-nginx
chmod 755 /etc/letsencrypt/renewal-hooks/deploy/bonsolio-reload-nginx
```

## 6. Validar publicação

```bash
curl -I http://bonsolioreformas.com/
curl -I https://www.bonsolioreformas.com/
curl -I https://bonsolioreformas.com/
curl -I https://bonsolioreformas.com/index.html
curl -I https://bonsolioreformas.com/sitemap.xml
curl -I https://bonsolioreformas.com/robots.txt
curl -I https://bonsolioreformas.com/llms.txt
curl -I https://bonsolioreformas.com/nao-existe/
curl -I https://bonsolioreformas.com/img/optimized/logo-bonsolio-reformas-384.webp
curl -I https://bonsolioreformas.com/img/optimized/mapa-valencia-480.avif
```

Esperado: 301 de HTTP/www/index.html a HTTPS canônico, 200 Home/sitemap/robots/
llms e imagens; 404 para inexistentes. Confirmar MIME image/webp e image/avif,
cache de 7 dias para assets não fingerprinted, e ausência de noindex na Home
HTTPS. Não ativar HSTS antes de validar todo o HTTPS. Cache de HTML: revalidação.

Revisar favicon/logo, menu, dispositivos móveis, formulário/WhatsApp, políticas
legais, contatos e cobertura reais, consentimento e Search Console/Bing antes
da promoção pública. Lighthouse depende do servidor e navegador reais.

## 7. Atualizações futuras

No repositório atualizado e limpo:

```bash
python scripts/build_seo.py --check
python -m unittest discover -s tests -p 'test_*.py'
node --test tests/test_contact.cjs
python scripts/build_release.py bonsolio-vps-release.zip
```

No Windows use `py` se `python` não estiver no PATH. O release usa só Python
standard library; testes e geração de imagens usam requirements-seo.txt.
Não sobrescreve ZIP existente, para evitar publicar uma versão errada.

Envie o novo ZIP, extraia em uma nova pasta releases. Antes de trocar symlink,
registre `readlink -f /var/www/bonsolioreformas/current`. Após a troca,
`nginx -t && systemctl reload nginx` e teste as rotas; o reload lê os redirects
gerados. Se falhar, retorne o symlink ao release anterior e recarregue.
Mantenha os vhosts de outros serviços intactos.

Referências: https://nginx.org/en/docs/http/ngx_http_core_module.html
e https://eff-certbot.readthedocs.io/en/stable/using.html#webroot.
