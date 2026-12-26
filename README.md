# Thread Tasks

A checklist that stays with your Codex chat. Group related requests, see what is still open, and expand a task to see when it changed and why.

![The Thread Tasks panel in dark and light themes, showing the full checklist and an open-task filter](docs/panel.png)

## Install in Codex

Use a current Codex CLI with plugin support and Python 3.10 or later available as `python3`. The visual panel needs a local desktop chat with MCP Apps support.

```sh
codex plugin marketplace add https://github.com/Fuze5k/thread-tasks.git
codex plugin add thread-tasks@fuze5k-plugins
```

Start a new local chat. For a quick trial, paste this message.

> Use $track-tasks to track two tasks in this chat, “Draft release notes” and “Check the installer”. Open the panel. Leave both tasks open.

Click a circle to complete or reopen a task. **Undo** restores its previous state and note. Click a title to expand its history. Use **Open**, **Closed**, or search to narrow the list.

## Keep track as you work

Once you ask for tracking, the skill tells Codex to record separate requests, update them as work progresses, and check for unfinished items before a final reply. This depends on the agent following the instructions. The plugin runs no background agent and does not monitor messages.

To request tracking across chats in a project, add this line to that project's `AGENTS.md`.

> Use $track-tasks for actionable requests in this project. Check the current chat's tasks before each final reply and explain any unfinished work.

You can also ask “What is still open in this chat?” Text-only clients can use the tools if they supply a thread ID. Restart with a new local chat if the installed tools are missing.

## Data and permissions

The plugin stores one plain-text JSON history per chat in `~/.thread-tasks/`. No account, external API, browser server or package installation is required at runtime. Titles and notes returned to Codex may become part of its model context. Keep sensitive material out of tasks.

[Plugin guide](plugins/thread-tasks/README.md) · [Privacy and data removal](plugins/thread-tasks/PRIVACY.md) · [Security](SECURITY.md) · [Testing](CONTRIBUTING.md)

Thread Tasks is an independent plugin by [Fuze5k](https://github.com/Fuze5k), distributed through this repository's marketplace.

## License

[MIT](LICENSE) © 2026 Fuze5k.
