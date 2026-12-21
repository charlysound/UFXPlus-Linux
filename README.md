# UFX+ Linux — Native RME USB audio and MIDI driver

UFX+ Linux provides a **native USB audio and MIDI driver for RME interfaces**.
It brings multichannel playback and recording to Linux DAWs through ALSA and
PipeWire, and exposes the MIDI ports provided by the interface. The suite also
includes **RME USB Settings** for configuring the device and **TotalMixLike**
for controlling its hardware mixer.

This independent project uses the macOS **RME USB Series driver 3.39**
(`driver_usb_mac_339`, `RMEFirefaceUSB`) as its behavioral reference. The goal
is to reproduce the native USB audio, MIDI, clocking and device-control behavior
with a Linux implementation. The goal includes every sample rate the reference supports for each
interface in its applicable native USB and clock modes.
TotalMixLike follows the TotalMix FX mixer workflow. The current Linux release is an alpha. [RME’s driver reference](https://rme-audio.de/fireface-ufx.html)

UFX+ Linux takes its name from the **RME Fireface UFX+**, the first interface
used for testing. The suite also supports these hardware-tested interfaces.

- **RME Digiface Dante**
- **Original RME Babyface**

Additional native RME USB profiles are at different stages of development.
The table below gives the scope of the hardware tests.

## What's new in alpha.11

[Download the complete suite for Mint or Fedora](#download-and-install).
PipeWire 1.6.12 is our full-width UFX+ test reference. The distribution
provides PipeWire. The installer keeps your existing version.

### Automatic RME graph clock

The complete suite installs the policy with **rme-native-host**. Choose
**PipeWire via snd-rme-pcm** to use the PCM banks. The module runs inside
the system PipeWire 1.6.x server. It applies to connected RME banks across
all channels. It leaves independent graphs and the desktop default devices
alone. At a tie it lowers the competing driver's rank by one and restores
it on separation unless another component has changed it.

Save your work and sign out and back in after installing, upgrading or
removing the suite. The clock policy installer does not restart PipeWire.
Check the next session with `pw-cli ls Module | grep libpipewire-module-rme-clock`.
Use `pw-top` during playback to verify the active graph driver separately.
A custom PipeWire prefix may use its own module and configuration directories.
Do not add a second loader or a global priority override. The packaged policy
stays inactive on 1.0.5. It cannot guarantee the first cycle during transitions
or arbitrate two simultaneously active RME interfaces against each other.

### Choose how audio reaches the interface

Open **RME USB Settings → Clock & Audio → Audio access**. The menu controls
which applications can connect. **PipeWire via snd-rme-pcm** selects how
PipeWire reaches the common USB engine. Hover over the checkbox for details.

| Audio access | Checkbox off | Checkbox on | Named PCM for ALSA apps |
| --- | --- | --- | --- |
| ALSA | ALSA audio only | Disabled | Yes |
| ALSA + PipeWire | Direct PipeWire plus ALSA | PipeWire through the kernel PCM plus ALSA | Yes |
| PipeWire only | Direct PipeWire, bridge closed | PipeWire through the kernel PCM | No |

For a DAW using ALSA alongside desktop audio, choose **ALSA + PipeWire**
and select the named PCM in the DAW. A second application may be unable to
open the same raw `hw:` device while PipeWire owns it. For direct PipeWire
without the kernel bridge, choose **PipeWire only** and clear the box.
This works even with the module installed. ALSA sequencer MIDI is independent.

The checked route needs the matching driver, the `snd-rme-pcm` module and
PipeWire's SPA ALSA plugin. It presents one multichannel source and one sink.
The unchecked route can expose separate groups of ports. Saved direct-route
groups are retained. Existing settings keep their route on upgrade. New
configurations start in mixed mode with the box clear.

### PipeWire compatibility

| Tested server and SPA ALSA adapter | Result at 48 kHz | Recommended action |
| --- | --- | --- |
| 1.6.12 | UFX+ USB 3 opened 94 inputs and 94 outputs simultaneously through `snd-rme-pcm` | Use this reference for the full-width route. Check both directions on your system. |
| 1.0.5 (Mint 22.3) and 1.0.6 | A single adapter exposed at most 64 channels per direction | Leave the box clear for the UFX+ at this rate, or use ALSA directly. |

The 64-channel limit applies to **one SPA ALSA adapter**. The UFX+ hardware
PCM needs all 94 channels per direction at 48 kHz even for a stereo session.
The direct PipeWire groups and ALSA hardware PCM have separate limits.
The suite checks the server before opening wide adapters and rejects incomplete
layouts. Other PipeWire builds, devices and rates need their own checks.

Run `pw-cli info 0` in your desktop session to identify the **running server**.
`pipewire --version` identifies the local executable and library. These versions
can differ. Keep the distribution's server, plugins and session manager together.
An upgrade to PipeWire is optional for the direct route. DKMS builds against
the running Linux kernel independently of PipeWire.

### Other changes since alpha.10

- **Buffer Size (Samples)** includes 256. A sample count here is per channel.
  Compare a fixed request or **Auto (PipeWire)** with **Actual PipeWire block**
  during playback. Confirmation acknowledges the configuration. Verify the
  graph quantum and the ALSA period separately. In ALSA mode the application
  chooses its own period.
- **Safety Offset** and the USB CRC counter help diagnose UFX+ sessions.
  CRC counts observed changes during monitoring. A zero count cannot rule
  out a missed audio deadline or an application dropout.
- **Round-trip latency** shows digital reference values based on the UFX+
  manual. A 32-sample block at 48 kHz lasts 0.667 ms. Input, output and
  queueing all contribute to a round trip. The optional measurement helper
  requires a matching build, an idle AES 13/14 pair, the direct stereo nodes,
  48 kHz and TotalMixLike on the same UFX+. It sends a test signal and changes
  loopback temporarily. Disconnect external destinations before using it.
  The full-width route still needs separate measurement.
- **Streaming and reconnection.** The engine defers an optional playback read
  when the ALSA queue lacks space. TotalMixLike can reconnect to a confirmed
  direct PipeWire-only session with the bridge closed. The standard mixer
  runs independently of optional effects extensions.

**Switching routes** briefly interrupts audio. Save your workspace and
connections first. Stop recording and release the card in direct ALSA
applications. The panel recognizes the PipeWire server using the selected
adapter. Desktop peak meters are temporary and automatic Pulse playback
connections follow the session manager. ALSA-only mode removes the RME
PipeWire ports. Check any manual links when you bring them back. Clear the
checkbox before downgrading to a build without it.

A busy-ALSA warning can appear even after a buffer change was applied.
Check the actual block and your links before retrying. After the switch,
check the desktop input and output defaults. A stereo
group and a full-width device have different names. PulseAudio-compatible
applications may show fewer channels than the native PipeWire graph.

**Qualification.** Opening 94 channels tests capacity. The 133-sample
round-trip target (2.771 ms at 48 kHz with a 32-sample block) remains unverified
for sustained PipeWire use. Earlier direct ALSA results apply to that path
only. Check for XRUNs and audible interruptions under your own workload.

## Install with an AI assistant

Copy the prompt below into Claude Code, Codex, or another AI assistant with
terminal access on the Linux machine where you want to install the suite.

```text
Install or update the complete UFX+ Linux suite on this machine, including the
native RME USB audio and MIDI driver, RME USB Settings, and TotalMixLike. Use
your terminal tools to perform the installation and verify it.

Use these official GitHub links.
- Project repository at https://github.com/charlysound/UFXPlus-Linux
- Installation guide at https://github.com/charlysound/UFXPlus-Linux#download-and-install
- Latest release at https://github.com/charlysound/UFXPlus-Linux/releases/latest

1. Confirm your terminal is on the intended machine. Identify the distribution
   and version, CPU architecture, running kernel and any installed suite packages.
   As my desktop user, run pw-cli info 0 and pipewire --version if available.
   Record the running server, the selected audio route, rate, buffer, default
   devices and current PipeWire links. Identify any local overrides. Save a
   rollback plan before changing packages, services or routing.
2. Read the installation guide and the latest release notes linked above.
   Use only features present in that release. Leave PipeWire and its system
   configuration in place. Ask me before replacing the audio server or changing
   my saved audio route. For a new install, prefer mixed access when available.
   From that release, choose the full RPM archive for Fedora or the full DEB
   archive for Linux Mint or Ubuntu. Verify the archive's SHA-256 against
   SHA256SUMS from the same release before extracting it. From the extracted
   suite directory, run ./install.sh --verify-only, then run
   ./install.sh --preflight-only. If either check fails, explain why before
   installing anything.
3. Prepare the development files for the exact running kernel. Use the configured
   repositories to install matching Linux headers on Mint or Ubuntu or
   kernel-devel on Fedora. If that kernel cannot build the module, install and
   prepare a supported distribution kernel and its matching development files.
   Keep the existing kernels and boot entries, preserve Secure Boot, and arrange
   a boot into the prepared kernel when needed. Ask me before rebooting and
   continue verification on the prepared kernel after the reboot.
4. If a DAW or mixer is open, ask me to close it normally. Follow the guide to
   stop any active RME user services. Run ./install.sh as my desktop user, allowing
   the installer to request administrator authentication. It backs up my settings
   and installs the full set of DEB or RPM packages. Keep the backup path and
   previous matching packages. Preserve workspaces and custom routing.
5. With RME audio stopped, run sudo rme-kernel-alsa --prepare to build, install
   and load snd-rme-pcm for the running kernel. If Secure Boot requires key
   enrollment, follow the distribution's module-signing procedure. Fix failures
   and resume after any required boot step. Check that the loaded module matches
   the running kernel before starting the RME user service.
6. Start rme-native-devices.service as my desktop user. Verify the three
   package versions, running binaries, rme-kernel-alsa --status, ALSA playback
   and capture, and MIDI. Reopen RME USB Settings and TotalMixLike and confirm
   the same interface, rate, saved settings and routing. If the card is absent,
   label hardware checks pending. Do not send test tones or change loopback.
7. Verify the selected backend in RME USB Settings. For PipeWire via
   snd-rme-pcm on the system 1.6.x server, check package ownership of
   97-rme-clock.conf and libpipewire-module-rme-clock.so. After the next
   login confirm module loading with pw-cli ls Module and inspect the
   active graph in pw-top. Never restart an active session without consent.
   For UFX+ USB 3 at 48 kHz, the checked route requires 94 inputs AND 94 outputs
   through the SPA ALSA adapters. PipeWire 1.6.12 is the tested reference.
   The 1.0.5 and 1.0.6 adapters stop at 64 channels each. In that case, offer
   direct PipeWire or ALSA and report the full-width route as unavailable.
   Verify native ports, not only the channel count shown by a Pulse client.
   Never silently switch routes or claim a partial layout works. Keep other
   interfaces and their profiles intact. Check desktop defaults afterwards.
8. During normal use, compare the requested buffer with the actual graph
   quantum in pw-top. For the checked route verify the actual ALSA periods,
   PCM owners and active ports in both directions when streams are available.
   Separate verified results from pending checks. Report any blocker, backup
   path and rollback steps. A working desktop alone does not verify the
   requested hardware ALSA installation.
```

The suite is tested on Linux Mint 22.x and Fedora 44 on x86_64. The current DEB
installer also accepts Ubuntu 24.04 on amd64 through its platform check. The
assisted install above prepares the ALSA module for the running kernel.

## Devices and current qualification

These three interfaces have been exercised on physical hardware across several
development releases. The sample rates below describe those tests. The device
profile, transport and clock mode determine available rates and active channels.

| Tested interface | Examples of hardware checks |
| --- | --- |
| **RME Fireface UFX+** | ALSA capture and playback at 44.1, 48, 88.2, 96, 176.4 and 192 kHz. Separate checks covered MIDI registration, PipeWire playback links and live mixer selection. |
| **RME Digiface Dante** | USB capture and playback at 44.1, 48, 88.2, 96, 176.4 and 192 kHz across two campaigns. Separate tests exercised stereo Dante-network reception and transmission at 48 kHz. |
| **Original RME Babyface** | Hardware rate changes and ALSA capture at 44.1, 88.2 and 192 kHz. A separate Fedora 44 test exercised simultaneous capture and playback at 44.1 kHz. |

The UFX+ macOS reference also lists 32, 64 and 128 kHz. End-to-end Linux
qualification for those three rates remains open in the retained hardware
evidence. [UFX+ manual, §§15.3–15.4](https://rme-audio.de/downloads/fface_ufxplus_e.pdf#page=39)

Availability of controls and ports depends on the interface, firmware, rate
and clock mode. [Fedora hardware test details](docs/fedora-qualification.md#executed-checks--26-october-2026)

## Download and install

Both archives are published under the same release. Each contains the driver,
Linux host and settings components, TotalMixLike, an installer, licenses and
checksums. [Release notes and all downloads](https://github.com/charlysound/UFXPlus-Linux/releases/tag/v0.1.0-alpha.11%2Brelease.1)

| Distribution | Download for x86_64 |
| --- | --- |
| Linux Mint 22.x | [Suite with DEB packages](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.11%2Brelease.1/ufxplus-linux-suite_0.1.0-alpha.11%2Brelease.1_amd64.tar.gz) |
| Fedora 44 | [Suite with RPM packages](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.11%2Brelease.1/ufxplus-linux-suite_0.1.0-alpha.11%2Brelease.1_fedora44_x86_64.tar.gz) |

The same files are available individually for managed installations.
For a fresh setup use the complete archive above. Keep all three packages together.

| Component | Mint 22 | Fedora 44 |
| --- | --- | --- |
| Driver | [DEB](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.11%2Brelease.1/ufxplus-driver-0.1.0-alpha.39-release.1-mint22-amd64.deb) | [RPM](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.11%2Brelease.1/ufxplus-driver-0.1.0-alpha.39-release.1-fedora44-x86_64.rpm) |
| Linux host, USB Settings and clock policy | [DEB](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.11%2Brelease.1/rme-native-host-0.1.0-alpha.39-release.1-mint22-amd64.deb) | [RPM](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.11%2Brelease.1/rme-native-host-0.1.0-alpha.39-release.1-fedora44-x86_64.rpm) |
| TotalMixLike and native runtime | [DEB](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.11%2Brelease.1/TotalMixLike-0.2.0-alpha.123-release.1-mint22-amd64.deb) | [RPM](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.11%2Brelease.1/TotalMixLike-0.2.0-alpha.123-release.1-fedora44-x86_64.rpm) |

Extract the archive and run these commands from its directory as your desktop
user. The installer requests administrator authorization for package operations.

```sh
./install.sh --verify-only
./install.sh --preflight-only
./install.sh
```

Before upgrading, close your DAW and TotalMixLike and stop the RME user
services. The installer verifies package identities and hashes and backs up
existing XDG settings. A running mixer or service prevents an upgrade. If you
skip optional service startup, enable the driver when you are ready to use it.

### Audio, settings and mixer

After preparing the kernel module, start the per-user driver service and open
whichever control application you need. Run both applications as your desktop
user.

```sh
systemctl --user enable --now rme-native-devices.service
rme-driver-panel
oscmix-ufxplus
```

`rme-driver-panel` opens RME USB Settings. `oscmix-ufxplus` launches TotalMixLike.
In your DAW, select the interface's named ALSA device or connect the required
PipeWire inputs and outputs. The driver service owns the audio stream, so
closing TotalMixLike leaves audio running.

### Kernel frontend and Fedora

Audio and device control run in userspace. The small `snd-rme-pcm` kernel module
exposes native ALSA PCM devices. DKMS builds it using the development files
for your running kernel. Secure Boot follows the system's normal module-signing
policy. Running the binaries requires neither Rust/Cargo nor GTK development
headers.

The archives contain the DKMS source and the `rme-kernel-alsa` tool. Prepare
hardware ALSA after installing the suite and while the RME services are stopped.

```sh
rme-kernel-alsa --status
sudo rme-kernel-alsa --prepare
```

Install development files matching `uname -r`. Use the Linux headers on Mint
or Ubuntu, or `kernel-devel` on Fedora. Custom kernels such as T2 need the
files supplied by their kernel provider. The matching host and audio programs
also support PipeWire when the ALSA module is unavailable.

### What requires `snd-rme-pcm`

Without a loaded `snd-rme-pcm` module, these features are unavailable.

- A native RME ALSA sound card in `aplay -l` and `arecord -l` or in applications
  that enumerate hardware ALSA cards.
- Direct multichannel playback and recording through the RME `hw:` ALSA device.
- The ALSA-only backend for running the RME audio path without a PipeWire server.

With the direct route selected, PipeWire still exposes the enabled RME audio ports. Compatible applications
can use them through PipeWire or its JACK interface. ALSA sequencer MIDI and
supported mixer controls are separate from the ALSA audio card.

The Fedora installer preserves installed kernels and the boot default. Fresh
installs leave existing boot images untouched. When removing an older module
from an existing boot image is required, the adapter validates the replacement
before installing it. Reboots, firmware updates and USB resets are initiated
separately from package installation. [Fedora qualification notes](docs/fedora-qualification.md)

## How the driver is adapted to Linux

| Linux component | What it provides |
| --- | --- |
| **Native USB engine** | A common userspace engine handles device discovery, audio streaming and control. Per-interface profiles define channel layout, supported controls and rate-dependent formats. |
| **ALSA PCM and sequencer** | The kernel frontend exposes recording and playback to ALSA applications. The MIDI service registers the ports available on each interface in the ALSA sequencer. Named aliases help identify cards across sessions. |
| **PipeWire audio graph** | Enabled groups appear as device nodes with physical connector names, ready to connect in qpwgraph or a DAW. Node visibility is saved per device. The ALSA-only backend works without a PipeWire server. |
| **Desktop and service integration** | `udev` handles USB access and the `systemd --user` service manages device owners. RME USB Settings exposes device status and settings such as sample rate and clock source where the profile supports them. |
| **Linux packaging and storage** | Mint uses APT and Fedora uses DNF. Desktop settings and mixer state use XDG locations. Package upgrades and removal save a settings backup. |

## Additional capabilities in the Linux suite

- **Multiple interfaces in one session.** Each interface has its own audio and
  MIDI owner and can run at its supported rate. Switching the viewed device in
  TotalMixLike leaves the existing audio owners and DAW routing in place.
  Interfaces with independent clocks remain separate clock domains.
- **Targeted audio recovery.** Supported stream faults can recover through the
  affected device's owner. An enabled PipeWire endpoint can be recreated
  without reopening USB in the qualified recovery path.
- **Hardware mixer workflows in TotalMixLike.** Submix routing, Matrix,
  snapshots and workspaces, stereo bank operations, MIDI/OSC control and ARC
  key assignments are available according to device capabilities. ARC key
  presets can be edited without an ARC USB controller.
- **Offline mixer.** The same downloadable executable opens an offline UFX+
  mixer on Mint 22 and Fedora 44. It can be used to explore the interface before
  installing the driver or connecting hardware.

## Run TotalMixLike without installing the suite

The standalone x86_64 executable opens the offline mixer using system GTK 4,
ALSA and X11 libraries. It passed launch tests on both distributions after the
suite was removed. Use the installed suite and its launcher for live RME device
control and audio/MIDI. [Download the standalone TotalMixLike executable](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.11%2Brelease.1/TotalMixLike_0.2.0-alpha.123%2Brelease.1_linux-x86_64)

If the desktop is missing the runtime libraries, install the packages for your
system.

```sh
# Linux Mint 22.x
sudo apt install libgtk-4-1 libasound2t64 libx11-6

# Fedora 44
sudo dnf install gtk4 alsa-lib libX11
```

From the download directory, verify the SHA-256, make the file executable and
start the offline Fireface UFX+ mixer.

```sh
file='TotalMixLike_0.2.0-alpha.123+release.1_linux-x86_64'
printf '%s  %s\n' '656b4e2fa68c89ddce94f166808436cccea70e1d116bb880202188c2425dce6c' "$file" | sha256sum -c - &&
  chmod +x "$file" &&
  "./$file" --offline-mixer 12345678 --offline-model ffufxp
```

## Published components for alpha.11

| Component | Package | Version |
| --- | --- | --- |
| UFX+ USB3 compatibility package | `ufxplus-driver` | `0.1.0~alpha.39+release.1` |
| Shared native USB audio/MIDI host and settings | `rme-native-host` | `0.1.0~alpha.39+release.1` |
| TotalMixLike mixer and matching runtime | `oscmix-ufxplus` | `0.2.0~alpha.123+release.1` |

TotalMixLike `dead1e1` ships the native runtime and controls from `96c618e`.

[The component lock](components.lock.json) records exact source revisions,
package versions and checksums. [Joint release procedure](docs/joint-release.md)

## What the tests cover

The release archives passed installation, upgrade, removal and offline mixer
launch checks in Mint 22 and Fedora 44 VMs. The public GitHub `bundle` check
covers both package formats. Physical-device checks are reported separately
from VM results. Full card and rate coverage, long-session stability, physical
hotplug and suspend/resume remain areas for qualification. [Release verification](https://github.com/charlysound/UFXPlus-Linux/releases/tag/v0.1.0-alpha.11%2Brelease.1)

## Remove or build

To remove the suite, close the mixer, stop the RME user services and run
`./install.sh --uninstall` from the extracted archive. Settings are backed up
and preserved. An active owner or busy module prevents final removal.
Removing `rme-native-host` also removes the packaged clock module and
`97-rme-clock.conf`. Sign out and back in to unload a running copy.
Files added manually under a custom PipeWire prefix or in your home
directory remain under your control.

The public repository vendors the pinned DEBs used to assemble the Mint and
Fedora archives.

```sh
./tools/build-bundle.sh dist
python3 tools/build-fedora-bundle.py --output dist-fedora
```

RPM assembly requires Fedora's build tools. See the release procedure for
build inputs and licensing. [Build and release procedure](docs/joint-release.md)
