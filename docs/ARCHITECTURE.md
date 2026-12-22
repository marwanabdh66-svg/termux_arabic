# TERMUX ARABIC — Architecture

## Product rule
This project must provide a real Android terminal and real Linux userland packages. A web terminal, command simulator, or UI-only mock is not an acceptable implementation.

## Technical foundation
- Upstream application: https://github.com/termux/termux-app
- Package ecosystem: https://github.com/termux/termux-packages
- Terminal emulator view: upstream Termux terminal-view component.
- Shared Android integration: upstream termux-shared component.
- Package bootstrap: upstream apt-based Termux bootstrap for the selected Android ABI.
- Minimum Android target: Android 7.0 (API 24), subject to upstream compatibility.

## Rebranding and compliance
1. Preserve upstream license and copyright notices.
2. Keep a clear attribution to the Termux project and document all local changes.
3. Change application name, application ID, icons, colors, and Arabic navigation only after the upstream build is reproducible.
4. Do not imply this is an official Termux release.
5. Do not redistribute upstream binaries without checking their individual licenses and build requirements.

## Implementation sequence
1. Import the complete upstream source tree (including submodules and required components); do not recreate it from snippets.
2. Build the unmodified upstream app against the supported Android SDK/NDK.
3. Verify installation and a real interactive shell on an Android 9 device.
4. Apply Arabic-first UI and TERMUX ARABIC branding while retaining the terminal engine and package bootstrap.
5. Verify package operations (update, install Python, run Python, Git) on-device.
6. Add optional quality-of-life features only after the core shell passes those tests.

## Current repository status
The repository currently contains project documentation only. No APK has been built, and no Android shell implementation is claimed yet.
