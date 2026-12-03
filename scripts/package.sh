#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
version=$(cat VERSION)
[[ "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || { echo 'Invalid VERSION' >&2; exit 1; }
mkdir -p dist
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
name="openmbee-branding-$version"
mkdir "$stage/$name"
cp -R design-system openmbee examples docs README.md VERSION "$stage/$name/"
tar -czf "dist/$name.tar.gz" -C "$stage" "$name"
(cd "$stage" && zip -qr "$OLDPWD/dist/$name.zip" "$name")
(cd dist && sha256sum "$name.tar.gz" "$name.zip" > "$name.sha256")
