# Netplay

[![build](https://github.com/AmberModding/Netplay/actions/workflows/build.yml/badge.svg)](https://github.com/AmberModding/Netplay/actions/workflows/build.yml)

Multiplayer mod for ARK: Survival Evolved Mobile 2.0.29. Host your island or join a friend by IP over LAN, Radmin VPN or ZeroTier. Experimental.

Requires [AmberCore](https://github.com/AmberModding/AmberCore) and the `arkml.ui` mod from [AmberMods](https://github.com/AmberModding/AmberMods).

## Usage

Copy `ArkMods/netplay` to the `ArkMods` folder on the device. The scripts in `pc` need Python 3 and MuMu Player 12.

- **Host:** run `pc/netplay_host.bat` and keep it open, then press MODS → Netplay → HOST in the game
- **Join:** run `pc/netplay_join.bat` and enter the host's IP, then press JOIN. On a phone, set `server = <ip>` in `ArkMods/netplay/config.ini`
- **Dedicated server:** run `pc/dedicated_server.bat`

Mods with `"network": "required"` in `mod.json` must be the same on the host and every guest. Others are refused with a list of what to install or disable.

## Building

Requires Python 3 and Android NDK r27, with its path in `ANDROID_NDK_HOME`.

```sh
python package.py
```

## License

[GPL-3.0](LICENSE)
