#!/usr/bin/env bash
# Called by pages.yml: render every top-level folder that has a _quarto.yml
# into public/<folder>/, then write public/index.html linking to each, using
# the site title from its _quarto.yml.
set -euo pipefail
rm -rf public && mkdir -p public
items=""
for cfg in */_quarto.yml; do
  dir=${cfg%/_quarto.yml}
  quarto render "$dir"
  cp -r "$dir/_site" "public/$dir"
  title=$(sed -n 's/^  *title: *"\{0,1\}\([^"]*\)"\{0,1\} *$/\1/p' "$cfg" | head -1)
  items+="<li><a href=\"$dir/\">${title:-$dir}</a></li>"
done
cat > public/index.html <<HTML
<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Agent coders clinics</title>
<meta name="viewport" content="width=device-width, initial-scale=1"></head>
<body style="font-family: system-ui, sans-serif; max-width: 40rem; margin: 3rem auto; padding: 0 1rem">
<h1>Agent coders clinics</h1>
<p>Workshops from the agent-coders team, Openscapes Champions cohort 2026.</p>
<ul>$items</ul>
</body></html>
HTML
