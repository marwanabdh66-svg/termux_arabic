# On-device acceptance tests

Run these tests on the target Samsung Galaxy S8 (SM-G950U, Android 9) after building and installing the app.

## Installation
- [ ] APK installs without changing Android security settings beyond the normal user-approved install flow.
- [ ] If official Termux is present, confirm the package-signature conflict is handled without deleting user data.
- [ ] App launches without crashing.
- [ ] Arabic navigation and terminal input render correctly.

## Real terminal
- [ ] A persistent interactive shell opens (not a simulated command output).
- [ ] Commands execute through the Android/Linux process environment.
- [ ] Input, output, Ctrl+C, Ctrl+D, and terminal resizing work.
- [ ] Closing and reopening a session behaves predictably.

## Termux package environment
- [ ] `pkg update` completes successfully.
- [ ] `pkg install python` installs Python from configured repositories.
- [ ] `python --version` reports the installed interpreter.
- [ ] A Python script can be created and executed.
- [ ] `pkg install git` and `git --version` work.
- [ ] `git clone` can clone a public repository.
- [ ] `pkg install openssh` installs the SSH client.
- [ ] `ssh -V` reports the installed OpenSSH version.
- [ ] Arabic text input, copy/paste, and common keyboard extra keys work.

## Release gate
Do not label the app as ready or publish an APK until the tests above pass on a physical Android 9 device. Record device ABI, build variant, tested repository mirrors, and known limitations with each release.
