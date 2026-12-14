# Aqua Design Standards

A `SessionStart` hook prints `standards/DESIGN-STANDARDS.md` into each Claude Code or Cowork session: the design review pipeline and the precedence for resolving conflicting skill advice. Chat ignores hooks, so this plugin has no effect there.

`standards/DESIGN-STANDARDS.md` is generated from `profile/CLAUDE.md` by `scripts/build-plugins.sh`. Use it together with `aqua-design-skills`.
