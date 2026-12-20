# EasyCast

**Click-casting for OctoWoW, using your existing unit frames.**

EasyCast assigns spells and actions to mouse buttons, the mouse wheel and additional keyboard keys. Heal and buff friendly units, attack enemies, and keep the familiar interface instead of replacing it with another set of unit frames.

**Version:** 0.7.42-alpha · **Author:** VanCleef

## Screenshots

### Settings

![EasyCast settings](https://raw.githubusercontent.com/edwinvancleef577/easythreat/main/EasyThreat/GithubImages/easycast_menu.png)

### Tooltip integration with EasyThreat

![EasyCast spell hints alongside EasyThreat bars](https://raw.githubusercontent.com/edwinvancleef577/easythreat/main/EasyThreat/GithubImages/aggro%20und%20quickcast.png)

### In-game overview

![EasyCast and EasyThreat in the game interface](https://raw.githubusercontent.com/edwinvancleef577/easythreat/main/EasyThreat/GithubImages/fullscreen.png)

## Features

- Separate friendly and hostile bindings, with Shift, Ctrl, Alt and their combinations.
- Click-casting on supported existing player, target and party frames.
- Optional world casting, including left/right mouse buttons and two-button running.
- Spell-name entry and drag-and-drop assignment; support for macros, items, action-bar slots and basic target actions.
- Self-cast and bypass modifiers, selectable under Options.
- Named profiles and copying bindings between modifiers within the same target type.
- Compact binding hints: a separate tooltip or icons integrated into the WoW unit tooltip.
- Cooldown displays, insufficient-mana feedback, range feedback where supported, and indicators for detected self-only spells.
- Independent visibility and positioning for Friendly / World, Hostile / World, Friendly / Unit frames and Hostile / Unit frames.
- Minimap settings button and optional diagnostics.
- Interface languages: English, German, French, Spanish, Brazilian Portuguese, Russian, Korean and Simplified Chinese.

## Installation

### OctoWoW Launcher

Add this Git URL in the launcher's addon manager:

`https://github.com/edwinvancleef577/EasyCast.git`

Use the capitalization shown above, especially on case-sensitive systems. The repository root contains `EasyCast.toc`, Lua files and `Media/`, so the launcher can clone and update it directly.

If the launcher reports **Missing .toc file** on Linux and you have `easycast/EasyCast.toc`, close the game and launcher. Rename the outer folder from `easycast` to `EasyCast` if that destination does not already exist. Restart the launcher and check for updates.

If an earlier attempt shows **Failed to install**, close the game, back up your existing addon folder outside `Interface/AddOns`, remove the failed entry in the launcher and add the URL again. Keep the game's `WTF` folder / SavedVariables; they contain your settings. A manually installed copy may need the same one-time replacement before the launcher can manage it.

### Manual ZIP installation

1. Choose **Code → Download ZIP** and extract the archive.
2. Rename the extracted repository folder (for example `easycast-main`) to **EasyCast**.
3. Copy that folder into your game's `Interface/AddOns` directory.
4. Check that the resulting path is `Interface/AddOns/EasyCast/EasyCast.toc`, with no extra nested `EasyCast` folder.
5. Enable EasyCast on the character-selection screen, then open settings with **`/ec`** or the minimap icon.

When updating manually, close the game and replace the addon folder. Keep your SavedVariables to retain settings.

## Quick start

### 1. Assign spells

Open **Casting**, choose **Friendly** or **Hostile**, then choose a modifier. Start typing a learned spell name to see matching spells with icons. Click a suggestion or press Tab to accept the first match. Bare names use the highest learned rank; type `(` after the name to find a specific rank. You can also drag a spell icon into a row. Press Enter or leave the field to save typed names.

The row's type selector also supports macros, items, action-bar slots and target actions. Additional keys, including function keys, can be added to the list. Native WoW raid-target marker bindings retain priority over EasyCast.

To copy a setup, select the destination modifier at the top, select the source beside **Copy from**, then copy. This replaces the destination list, including empty entries, within Friendly or Hostile only.

### 2. Enable world casting

World casting is **off by default**. Enable it under **Options** after configuring your bindings.

- **Left / Right:** cast on a short release. The maximum hold time defaults to 150 ms; the drag threshold defaults to 6 pixels. Both are adjustable.
- **Middle / Mouse 4 / Mouse 5 / keyboard:** cast on release without the left/right duration and movement filter.
- **Mouse wheel:** performs the assigned action on each wheel step.
- **Both mouse buttons:** running takes priority over casting. Release either button to stop; the gesture does not trigger a spell.

For hostile world targets, choose **Select first** or **Direct**. Select first lets a left-click select a different enemy before casting on a subsequent click. Direct selects and casts when the client provides a reliable target identity. Without that identity, selecting the target first remains necessary.

A friendly world unit takes priority when the exact input has a friendly binding. If that input has no friendly binding and an enemy is selected, EasyCast can use the selected enemy instead. Friendly casts restore the previous selection after the cast attempt.

**Vendors and quest givers:** Right-click them normally in the world. EasyCast leaves the original WoW binding active for NPC interactions, even with an enemy selected. If the client cannot report NPC services, this applies to all non-attackable NPCs. Players, player-controlled pets, explicit self-casts, other buttons and unit frames keep their normal bindings.

### 3. Set self-cast and bypass modifiers

Under **Options**, choose a self-cast modifier, such as **Shift**, and configure its spells under **Friendly**. Holding it in the world explicitly targets yourself. This also works when the client does not report your own character under the mouse.

Choose a different bypass modifier, such as **Alt**. Hold it **before clicking** to interact with NPCs or use ordinary WoW mouse actions. Leave a binding empty if you want that input to retain its normal behavior whenever possible.

### 4. Adjust tooltips

Choose a shared tooltip style, layout, icon size, spacing and input labels. Then select one of the four friendly/hostile and world/unit-frame contexts to adjust visibility and positioning. Standard WoW unit tooltips can be switched independently for each context.

Range and target restrictions use faded, desaturated spell icons with a small reason indicator. A self-only symbol marks detected self-cast restrictions; range arrows appear when the available data supports them. A small light-red droplet means insufficient mana: the spell icon becomes grey and 70% transparent until enough mana returns. Mana checks use the exact learned rank and work without action-bar slots, using a direct client check or the localized spell-tooltip cost. Unavailable cost or range information is kept unknown. Self-only and range warnings take priority when several restrictions apply.

### 5. Save a profile

Use **Options → Profiles** to save a named set of bindings and tooltip settings. Profiles also retain world-casting settings and additional keys.

## Compatibility and limits

EasyCast targets the OctoWoW / Vanilla-style interface (`11200`) and has been tested in OctoWoW 1.18.1. It is designed to fit alongside DragonForgeUI, ShaguTweaks and EasyThreat. Compatibility with every frame replacement or client modification is not guaranteed.

Basic casting has a Vanilla fallback and does not require SuperWoW. Optional client extensions can provide more reliable unit identities, spell IDs and range information; available APIs are detected at runtime.

- **Range without action-bar buttons:** supported when the client exposes a suitable spell-range API. The stock fallback requires a matching spell/rank in an action slot and only applies to the selected target. The action-bar button itself does not have to be visible.
- **Own character in the world:** some clients do not expose a mouseover unit for the player's model. Use the self-cast modifier in that case.
- **Changing game language:** changing the EasyCast menu language does not translate spell names. Bindings and saved profiles now retain genuine spell IDs when the client exposes them through the spellbook, name lookup or spell hyperlinks. This preserves spell identity, icons and rank selection across client-language changes. Before changing language, load this version in the old game language, then log out or reload to save migrated bindings. A stock client without any spell-ID API cannot reliably translate previously saved names; already foreign-language bindings without an ID may still need one-time reassignment.
- **Macros and actions:** execution depends on the APIs and restrictions of the client. EasyCast does not automatically retry a failed cast through another execution path.
- **Diagnostics:** detailed reports and experimental test windows currently use German. A logged API return does not by itself prove a successful spell cast.

This is an alpha release. The native two-button movement integration in 0.7.38 has passed in-client testing; other combinations of addons, clients and input settings may behave differently.

## Troubleshooting

| Command | Purpose |
| --- | --- |
| `/ec` | Open settings |
| `/ec probe` | Toggle the live mouse/input display |
| `/ec record on` | Start a new diagnostic recording |
| `/ec record off` | Stop recording and retain the report |
| `/ec report` | Open the diagnostic report |
| `/ec range` | Inspect available range information |
| `/ec keys` | Inspect F-key and target-marker bindings |
| `/ec stop` | Cancel EasyCast gestures and end its owned camera movement; release both mouse buttons |

For a reproducible problem, start a recording, reproduce it briefly, stop recording, then open the report. Include the addon version, client version and relevant addon names in an issue. **Review reports before sharing:** they may contain character names, unit identifiers and your configured bindings. Do not upload your entire SavedVariables or game account folders.

Experimental diagnostic tests are separate from normal casting and may temporarily pause it. Close their windows before testing regular play.

## License

See [LICENSE](LICENSE). You may use, copy, modify and share EasyCast while retaining the notice. Use with official Blizzard-operated World of Warcraft services is not permitted; OctoWoW use is welcome. This is an independent fan project, provided without warranty. Game artwork and fonts remain the property of their respective owners.
