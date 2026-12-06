#!/usr/bin/env bash
# Read-only system snapshot for Linux and macOS.
set -u
export LC_ALL=C

if (( $# )); then
  if [[ $1 == --help && $# == 1 ]]; then
    printf 'Usage: bash system-report.sh\n'
    exit 0
  fi
  printf 'Usage: bash system-report.sh\n' >&2
  exit 2
fi

failed=0
section() {
  printf '\n== %s ==\n' "$1"
  shift
  if ! "$@"; then
    printf 'Could not collect this section.\n' >&2
    failed=1
  fi
}

section 'Operating system' uname -srm
section 'Uptime and load' uptime
case "$(uname -s)" in
  Linux) section 'Memory and swap' free -h ;;
  Darwin) section 'Memory page counts' vm_stat ;;
  *) printf '\nMemory reporting is unavailable on this OS.\n' >&2; failed=1 ;;
esac
section 'Disk space' df -Ph
exit "$failed"
