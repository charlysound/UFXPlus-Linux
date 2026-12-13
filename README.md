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
   and version, CPU architecture, running kernel, and any installed suite packages.
2. Read the installation guide and the latest release notes linked above.
   From that release, choose the full RPM archive for Fedora or the full DEB
   archive for Linux Mint or Ubuntu. Verify the archive's SHA-256 against
   SHA256SUMS from the same release before extracting it. From the extracted
   suite directory, run ./install.sh --verify-only, then run
   ./install.sh --preflight-only. If either check fails, explain why before
   installing anything.
3. Check that the development files for the exact running kernel are installed
   or available from the system's configured repositories. Install the matching
   kernel-devel on Fedora or Linux headers on Mint or Ubuntu if needed. If the
   exact files are unavailable, explain the blocker before changing the suite.
   Preserve Secure Boot and the default boot entry. Ask before adding or
   replacing a kernel, downgrading the suite, or rebooting.
4. If a DAW or mixer is open, ask me to close it normally. Use the bundled
   installer's settings backup and follow the installation guide above for stopping
   any active RME user services. Run ./install.sh as my desktop user, allowing
   the installer to request administrator authentication for package operations.
5. Follow the installation guide above to prepare the driver for the running
   kernel and start its user service. Verify the installed versions of all three
   packages, that snd-rme-pcm loads on this kernel, and that the RME user service
   is active. If an RME interface is connected, check the expected audio and MIDI
   devices for that model. Report the checks that passed, anything
   pending, and where the settings backup and installation logs were saved.
```

The suite is tested on Linux Mint 22.x and Fedora 44 on x86_64. The current DEB
installer also accepts Ubuntu 24.04 on amd64 through its platform check. Driver
activation requires development files that match the running kernel.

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
checksums. [Release notes and all downloads](https://github.com/charlysound/UFXPlus-Linux/releases/tag/v0.1.0-alpha.9%2Brelease.1)

| Distribution | Download for x86_64 |
| --- | --- |
| Linux Mint 22.x | [Suite with DEB packages](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.9%2Brelease.1/ufxplus-linux-suite_0.1.0-alpha.9%2Brelease.1_amd64.tar.gz) |
| Fedora 44 | [Suite with RPM packages](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.9%2Brelease.1/ufxplus-linux-suite_0.1.0-alpha.9%2Brelease.1_fedora44_x86_64.tar.gz) |

For an existing suite installation, the same TotalMixLike package is also
available directly for [Mint 22 `deb`](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.9%2Brelease.1/TotalMixLike-0.2.0-alpha.122-release.1-mint22-amd64.deb) and [Fedora 44 `rpm`](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.9%2Brelease.1/TotalMixLike-0.2.0-alpha.122-release.1-fedora44-x86_64.rpm).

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

On Fedora, the `kernel-devel` package must match the selected kernel, including
custom and T2 kernels. Run the module preparation helper after installing.

```sh
sudo /usr/libexec/ufxplus-linux/fedora-admin
```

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
control and audio/MIDI. [Download the standalone TotalMixLike executable](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.9%2Brelease.1/TotalMixLike_0.2.0-alpha.122%2Brelease.1_linux-x86_64)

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
file='TotalMixLike_0.2.0-alpha.122+release.1_linux-x86_64'
printf '%s  %s\n' 'a8116a7fbf1f86f0e37a91c07c8758fac4aec7f95355bf75407f715d8e702926' "$file" | sha256sum -c - &&
  chmod +x "$file" &&
  "./$file" --offline-mixer 12345678 --offline-model ffufxp
```

## What's new in alpha.9

| Component | Package | Version |
| --- | --- | --- |
| UFX+ USB3 compatibility package | `ufxplus-driver` | `0.1.0~alpha.37+release.1` |
| Shared native USB audio/MIDI host and settings | `rme-native-host` | `0.1.0~alpha.37+release.1` |
| TotalMixLike mixer and matching runtime | `oscmix-ufxplus` | `0.2.0~alpha.122+release.1` |

- TotalMixLike recalls compatible `.tmws` workspace blocks on already-open mixers. Exact serial-number matches take priority, with compatible-model matching for the remaining blocks. The offline checks cover Fireface UFX II to UFX and UFX III to UFX+.
- Workspace and snapshot recall preserve more mixer and Matrix presentation settings, including strip state and window positions, across Old Design, New Design and Skin 1.
- This mixer update includes UFX+ changes to DuRec status refresh, Control Room and ARC feedback, Paste Mix, and startup DSP read recovery.

[The component lock](components.lock.json) records exact source revisions,
package versions and checksums. [Joint release procedure](docs/joint-release.md)

## What the tests cover

The release archives passed installation, upgrade, removal and offline mixer
launch checks in Mint 22 and Fedora 44 VMs. The public GitHub `bundle` check
covers both package formats. Physical-device checks are reported separately
from VM results. Full card and rate coverage, long-session stability, physical
hotplug and suspend/resume remain areas for qualification. [Release verification](https://github.com/charlysound/UFXPlus-Linux/releases/tag/v0.1.0-alpha.9%2Brelease.1)

## Remove or build

To remove the suite, close the mixer, stop the RME user services and run
`./install.sh --uninstall` from the extracted archive. Settings are backed up
and preserved. An active owner or busy module prevents final removal.

The public repository vendors the pinned DEBs used to assemble the Mint and
Fedora archives.

```sh
./tools/build-bundle.sh dist
python3 tools/build-fedora-bundle.py --output dist-fedora
```

RPM assembly requires Fedora's build tools. See the release procedure for
build inputs and licensing. [Build and release procedure](docs/joint-release.md)
