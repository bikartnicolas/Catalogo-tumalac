# Trabajo en equipo: guardado automático

Cuando se trabaja en este repositorio con **Claude Code**, los cambios se guardan
y se suben a GitHub solos. No hace falta hacer `git pull` ni `git push` a mano.

## Cómo funciona

| Momento | Qué hace |
|---|---|
| Al abrir una sesión | Trae lo que subió el compañero (`git fetch` + `rebase`). |
| Al terminar cada respuesta de Claude | Hace commit de todo lo cambiado y lo sube a la misma rama. |

- El commit se llama `Guardado automático (Nombre): N archivo(s) — archivos`, con el
  nombre de `git config user.name`, así se ve quién cambió qué.
- Antes de subir, trae lo del compañero. Si cada uno tocó archivos distintos, se
  combinan solos.
- **Nunca sube credenciales**: los `.env`, `*.key`, `*.pem` y archivos con
  `credentials` o `secret` en el nombre quedan afuera aunque no estén en `.gitignore`.
  Tampoco sube archivos de más de 50 MB.
- **Nunca fuerza nada.** Si los dos cambiaron la misma línea, no toca nada,
  deja el trabajo guardado en la PC y avisa en pantalla para resolverlo a mano
  (o pedírselo a Claude).
- Sin internet, guarda el commit en la PC y lo sube al terminar la próxima respuesta.

Los archivos: `.claude/settings.json` (cuándo se ejecuta) y
`.claude/hooks/auto-sync.sh` (qué hace).

## Puesta en marcha (cada uno, una sola vez)

1. Tener el repositorio clonado y Git instalado (en Windows, **Git for Windows**,
   que trae Git Bash).
2. Poner el nombre, para que los commits digan quién fue:

   ```bash
   git config user.name "Nico"
   ```

3. Trabajar los dos en la misma rama (`main`).
4. Abrir Claude Code en la carpeta del repositorio. La primera vez pregunta si
   confiar en la carpeta: aceptar, para que se active el guardado automático.

## Buenas prácticas

- Repartirse los archivos cuando se pueda (por ejemplo, uno las fotos y el otro
  `data/productos.json`): así casi nunca hay conflictos.
- Los cambios hechos **fuera** de Claude Code (Excel, editor de texto) se suben
  la próxima vez que Claude termine una respuesta en esa carpeta.
- Para apagarlo un rato: `/hooks` en Claude Code, o borrar el bloque `Stop` de
  `.claude/settings.json`.
