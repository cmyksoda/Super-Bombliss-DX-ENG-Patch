# Super Bombliss DX - English Translation

An English translation of *Super Bombliss DX* (スーパーボンブリスDX), Bullet-Proof Software's 1999 Game Boy Color update of *Super Bombliss*, the game released outside Japan as *Tetris Blast*. This is an IPS and BPS patch for the original Japanese ROM.

<p align="center"><img src="images/title.png" width="480" height="432" alt="The Super Bombliss DX title screen: the logo in a dark gray frame, and a menu with 1PLAYER, 2PLAYERS, and OPTION."></p>

## What's translated

Everything you see while playing is already in English, apart from the names of the eight bosses in Fight mode. Seven of them are romanized Japanese, and the last is Mr.Bombl. The patch gives each boss its name from *Tetris Blast*.

| Stage | Original | English |
| --- | --- | --- |
| 1 | UROURO | CUBIT |
| 2 | KAPO | SNAPTOR |
| 3 | YURALIN | GLOOP |
| 4 | NORO | CREEPA |
| 5 | GUU | SQUIDLY |
| 6 | GABA | DUG GRUB |
| 7 | EMUDY | SHADOW |
| 8 | Mr.Bombl | B-BOY |

The patch also changes the last item of a leftover debug menu, URA, to ALT. With the Game Genie code `089-64A-E66`, that menu appears when you start Contest mode.

## Screenshots

<table>
<thead>
<tr><th width="50%">Japanese</th><th width="50%">English</th></tr>
</thead>
<tbody>
<tr>
<td><img src="images/bosses-japanese.png" width="100%" alt="The side panel of Fight mode's eight stages, each with the boss's portrait under its name: UROURO, KAPO, YURALIN, NORO, GUU, GABA, EMUDY, and Mr.Bombl."></td>
<td><img src="images/bosses-english.png" width="100%" alt="The same eight panels in English: CUBIT, SNAPTOR, GLOOP, CREEPA, SQUIDLY, DUG GRUB, SHADOW, and B-BOY."></td>
</tr>
</tbody>
</table>

## Patching

1. Find your own copy of the Japanese ROM. The patch is made for this exact file:
   - File: `Super Bombliss DX (Japan) (En) (SGB Enhanced) (GB Compatible).gbc`
   - Size: 262,144 bytes
   - CRC32: `34C8A4A5`
   - SHA-1: `44070e77eb2b56b67f979e444d404e56b67edbb0`

2. Download one of the patches from the [Releases page](../../releases). They make the same ROM.
   - With `super-bombliss-dx-english.bps`, the patcher checks that it's the right ROM. If you are unsure, use this one.
   - `super-bombliss-dx-english.ips` works with more patchers.

3. Apply it with a patcher such as [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/) in a browser or [Floating IPS](https://github.com/Alcaro/Flips).

4. Check the result. The patched ROM has CRC32 `2B8514D2` and SHA-1 `65ce63e53d0020530521d4604bc61d90c268bce7`. Like the original, it runs on a Game Boy Color, a Super Game Boy, and an original Game Boy. In the mGBA emulator, it reached the first Fight mode stage on all three. All eight stages were checked as a Game Boy Color in PyBoy. It hasn't been tried on real hardware.

## Building

The build reads the Japanese ROM, changes the text, and writes the patched ROM and both patches.

1. Install Python 3. Nothing else is needed.
2. Run the build with the Japanese ROM, then the path for the patched ROM:

   ```sh
   python3 tools/build.py "Super Bombliss DX (Japan) (En) (SGB Enhanced) (GB Compatible).gbc" english.gbc
   ```

The patches go to `patch/`. The build stops if the ROM's SHA-1 doesn't match, or if a name isn't where it expects. `tools/build.py` holds the table of every change, with its offset in the ROM.

## Credits

- **Super Bombliss DX** by Bullet-Proof Software
- **Tetris Blast** by Bullet-Proof Software and Nintendo, the source of the English names
- **[The Cutting Room Floor](https://tcrf.net/Tetris_Blast)**, whose Tetris Blast page lists the Japanese and English boss names and the debug menu's Game Genie code
- **[mGBA](https://mgba.io)** by endrift, the emulator it was tested in
- **[PyBoy](https://github.com/Baekalfen/PyBoy)** by Baekalfen, which took the screenshots

## License

This translation is free software under the [GNU General Public License, version 3 or later](LICENSE).

This translation isn't affiliated with Bullet-Proof Software, Nintendo, or The Tetris Company.

---

*This project was made with AI assistance. For more information, see [my AI usage statement](https://github.com/cmyksoda/cmyksoda/blob/main/AI_USAGE.md).*
