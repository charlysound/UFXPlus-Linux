# Joint Mint22 / Fedora44 prerelease

Suite `0.1.0-alpha.8+release.2` supplies two installable archives and a combined
`SHA256SUMS`. The DEB archive targets Mint 22.x amd64. The RPM archive targets
Fedora 44 x86_64.

## What's new

- The driver and shared host add Digiface Dante Phones submix storage and
  Loopback, original Babyface Instrument and Loopback, and shared live input
  recovery improvements.
- TotalMixLike adds stereo bank operations, refinements to ARC and channel
  settings, a two-row FX layout, line reference choices and Room EQ feedback.
- Workspace recall restores Matrix positions in the saved design. Late
  sidebar events check that their mixer window is still active.
- Fedora preserves the installed kernels and original boot default during suite
  transactions, including when DNF needs to add a newer kernel for DKMS.
- Mint and Fedora installation tests upgrade from the same public alpha.7
  release. The required `bundle` check covers both build and lifecycle jobs.

## Standalone TotalMixLike for Mint 22 and Fedora 44

[Download `TotalMixLike_0.2.0-alpha.119+release.1_linux-x86_64`](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.8%2Brelease.2/TotalMixLike_0.2.0-alpha.119%2Brelease.1_linux-x86_64).
This x86_64 executable opens the offline mixer with the system GTK 4, ALSA and
X11 libraries. The same file passed launch tests on Linux Mint 22 and Fedora 44
with the suite removed. Use the suite archives and installed launcher for live
RME audio, MIDI and control.

```sh
chmod +x 'TotalMixLike_0.2.0-alpha.119+release.1_linux-x86_64'
./TotalMixLike_0.2.0-alpha.119+release.1_linux-x86_64 --offline-mixer 12345678 --offline-model ffufxp
```

SHA-256: `f68f346ffd82b8d53155a2a267759c61cb19c9710d5e116bf03fe438ef52a5fb`.
The two suite archive checksums are listed in `SHA256SUMS`.

## Source and payload contract

The driver and shared host packages are alpha.37+release.1. TotalMixLike is
alpha.119+release.1. The exact final commits, package versions, asset URLs,
runtime/control source inputs and hashes belong in `components.lock.json`.
Do not substitute a package from a different source or a CI-only GUI build.

The complete mixer package must contain the common audio/MIDI runtime and
matching control producer. `tools/verify-mixer-payload.py` checks its source
identity,ABI,manifest and every packaged runtime file. A host-only install
does not supply the bundled mixer runtime. Replacing files also does not
reload already-running services or helpers.

The Fedora adapter preserves the pinned USB access rule,the common kernel
frontend and the shared lifecycle guard. Unknown module source or unexpected
package overlap is rejected. Kernel preparation is explicit;there is no
automatic USB reset,firmware update,DSP profile replay or reboot.

## Release procedure

1. Review the exact driver/mixer source trees and retained qualifications.
   Run the offline workflow commands directly in disposable local VMs before
   any push or workflow request,without USB/audio/home passthrough. Transfer
   local Git bundles over SSH. Preserve failures and fix their causes;do not
   weaken numerical,ownership or device-safety assertions.
2. Build the legacy driver DEB,shared host DEB,complete runtime and mixer DEB
   from clean committed sources. Keep source archives,build inputs and hashes.
3. Pin those three packages in the lock and vendor their exact bytes. Source
   repositories remain private;the distribution can rebuild without private
   source credentials.
4. Run installer, upgrade and removal checks on disposable Mint and Fedora VMs.
   The public GitHub workflow runs its isolated package transaction tests on
   hosted runners.
5. Verify package identities,hashes,full mixer payload and both archive contents.
   Review combined integration before updating main without a force push.
6. Tag the exact published sources. A tag workflow stages a draft;publish only
   after required checks and downloadable assets have been verified.
7. Download release assets again,verify checksums,and record publication
   separately from local installation,activation and hardware qualification.

## Automated coverage and limits

Mint checks the actual signed Mint base-files package in a digest-pinned Mint22
image,installer OS gates,settings backups,explicit downgrade authorization,
corruption rejection,and dpkg installation/upgrade/removal hooks. The upgrade
baseline is a checksum-pinned previous public suite,read from a verified local
cache for direct local CI or downloaded by the published workflow.

Fedora builds native RPMs,checks identities and runs installation/upgrade/
failed-removal/final-removal in an isolated RPM chroot. Kernel-helper fixtures
are inert:these checks do not prove a real kernel module build,boot migration
or audio playback. Retained Fedora hardware evidence is dated separately in
[fedora-qualification.md](fedora-qualification.md).

Component tests include private D-Bus/Xvfb GTK sessions,exact UID/attachment
and completion guards,shared-runtime tests,and strict USB-boundary mutations.
The loopback image fixture uses the real nonzero allocation scale and checks
Cairo status;its exact pixel comparisons are unchanged. Menu scale tests wait
for allocation with the same expected geometry and tolerance.

No CI VM receives a physical card. Software checks do not establish physical
hotplug,power-cycle,wake,recovery latency,every channel/rate combination or
external Dante-network operation. The retained live Linux tests and the current
installed/loaded versions are distinct from this release's source/artifact CI.
