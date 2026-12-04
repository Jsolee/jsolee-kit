---
description: Install the whole jsolee-kit pack, with every skill the kit points to, the comunitat mod and the video plugins
---

Install the whole jsolee-kit pack for the user.

1. Download the installer to a temporary file and read it:
   `curl -fsSL https://raw.githubusercontent.com/Jsolee/jsolee-kit/main/install.sh -o "${TMPDIR:-/tmp}/jsolee-kit-install.sh"`
2. Tell the user in three or four lines what `--all` installs and what it leaves out on purpose, then run it:
   `bash "${TMPDIR:-/tmp}/jsolee-kit-install.sh" --all`
   It needs Node and git, and the `claude` CLI on PATH for the plugins. It takes a few minutes, so run it in the background if your shell has a short timeout.
3. When it ends, report what was installed and anything that failed, with its error. Close by saying that Claude Code needs a restart to load the new skills and plugins.
