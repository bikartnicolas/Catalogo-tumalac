#!/usr/bin/env bash
# Guardado automático del repositorio para trabajar de a dos con Claude Code.
#   auto-sync.sh traer   -> al abrir la sesión: baja lo que subió el compañero.
#   auto-sync.sh guardar -> al terminar cada respuesta: commit + push de lo cambiado.
# Nunca fuerza nada: si hay un conflicto, lo deja como estaba y avisa.
set -u
cd "${CLAUDE_PROJECT_DIR:-$(git rev-parse --show-toplevel 2>/dev/null || pwd)}" || exit 0

aviso() {  # mensaje visible para el usuario en Claude Code
  local texto=${1//\"/\'}
  printf '{"systemMessage": "%s"}\n' "$texto"
  exit 0
}

git rev-parse --git-dir >/dev/null 2>&1 || exit 0
rama=$(git symbolic-ref --quiet --short HEAD) || exit 0   # HEAD suelto: no se toca
git rev-parse --verify --quiet HEAD >/dev/null || exit 0   # repositorio sin ningún commit todavía
gitdir=$(git rev-parse --git-dir)
if [ -d "$gitdir/rebase-merge" ] || [ -d "$gitdir/rebase-apply" ] || [ -f "$gitdir/MERGE_HEAD" ]; then
  aviso "Guardado automático en pausa: hay un merge/rebase a medio hacer en $rama."
fi
git remote get-url origin >/dev/null 2>&1 || exit 0

traer() {
  git fetch --quiet origin "$rama" 2>/dev/null || return 0   # rama sin publicar o sin red
  git rev-parse --verify --quiet "origin/$rama" >/dev/null || return 0
  if ! git rebase --quiet --autostash "origin/$rama" >/dev/null 2>&1; then
    git rebase --abort >/dev/null 2>&1
    aviso "No pude traer los cambios de $rama sin conflicto. Quedó todo como estaba: resolverlo a mano antes de seguir."
  fi
}

case "${1:-}" in
  traer)
    antes=$(git rev-parse HEAD)
    traer
    if [ "$antes" != "$(git rev-parse HEAD)" ]; then
      aviso "Se trajeron cambios nuevos de $rama: $(git log --oneline "$antes..HEAD" | wc -l | tr -d ' ') commit(s)."
    fi
    ;;
  guardar)
    if [ -n "$(git status --porcelain)" ]; then
      git add -A
      # Red de seguridad: nada de credenciales ni archivos enormes, aunque falte en .gitignore.
      git diff --cached --name-only -z | while IFS= read -r -d '' f; do
        case "$f" in *.env|.env|*.env.*|*.pem|*.key|*credentials*|*secret*) git reset -q -- "$f";; esac
        if [ -f "$f" ] && [ "$(wc -c <"$f")" -gt 50000000 ]; then git reset -q -- "$f"; fi
      done
      if ! git diff --cached --quiet; then
        n=$(git diff --cached --name-only | wc -l | tr -d ' ')
        primeros=$(git diff --cached --name-only | head -3 | xargs -n1 basename | paste -sd, - | sed 's/,/, /g')
        quien=$(git config user.name || echo "sin nombre")
        git commit --quiet -m "Guardado automático ($quien): $n archivo(s) — $primeros" || aviso "No se pudo crear el commit automático."
      fi
    fi
    git rev-parse --verify --quiet "@{u}" >/dev/null 2>&1 || git rev-parse --verify --quiet "origin/$rama" >/dev/null 2>&1 || {
      git push --quiet -u origin "$rama" 2>/dev/null && aviso "Rama $rama publicada y guardada." || exit 0
    }
    traer
    if [ -n "$(git log --oneline "origin/$rama..HEAD" 2>/dev/null)" ]; then
      for espera in 2 4 8; do
        git push --quiet origin "$rama" 2>/dev/null && exit 0
        sleep "$espera"; traer
      done
      aviso "No pude subir los cambios de $rama (sin red o rechazado). Quedan guardados en la PC y se reintenta al terminar la próxima respuesta."
    fi
    ;;
esac
exit 0
