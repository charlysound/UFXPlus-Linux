# UFX+ Linux alpha.11 for Linux Mint 22 and Fedora 44

Choose the complete amd64 DEB archive for Mint or the x86_64 RPM archive
for Fedora. Verify SHA256SUMS before extracting. Run ./install.sh --verify-only,
./install.sh --preflight-only and ./install.sh from the extracted directory.
Each archive contains ufxplus-driver, rme-native-host and TotalMixLike.
The same three packages are also available individually for each distribution.
Use the archive for a complete installation including the clock policy.

## What's new

- The native host packages install and remove the RME graph clock policy on Mint and Fedora. On PipeWire 1.6.x the policy resolves maximum-rank ties in graphs connected to the RME PCM banks. It releases competing drivers when they disconnect. The module never connects audio ports.
- RME USB Settings separates **Audio access** from **PipeWire via snd-rme-pcm**. You can choose direct PipeWire without opening the ALSA bridge. TotalMixLike can reconnect to that session.
- Buffer choices include 256 samples. Compare the selected block with the observed PipeWire quantum. UFX+ diagnostics include Safety Offset, USB CRC and round-trip timing.
- PipeWire 1.6.12 is the full-width 94-channel UFX+ reference at 48 kHz. The 1.0.5 SPA ALSA adapter stops at 64 channels. Use direct PipeWire or direct ALSA there. The suite leaves the system audio server in place.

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

TotalMixLike comes from `dead1e172028620a02fc7fa9be54d347e8f6fb60`.
The USB engine, Linux host, USB Settings and control producer come from `96c618e6cb89dd3c2835a397e4deb5e976047526`.

The 2.771 ms round trip at 48 kHz and 32 samples remains a target. Graph
changes can interrupt audio. Save routing and check links and the actual
quantum if a busy-ALSA warning appears after a buffer change.

For a suite installation with the matching alpha.39 host, the same TotalMixLike package is also
available directly for [Mint 22 `deb`](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.11%2Brelease.1/TotalMixLike-0.2.0-alpha.123-release.1-mint22-amd64.deb) and [Fedora 44 `rpm`](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.11%2Brelease.1/TotalMixLike-0.2.0-alpha.123-release.1-fedora44-x86_64.rpm).

## Standalone TotalMixLike for Mint 22 and Fedora 44

[Download `TotalMixLike_0.2.0-alpha.123+release.1_linux-x86_64`](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.11%2Brelease.1/TotalMixLike_0.2.0-alpha.123%2Brelease.1_linux-x86_64).
This x86_64 executable opens the offline mixer with the system GTK 4, ALSA and
X11 libraries. The same file passed launch tests on Linux Mint 22 and Fedora 44
with the suite removed. Use the suite archives and installed launcher for live
RME audio, MIDI and control.

```sh
chmod +x 'TotalMixLike_0.2.0-alpha.123+release.1_linux-x86_64'
./TotalMixLike_0.2.0-alpha.123+release.1_linux-x86_64 --offline-mixer 12345678 --offline-model ffufxp
```

SHA-256: `656b4e2fa68c89ddce94f166808436cccea70e1d116bb880202188c2425dce6c`.
The release lists checksums for both archives, the six packages and the standalone executable in `SHA256SUMS`.

## Source and payload contract

The driver package is `0.1.0~alpha.39+release.1` and the host package is
`0.1.0~alpha.39+release.1`. TotalMixLike is `0.2.0~alpha.123+release.1`. The exact final commits, package versions, asset URLs,
runtime/control source inputs and hashes belong in `components.lock.json`.
Do not substitute a package from a different source or a CI-only GUI build.

The complete mixer package must contain the common audio/MIDI runtime and
matching control producer. `tools/verify-mixer-payload.py` checks its source
identity, ABI, manifest and every packaged runtime file. A host-only install
does not supply the bundled mixer runtime. Replacing files also does not
reload already-running services or helpers.

The Fedora adapter preserves the pinned USB access rule, the common kernel
frontend and the shared lifecycle guard. Unknown module source or unexpected
package overlap is rejected. Kernel preparation is explicit. There is no
automatic USB reset, firmware update, DSP profile replay or reboot.

## Release procedure

1. Review the exact driver/mixer source trees and retained qualifications.
   Run the offline workflow commands directly in disposable local VMs before
   any push or workflow request, without USB/audio/home passthrough. Transfer
   local Git bundles over SSH. Preserve failures and fix their causes;do not
   weaken numerical, ownership or device-safety assertions.
2. Build the legacy driver DEB, shared host DEB, complete runtime and mixer DEB
   from clean committed sources. Keep source archives, build inputs and hashes.
3. Pin those three packages in the lock and vendor their exact bytes. Source
   repositories remain private;the distribution can rebuild without private
   source credentials.
4. Run installer, upgrade and removal checks on disposable Mint and Fedora VMs.
   The public GitHub workflow runs its isolated package transaction tests on
   hosted runners.
5. Verify package identities, hashes, full mixer payload and both archive contents.
   Review combined integration before updating main without a force push.
6. Tag the exact published sources. A tag workflow stages a draft. Publish only
   after required checks and downloadable assets have been verified.
7. Download release assets again, verify checksums, and record publication
   separately from local installation, activation and hardware qualification.

## Automated coverage and limits

Mint checks the actual signed Mint base-files package in a digest-pinned Mint22
image, installer OS gates, settings backups, explicit downgrade authorization,
corruption rejection, and dpkg installation/upgrade/removal hooks. The upgrade
baseline is a checksum-pinned previous public suite, read from a verified local
cache for direct local CI or downloaded by the published workflow.

Fedora builds native RPMs, checks identities and runs installation/upgrade/
failed-removal/final-removal in an isolated RPM chroot. Kernel-helper fixtures
are inert. These checks do not prove a real kernel module build, boot migration
or audio playback. Retained Fedora hardware evidence is dated separately in
[fedora-qualification.md](fedora-qualification.md).

Component tests include private D-Bus/Xvfb GTK sessions, exact UID/attachment
and completion guards, shared-runtime tests, and strict USB-boundary mutations.
The loopback image fixture uses the real nonzero allocation scale and checks
Cairo status. Its exact pixel comparisons are unchanged. Menu scale tests wait
for allocation with the same expected geometry and tolerance.

No CI VM receives a physical card. Software checks do not establish physical
hotplug, power-cycle, wake, recovery latency, every channel/rate combination or
external Dante-network operation. The retained live Linux tests and the current
installed/loaded versions are distinct from this release's source/artifact CI.
