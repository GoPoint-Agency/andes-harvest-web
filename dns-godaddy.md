# Migración DNS: Wix → GoDaddy (andesharvest.com)

Registros extraídos del DNS actual de Wix (`ns4/ns5.wixdns.net`) el 2026-07-29.
Objetivo: administrar el DNS en GoDaddy, apuntar la web a Render y **no tocar el correo Microsoft 365**.

## 1. Registros de CORREO (copiar tal cual — críticos, no modificar)

| Tipo  | Nombre (Host)            | Valor                                                                        | Prioridad | TTL |
|-------|--------------------------|------------------------------------------------------------------------------|-----------|-----|
| MX    | `@`                      | `andesharvest-com.mail.protection.outlook.com`                               | 1         | 1 h |
| TXT   | `@`                      | `v=spf1 include:spf.protection.outlook.com -all`                             | —         | 1 h |
| TXT   | `@`                      | `MS=ms35209119`                                                              | —         | 1 h |
| TXT   | `@`                      | `MS=5D67BC701F3CC6FDDEEC1F12ED80AFD41569B74E`                                | —         | 1 h |
| CNAME | `autodiscover`           | `autodiscover.outlook.com`                                                   | —         | 1 h |
| CNAME | `selector1._domainkey`   | `selector1-andesharvest-com._domainkey.andesharvestcl.d-v1.dkim.mail.microsoft` | —      | 1 h |
| CNAME | `selector2._domainkey`   | `selector2-andesharvest-com._domainkey.andesharvestcl.d-v1.dkim.mail.microsoft` | —      | 1 h |
| TXT   | `_dmarc`                 | `v=DMARC1;p=quarantine;pct=100`                                              | —         | 1 h |

> Ojo: los CNAME de DKIM terminan en `.dkim.mail.microsoft` (sin `.com`) — es correcto, es el dominio nuevo de DKIM de Microsoft.
> No existen registros SRV/SIP antiguos (lyncdiscover, _sip._tls) en la zona actual — no hay que crear ninguno.

## 2. Registros de WEB (nuevos — apuntan a Render, reemplazan a Wix)

| Tipo  | Nombre | Valor                              | TTL |
|-------|--------|------------------------------------|-----|
| A     | `@`    | `216.24.57.1`                      | 1 h |
| CNAME | `www`  | `andes-harvest-web.onrender.com`   | 1 h |

Los valores antiguos de Wix que quedan **descartados** (no copiarlos):
`@ A 185.230.63.186 / 185.230.63.107 / 185.230.63.171` y `www CNAME cdn1.wixdns.net`.

El dominio ya está agregado al servicio de Render ("Andes Harvest | Web"):
`andesharvest.com` (apex) + `www.andesharvest.com` (redirige al apex). El certificado
TLS se emite solo cuando el DNS empiece a resolver hacia Render.

## 3. Procedimiento de cambio (sin caída de correo)

1. En GoDaddy → dominio `andesharvest.com` → **Nameservers → cambiar a los de GoDaddy** (default).
2. **Inmediatamente después**, en DNS Management, cargar TODOS los registros de las tablas 1 y 2.
   (Si GoDaddy permite editar la zona antes del cambio de nameservers, mejor: cargar primero, cambiar después.)
3. Borrar cualquier registro que GoDaddy cree por defecto y que choque
   (ej. `@ A "Parked"`, `www CNAME @`). **No borrar los NS de GoDaddy.**
4. Verificar propagación (10–60 min): `dig MX andesharvest.com` debe seguir devolviendo
   `andesharvest-com.mail.protection.outlook.com` y `dig A andesharvest.com` debe devolver `216.24.57.1`.
5. En Render el dominio quedará "verified" automáticamente y emitirá el certificado HTTPS.
6. Enviar/recibir un correo de prueba a una casilla @andesharvest.com.

**Riesgo real de caída de correo: mínimo.** Los TTL actuales son de 1 h y los servidores
de correo reintentan la entrega durante horas, así que aunque haya una ventana breve
de propagación, los correos no se pierden (a lo sumo se retrasan minutos).
No eliminar el sitio en Wix hasta confirmar que todo funciona.
