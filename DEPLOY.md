# Subir el taller al VPS de Hostinger

El taller es una herramienta **interna** del equipo: no se le entrega al cliente. Esta guia lo deja corriendo
en un VPS con Docker, con la clave en `.env` y `X-API-Key` en todo menos `/health`.

> Estado: **no desplegado.** No hay acceso SSH al VPS desde donde se preparo esto, asi que lo de abajo esta
> escrito y probado hasta donde se puede sin el servidor (los tests y el compose; ver «Que se probo»).
> Los pasos 1 a 9 estan por ejecutar en el VPS.

## Que falta para hacerlo (de quien depende)

| Falta | De quien |
|---|---|
| IP o dominio del VPS, usuario SSH y su llave publica agregada en el VPS | Kenny (o quien administre el Hostinger) |
| Datos del VPS: vCPU, RAM, disco y sistema operativo (se asume Ubuntu 22.04 o 24.04) | Kenny |
| Permiso para crear el repo privado `partner-content` en GitHub (hoy el repo es solo local) o aceptar subirlo con `scp` | Duvan |
| LUT (`kenny_a.cube`, `kenny_b.cube`), musica y fuente finales en `templates/` | Dylan |
| Un video real para medir transcripcion y render | Kenny o Sofia |
| Dominio (solo si se quiere HTTPS publico; con tunel SSH no hace falta) | Kenny |

## 1. Entrar al VPS

```bash
ssh usuario@IP_DEL_VPS
```

Usa llave SSH, no contrasena, y un usuario que no sea `root` (con `sudo`). Si solo existe `root`, crea el usuario:
`adduser taller && usermod -aG sudo taller` y copia tu llave con `ssh-copy-id taller@IP_DEL_VPS`.

## 2. Instalar Docker

```bash
curl -fsSL https://get.docker.com | sudo sh
sudo usermod -aG docker $USER      # cierra la sesion y vuelve a entrar
docker --version && docker compose version
```

## 3. Subir el codigo

El repo todavia no esta en GitHub. Desde el PC de Duvan, en la carpeta del repo:

```bash
git archive --format=tar.gz -o partner-content.tgz HEAD     # solo lo versionado: sin .env, sin videos
scp partner-content.tgz usuario@IP_DEL_VPS:~
```

En el VPS:

```bash
mkdir -p ~/partner-content && tar -xzf partner-content.tgz -C ~/partner-content && cd ~/partner-content
```

(Con un repo privado en GitHub seria `git clone` con una llave de despliegue de solo lectura; requiere el OK de Duvan.)

## 4. Configurar el `.env` (la clave va aqui, nunca en el codigo)

```bash
cp .env.example .env
chmod 600 .env
sed -i "s|^API_KEY=.*|API_KEY=$(openssl rand -hex 32)|" .env   # reemplaza la linea vacia por una clave aleatoria
grep -c "^API_KEY=." .env                            # debe imprimir 1 (definida); la clave no se muestra
```

Guarda la clave en el gestor de contrasenas del equipo. `docker compose` **no arranca** si `API_KEY` esta vacia.
Deja `BIND=127.0.0.1`. Si usas `TRANSCRIBER=assemblyai`, la clave de AssemblyAI tambien va en este archivo.

## 5. Subir los assets y los videos

```bash
# desde el PC (LUT, musica y fuentes que entrega Dylan, y los videos a procesar)
scp kenny_a.cube kenny_b.cube usuario@IP_DEL_VPS:~/partner-content/templates/lut/
scp "Gravitational Forces.mp3" usuario@IP_DEL_VPS:~/partner-content/templates/musica/
scp video.mp4 usuario@IP_DEL_VPS:~/partner-content/media/
```

Los videos de `media/` se montan en solo lectura. Si falta un LUT, el render **no falla**: se hace sin LUT y la
respuesta trae una advertencia.

## 6. Levantar

```bash
docker compose up -d --build
docker compose ps                   # el servicio debe quedar "healthy"
docker compose logs -f --tail 50
```

La primera transcripcion descarga el modelo de Whisper (se guarda en el volumen `hf_cache`).

## 7. Verificar (en el VPS)

```bash
KEY=$(grep '^API_KEY=' .env | cut -d= -f2-)
curl -s localhost:8000/health                                  # {"status":"ok","ffmpeg":true}   (sin clave)
curl -s -o /dev/null -w "%{http_code}\n" localhost:8000/templates                    # 401
curl -s -o /dev/null -w "%{http_code}\n" -H "X-API-Key: $KEY" localhost:8000/templates   # 200
curl -s -o /dev/null -w "%{http_code}\n" localhost:8000/docs                         # 404 (la documentacion se apaga con clave)
curl -s -H "X-API-Key: $KEY" localhost:8000/templates/kenny    # revisa "assets_faltantes"
```

## 8. Usarlo desde tu PC

**Recomendado: tunel SSH** (el puerto no se abre a internet, no hace falta HTTPS):

```bash
ssh -N -L 8000:127.0.0.1:8000 usuario@IP_DEL_VPS     # deja esto abierto; usa http://localhost:8000
```

Si hace falta acceso directo sin tunel, pon HTTPS delante (con un dominio): un `Caddyfile` de dos lineas
(`taller.tudominio.com { reverse_proxy 127.0.0.1:8000 }`) y abre solo 80 y 443. **No** pongas `BIND=0.0.0.0` sin HTTPS:
la clave viajaria en claro. Firewall minimo: `sudo ufw allow OpenSSH && sudo ufw enable` (el 8000 queda cerrado).

## 9. Medir en el VPS (con un video real)

Solo con un video real (Kenny o Sofia). Con la API arriba y el video en `media/`:

```bash
export PARTNER_API_KEY="$KEY"
python3 scripts/medir.py --video entrevista.mp4 --recetas clips.json --clips C1138 --salida medicion.json \
        --contenedor "$(docker compose ps -q api)"
```

Imprime tiempo de transcripcion, tiempo de render por clip, CPU y RAM del contenedor. Pasa esas cifras a esta tabla
**tal como salen**; sin video real no se escribe ninguna:

| Medicion en el VPS | Duracion del video | Tiempo | CPU pico | RAM pico |
|---|---|---|---|---|
| Transcripcion | no medido | no medido | no medido | no medido |
| Render (clip 1) | no medido | no medido | no medido | no medido |

Las unicas cifras que existen hoy son del PC de Duvan (Docker Desktop, 8 CPU), no del VPS: estan en el README,
en «Tiempos medidos».

## Operacion

| Que | Como |
|---|---|
| Ver logs | `docker compose logs -f --tail 100` |
| Reiniciar | `docker compose restart` |
| Actualizar el codigo | subir el nuevo `.tgz`, `tar -xzf` encima (el `.env` y `media/` no se tocan) y `docker compose up -d --build` |
| Cambiar una plantilla | editar `templates/<nombre>.yaml`: se aplica sin reconstruir (el volumen es de solo lectura para el contenedor) |
| Temporales | cada render deja su MP4 en el volumen `work` y se borra a las 24 h (`TEMP_TTL_HOURS`); no hay nada mas que respaldar |
| Parar | `docker compose down` (con `-v` tambien borra el cache del modelo de Whisper) |
| Rotar la clave | cambiar `API_KEY` en `.env` y `docker compose up -d` |

## Que se probo (y que no)

- Probado (tests automaticos, ver el reporte): `X-API-Key` en todas las rutas menos `/health`; `/docs` y `/openapi.json` apagados
  con clave; el compose exige `API_KEY`, publica en `127.0.0.1` por defecto y monta `media/` en solo lectura; la imagen
  no copia `.env` ni videos; el `.env` esta en `.gitignore`; ninguna clave escrita en `app/`.
- Probado en el PC de Duvan: construccion de la imagen y el servicio con Docker Desktop (ver el reporte).
- **No probado: nada en el VPS real** (sin acceso SSH): ni la instalacion de Docker, ni el firewall, ni el tunel, ni el
  rendimiento. Los requisitos de CPU/RAM del VPS son una suposicion hasta medir (en el PC, la transcripcion llego a
  ~0,6 GB de RAM y ~4,5 nucleos).
