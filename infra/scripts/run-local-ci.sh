#!/usr/bin/env bash
set -eu

quality_dir=webapp/.tmp/quality
mkdir -p "$quality_dir"
run_dir=$(mktemp -d "$quality_dir/ci-local.XXXXXX")
run_log="$run_dir/run.log"
log_pipe="$run_dir/output"
: > "$run_log"
mkfifo "$log_pipe"
exec 3>&1 4>&2
tee --output-error=warn-nopipe -- "$run_log" < "$log_pipe" 3>&- 4>&- &
logger_pid=$!
exec > "$log_pipe" 2>&1
rm -- "$log_pipe"

export COMPOSE_PROJECT_NAME="ci-local-$(basename "$run_dir" | tr '[:upper:]' '[:lower:]' | tr . -)-$$"
export NO_COLOR=1
control_pid=
fixture_pid=
fixture_name=
docker_started=0

stop_process() {
  local pid=$1
  if [[ -n "$pid" ]]; then
    kill -TERM -- "-$pid" 2>/dev/null || kill -TERM "$pid" 2>/dev/null || true
    wait "$pid" 2>/dev/null || true
  fi
}

remove_container() {
  local name=$1 attempt
  for ((attempt=0; attempt<10; attempt++)); do
    if ! docker inspect "$name" >/dev/null 2>&1 || docker rm --force "$name" 2>/dev/null; then
      return 0
    fi
    sleep 1
  done
  printf 'Conteneur encore présent après nettoyage : %s\n' "$name" >&2
  return 1
}

stop_fixture() {
  if [[ -n "$fixture_pid" ]]; then
    stop_process "$fixture_pid"
    remove_container "$fixture_name" || return 1
    fixture_pid=
  fi
}

finish() {
  local result=$1 containers container
  local cleanup_failed=0
  trap - EXIT
  trap '' HUP INT TERM
  stop_process "$control_pid"
  stop_fixture || cleanup_failed=1
  if [[ "$docker_started" == 1 ]]; then
    if containers=$(docker ps -aq --filter "label=com.docker.compose.project=$COMPOSE_PROJECT_NAME"); then
      if [[ -n "$containers" ]]; then
        while IFS= read -r container; do
          remove_container "$container" || cleanup_failed=1
        done <<< "$containers"
      fi
    else
      cleanup_failed=1
    fi
    if docker image inspect "$COMPOSE_PROJECT_NAME-verify" >/dev/null 2>&1; then
      docker image rm "$COMPOSE_PROJECT_NAME-verify" || cleanup_failed=1
    fi
  fi
  if [[ "$cleanup_failed" == 1 ]]; then
    echo 'Nettoyage Docker incomplet.' >&2
    if [[ "$result" == 0 ]]; then
      result=1
    fi
  fi
  printf 'Fin de la CI locale — code de sortie : %s\n' "$result"
  exec 1>&3 2>&4 3>&- 4>&-
  if ! wait "$logger_pid"; then
    if [[ "$result" == 0 ]]; then
      result=1
    fi
    printf 'Échec de journalisation (%s) — code de sortie : %s\n' "$run_log" "$result" >&2
  fi
  exit "$result"
}
trap 'finish "$?"' EXIT
trap 'exit 129' HUP
trap 'exit 130' INT
trap 'exit 143' TERM

printf 'Journal de cette exécution : %s\n' "$run_log"
# Les vérificateurs partagent quelques chemins de rapport dans un même worktree.
exec 9>"$quality_dir/ci-local.lock"
if ! flock -n 9; then
  echo 'Une CI est déjà active dans ce dossier. Aucun contrôle lancé.' >&2
  exit 1
fi

run_make() {
  local result=0
  setsid make "$@" 3>&- 4>&- 9>&- &
  control_pid=$!
  wait "$control_pid" || result=$?
  control_pid=
  return "$result"
}

run_runtime() {
  local target=$1 port url attempts ready=0
  port=$(python3 -c 'import socket; s = socket.socket(); s.bind(("127.0.0.1", 0)); print(s.getsockname()[1])')
  url="http://127.0.0.1:$port"
  fixture_name="$COMPOSE_PROJECT_NAME-$target"
  setsid make checks-fixture-start "GD_TARGET=$target" "CHECKS_FIXTURE_NAME=$fixture_name" "WEBAPP_TEST_PORT=$port" \
    > "$run_dir/$target-fixture.log" 2>&1 3>&- 4>&- 9>&- &
  fixture_pid=$!

  for ((attempts=0; attempts<300; attempts++)); do
    kill -0 "$fixture_pid" 2>/dev/null || break
    if [[ $(docker inspect --format '{{.State.Running}}' "$fixture_name" 2>/dev/null) == true ]] &&
       curl --noproxy '*' --fail --silent --max-time 1 "$url/" >/dev/null; then
      ready=1
      break
    fi
    sleep 1
  done
  if [[ "$ready" != 1 ]]; then
    printf 'Fixture indisponible : %s (voir %s/%s-fixture.log)\n' "$target" "$run_dir" "$target" >&2
    status=1
    stop_fixture || status=1
    return
  fi

  local marker="$run_dir/$target.started" report=webapp/.tmp/playwright/report
  touch "$marker"
  run_make runtime-tests-browser "GD_TARGET=$target" "WEBAPP_BASE_URL=$url" || status=1
  if [[ "$report/index.html" -nt "$marker" ]]; then
    cp -a -- "$report" "$run_dir/$target-playwright"
  else
    printf 'Rapport Chromium absent ou antérieur au contrôle : %s\n' "$target" >&2
    status=1
  fi
  run_make runtime-tests-load "GD_TARGET=$target" "WEBAPP_BASE_URL=$url" LOAD_PROFILE=smoke || status=1
  local load_dir load_report=0
  for load_dir in "$quality_dir/load/$target"-smoke-*; do
    if [[ "$load_dir" -nt "$marker" ]]; then
      cp -a -- "$load_dir" "$run_dir/"
      if [[ -s "$load_dir/summary.json" ]]; then
        load_report=1
      fi
    fi
  done
  if [[ "$load_report" == 0 ]]; then
    printf 'Rapport de charge absent : %s\n' "$target" >&2
    status=1
  fi
  stop_fixture || status=1
}

echo 'CI locale : qualité, conventions, tests internes, SSR, Playwright et charge.'
echo 'Exclusions : règles propres aux PR, publication des artefacts GitHub et SonarQube distant.'
docker_started=1
run_make checks-rebuild
status=0
run_make -k conventions-tests-docs internal-tests-verifiers internal-tests-demand-management \
  conventions-tests-architecture third-party-tests-security conventions-tests-frontend \
  conventions-tests-types-placement conventions-tests-images conventions-tests-business-logic \
  conventions-tests-script-setup conventions-tests-responsibilities conventions-tests-code-quality \
  conventions-tests-solid conventions-tests-guards conventions-tests-services \
  conventions-tests-webapp-code-duplication-composables conventions-tests-webapp-code-duplication-logic \
  conventions-tests-webapp-code-duplication-templates GD_TARGET=showcase-immobilier || status=1

targets=(showcase-immobilier client2-immobilier dashboard)
for target in "${targets[@]}"; do
  run_make -k third-party-tests-lint third-party-tests-format third-party-tests-types \
    conventions-tests-functions internal-tests-unit \
    internal-tests-integration conventions-tests-contracts internal-tests-coverage "GD_TARGET=$target" || status=1
done
run_make internal-tests-components GD_TARGET=dashboard || status=1

for target in "${targets[@]}"; do
  run_runtime "$target"
done
exit "$status"
