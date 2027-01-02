#!/bin/sh
set -eu
cd "$(dirname "$0")"
export HOME="$PWD/local" TMPDIR="$PWD/tmp" npm_config_cache="$PWD/.npm-cache" npm_config_ignore_scripts=true npm_config_update_notifier=false
mkdir -p "$HOME" "$TMPDIR"
run_test() {
  node_modules/.bin/wp-playground-cli run-blueprint --php="$1" --wp="$2" --mount="$PWD/mount:/qa" --blueprint="$3.json" > "$3-$2.log" 2>&1
}
for suite in directory spec; do
  run_test 8.3 7.2 "$suite"
  run_test 7.4 6.5.5 "$suite"
done
run_test 8.3 7.2 front
cat mount/front.log
if [ -f mount/plugin-check.zip ]; then
  run_test 8.3 7.2 check
  cat mount/pcp.log
  grep -q "^ERRORS 0 WARNINGS 0" mount/pcp.log
fi
cat mount/*-results*.log
