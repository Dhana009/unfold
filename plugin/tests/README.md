# plugin/tests

**For:** whoever changes `hooks/register.ts`, Unfold's link to the plugboard hub
**What:** tests of the hub link, run by Claude Code's own test runner: `claude plugin test plugin` from the repository root.
The Python scripts are tested in [../../tests/](../../tests/README.md).

| File | Tests |
|---|---|
| `register.test.ts` | With the hub: hello with the plugin's version, one warning naming a bank whose index needs a build, none when every index is fresh or the check fails. Without the hub: the warning is a toast, and nothing shows when every index is fresh |
| `hub.ts` | The stand-in hub, copied from plugboard ([../NOTICE-plugboard.md](../NOTICE-plugboard.md)); never edit it here |
