#!/usr/bin/env bash
# Installs jsolee-kit plus the skills it points to, globally for Claude Code.
#   bash install.sh          the kit and its core skills (marked ★ in references/skills.md)
#   bash install.sh --all    the whole pack: also every other skill in the catalog,
#                            the comunitat mod and the animate and lemo-opuscar plugins
# Comment out any line you don't want.
set -euo pipefail
all=false; [ "${1:-}" = "--all" ] && all=true

add() { npx -y skills@latest add "$@" -g -a claude-code -y; }
has_plugin() { command -v claude >/dev/null && grep -q "❯ $1@" <<<"$(claude plugin list 2>/dev/null)"; }

# The kit itself (workflow, house rules, inspiration sites), unless its plugin already brings it
has_plugin jsolee-kit || add Jsolee/jsolee-kit --skill jsolee-kit --skill manim-explainer-video

# Design and UI
add pbakaus/impeccable --skill impeccable
add Leonxlnx/taste-skill --skill design-taste-frontend
add mankidev/antialgorithm --skill antialgorithm
add Nutlope/hallmark --skill hallmark
add juliobsz/skills --skill jury
add blader/humanizer --skill humanizer
add kaankiziltug/logo-design-skill --skill logo-design
add emilkowalski/skills --skill emil-design-eng
add nextlevelbuilder/ui-ux-pro-max-skill --skill ui-ux-pro-max --skill brand --skill design --skill banner-design
add vercel-labs/agent-skills --skill web-design-guidelines --skill vercel-react-best-practices
add zarazhangrui/frontend-slides --skill frontend-slides

# Email
add resend/resend-skills --skill react-email --skill email-best-practices --skill resend

# Interfaces (Jakub Krehel): reviews, motion, color, type, writing and more
add jakubkrehel/skills --skill '*'
add jakubkrehel/make-interfaces-feel-better --skill make-interfaces-feel-better

# Motion and video
add greensock/gsap-skills --skill '*'
add heygen-com/hyperframes --skill hyperframes --skill hyperframes-cli

# Stack, a11y and motion patterns from ECC
add affaan-m/ECC \
  --skill frontend-a11y \
  --skill motion-foundations --skill motion-patterns \
  --skill react-patterns --skill react-performance --skill prisma-patterns \
  --skill react-native-patterns --skill error-handling --skill conventional-commit-review --skill ios-icon-gen

# Workflow
add obra/superpowers --skill brainstorming --skill systematic-debugging --skill verification-before-completion

if $all; then
  # The rest of the catalog: design, App Store, motion, stack and workflow
  add nextlevelbuilder/ui-ux-pro-max-skill --skill ui-styling --skill design-system --skill slides
  add juliobsz/skills --skill awwwards
  add alexszczurek/before-skills --skill aso
  add oil-oil/oil-motion --skill oil-motion
  add Checklist-Design/skills --skill checklist-design
  add affaan-m/ECC \
    --skill accessibility --skill liquid-glass-design --skill motion-advanced --skill remotion-video-creation \
    --skill postgres-patterns --skill database-migrations --skill swiftui-patterns --skill swift-concurrency-6-2
  add obra/superpowers --skill writing-plans --skill executing-plans --skill test-driven-development --skill using-git-worktrees
  add Jeffallan/claude-skills --skill fullstack-guardian --skill spec-miner --skill the-fool --skill debugging-wizard
  add glittercowboy/taches-cc-resources --skill create-plans --skill debug-like-expert --skill create-agent-skills
  add kepano/obsidian-skills --skill obsidian-markdown --skill json-canvas --skill obsidian-bases
  add anthropics/skills --skill frontend-design --skill skill-creator --skill docx --skill pdf --skill pptx --skill xlsx

  # site-clone and blender-to-web install by copying their skills folder
  tmp=$(mktemp -d)
  for repo in cth9191/site-clone cth9191/blender-to-web; do
    git clone -q --depth 1 "https://github.com/$repo" "$tmp/${repo#*/}"
    cp -R "$tmp/${repo#*/}/skills/"* ~/.claude/skills/
  done
  rm -rf "$tmp"
  (cd ~/.claude/skills/blender-to-web/scripts && npm install --silent --no-fund --no-audit)

  # Plugins: the comunitat mod and two video plugins
  if command -v claude >/dev/null; then
    plugin() { has_plugin "${1%@*}" || { claude plugin marketplace add "$2" >/dev/null 2>&1 || true; claude plugin install "$1"; }; }
    plugin comunitat@jsolee-kit Jsolee/jsolee-kit
    plugin animate@animate cth9191/animate
    plugin lemo-opuscar@lemolab lemomo-ai/lemo-opuscar
  else
    echo "No claude CLI on PATH: add comunitat, animate and lemo-opuscar with /plugin (see the README)."
  fi

  echo "Left out on purpose: onetake (noncommercial licence), gbro-collage-broll (built for Codex), Fresnel (a Mac app),"
  echo "anymachine (a method, not a skill), and ponytail, ECC, claude-mem and gsd, which change how Claude Code behaves."
fi

echo "Done. Restart Claude Code to load the new skills."
