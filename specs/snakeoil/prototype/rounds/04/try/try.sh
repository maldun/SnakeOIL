#!/usr/bin/env bash
# Runs everything maldun needs for validation.md (round 04). Results go to the folder out/ beside it.
set -u
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
root="$(cd "${here}/../../../../../.." && pwd)"
out="${here}/out"
cd "${root}" || exit 2
export PYTHONPATH="${root}/src"
python=".venv/bin/python"
mkdir -p "${out}/singly" "${out}/by_module" "${out}/copy" "${out}/wrong"

echo "== A. The pair, names imported singly (FR-14)"
"${python}" -m snakeoil translate examples/import_pair/singly/car.pyoil -o "${out}/singly/car.sysml"
echo; cat "${out}/singly/car.sysml"
echo "== B. The reference tooling, both results together (FR-14)"
"${python}" -m snakeoil.refcheck check --together "${out}/singly/car.sysml" "${out}/singly/engine.sysml"
echo "== C. The same pair with so.Part and e.Engine (FR-23)"
"${python}" -m snakeoil translate examples/import_pair/by_module/car.pyoil -o "${out}/by_module/car.sysml"
diff -r "${out}/singly" "${out}/by_module" && echo "IDENTICAL to A"
echo "== D. Another folder (NFR-8)"
elsewhere="$(mktemp -d)"
cp examples/import_pair/singly/*.pyoil "${elsewhere}/"
"${python}" -m snakeoil translate "${elsewhere}/car.pyoil" -o "${out}/copy/car.sysml"
diff -r "${out}/singly" "${out}/copy" && echo "IDENTICAL to A"
for case in "${here}"/[1-6]-*; do
  echo "== $(basename "${case}") (FR-17, FR-19, FR-23)"
  "${python}" -m snakeoil translate "${case#"${root}/"}/car.pyoil" -o "${out}/wrong/car.sysml"
  echo "exit code $?, results written: $(find "${out}/wrong" -type f | wc -l)"
done
