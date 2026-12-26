# Development

Use Python 3.10+ and Node.js 22.19+ for checks. No package installation is required.

```sh
npm run test:thread-tasks
npm run package
```

The suite exercises the stdio server in disposable home directories, verifies package metadata and checks JavaScript syntax. The ZIP contains only the installable plugin. Review the output before distributing it.

For a desktop check, add the repository as a local marketplace with `codex plugin marketplace add "$PWD"` in a disposable profile, then install `thread-tasks@fuze5k-plugins`. Follow the first-run example in the plugin guide. Verify that a click, Undo, search, and a separate empty chat work. A successful stdio test alone cannot confirm desktop rendering.

Use [issues](https://github.com/Fuze5k/thread-tasks/issues) to report reproducible problems with synthetic examples. Keep credentials, personal paths and conversation data out of reports.
