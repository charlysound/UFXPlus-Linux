# Joint Mint22 / Fedora44 prerelease

Suite `0.1.0-alpha.10+release.1` supplies two installable archives and a combined
`SHA256SUMS`. The DEB archive targets Mint 22.x amd64. The RPM archive targets
Fedora 44 x86_64.

## What's new

- The suite pairs TotalMixLike `d24b8a9` with the alpha.38 host and the matching `rme-live-audio` USB streaming program from `a9b2b2b`.
- The host and the matching audio programs support PipeWire operation with the ALSA kernel module unavailable. For native ALSA, both suite archives ship the DKMS module source and `rme-kernel-alsa --prepare`.
- RME USB Settings can switch a supported UFX+ USB 3 connection between Bulk and Iso Transfer Mode. Available hardware controls remain profile-dependent.

TotalMixLike 0.2.0-alpha.122+release.2 is built from `d24b8a986c9e2cedd307e4028600bb6aa049c49e`.

- TotalMixLike recalls compatible `.tmws` workspace blocks on already-open mixers. Exact serial-number matches take priority, with compatible-model matching for the remaining blocks. The offline checks cover Fireface UFX II to UFX and UFX III to UFX+.
- Workspace and snapshot recall preserve more mixer and Matrix presentation settings, including strip state and window positions, across Old Design, New Design and Skin 1.
- This mixer update includes UFX+ changes to DuRec status refresh, Control Room and ARC feedback, Paste Mix, and startup DSP read recovery.

For a suite installation with the matching alpha.38 host, the same TotalMixLike package is also
available directly for [Mint 22 `deb`](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.10%2Brelease.1/TotalMixLike-0.2.0-alpha.122-release.2-mint22-amd64.deb) and [Fedora 44 `rpm`](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.10%2Brelease.1/TotalMixLike-0.2.0-alpha.122-release.2-fedora44-x86_64.rpm).

## Standalone TotalMixLike for Mint 22 and Fedora 44

[Download `TotalMixLike_0.2.0-alpha.122+release.2_linux-x86_64`](https://github.com/charlysound/UFXPlus-Linux/releases/download/v0.1.0-alpha.10%2Brelease.1/TotalMixLike_0.2.0-alpha.122%2Brelease.2_linux-x86_64).
This x86_64 executable opens the offline mixer with the system GTK 4, ALSA and
X11 libraries. The same file passed launch tests on Linux Mint 22 and Fedora 44
with the suite removed. Use the suite archives and installed launcher for live
RME audio, MIDI and control.

```sh
chmod +x 'TotalMixLike_0.2.0-alpha.122+release.2_linux-x86_64'
./TotalMixLike_0.2.0-alpha.122+release.2_linux-x86_64 --offline-mixer 12345678 --offline-model ffufxp
```

SHA-256: `a8116a7fbf1f86f0e37a91c07c8758fac4aec7f95355bf75407f715d8e702926`.
The release lists checksums for both archives, the two packages and the standalone executable in `SHA256SUMS`.

## Source and payload contract

The driver package is `0.1.0~alpha.38+pwtest.3` and the host package is
`0.1.0~alpha.38+pwtest.3+alsa.1+iso.1+release.1`. TotalMixLike is `0.2.0~alpha.122+release.2`. The exact final commits, package versions, asset URLs,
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
