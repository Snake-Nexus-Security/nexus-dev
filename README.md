# Nexus Dev — Development Manager v0.3.0

**Snake Nexus Security (Pty) Ltd** | Embedded and Linux development tooling

Nexus Dev is an experimental Bash-based development environment manager
for Arch Linux and Snake Nexus Security OS. It groups development tools,
generates generic PlatformIO project skeletons and provides wrappers for
local development workflows.

**Status: development preview. No hardware validation is claimed.**

## Scope

- Development package profiles for embedded systems, debugging, PCB design,
  signal analysis, C/C++, Python, Rust, Qt and kernel development.
- Separate per-user Python environments for PlatformIO and esptool.
- Generic project scaffolds for ESP32-family boards, ESP8266, Arduino AVR,
  STM32 and RP2040.
- Display, touchscreen and sensor dependency profiles.
- CLI entry points for tool availability checks, serial-port listing, version
  and help information, project generation and local builds.

The source also includes an optional wireless dependency profile. This
snapshot contains only generic board scaffolds and does not implement
wireless scanning or attack workflows.

## Supplied projects

| Category | Included smoke-test scaffolds |
| --- | --- |
| Espressif | ESP32, ESP32-S3, ESP32-C3, ESP32-C6, ESP8266 |
| Other microcontrollers | Arduino Uno (AVR), STM32 Nucleo, RP2040 Pico |
| Display | display, TFT, LovyanGFX, OLED |
| Touch | touchscreen, capacitive touch |
| Additional dependency profiles | sensors, wireless |

The CLI also declares an ESP32-S2 generator profile; there is no separate
ESP32-S2 test directory in this snapshot. The reusable ESP32 display template
contains two PlatformIO environments. In all, 16 smoke-test directories and
one template contain 18 configured build environments.

The examples print a serial message. They are project skeletons for future
compilation and hardware testing, not functioning display, RF or sensor drivers.

## Repository structure

- `nexus` — original Bash CLI
- `packages.txt`, `firmware.txt` — reference manifests from the developer
- `templates/` — one reusable display template
- `tests/` — 16 original smoke-test projects
- `scripts/check_source.py` — read-only snapshot checker
- `docs/SOURCE-REVIEW.md` — findings and pending validation

## Verify the source

```sh
python3 scripts/check_source.py
```

The checker verifies file hashes, Bash syntax and PlatformIO configuration
parsing. It does not execute the CLI, install dependencies, build firmware
or communicate with hardware.

## Development limitations

- The original CLI includes system package installation using sudo, network
  downloads, Python virtual-environment dependency management and ESP-IDF
  checkout/install functionality. Do not run installation commands blindly.
- Dependencies are not pinned to reproducible versions in the supplied files.
- The package and firmware manifests are reference lists, not a verified
  installation lockfile.
- Compilation and physical-device tests have not been independently performed.
- Confirm board model, pin assignments, supply voltage and flash/PSRAM settings
  before any firmware upload to owned hardware.

## Licensing and contact

The submitted source archive contained no license file. No open-source license
is assumed or assigned by this snapshot; confirm ownership and licensing
before public redistribution. External tools and libraries retain their
respective licenses.

[Snake Nexus Security (Pty) Ltd](https://snakenexussecurity.netlify.app/)

snakenexusdev@gmail.com
