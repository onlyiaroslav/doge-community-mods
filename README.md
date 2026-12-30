# Community mods for Doge Client under GPL and LGPL

Mods made by others, kept apart from [Doge Client](https://github.com/onlyiaroslav/doge-client) because of their licences.
They are not part of Doge Client and we did not make them. Each one stays under its own licence.

Every package here holds **data only**: structures, recipes, models, textures. There is no compiled code, so the package is
its own source. A `.smod` is a ZIP file: open it to read or change it. Doge Client reads it as it is when a player installs it.

| Mod | Version | By | Licence | Package | Where it comes from |
|---|---|---|---|---|---|
| [YUNG's Better Desert Temples](https://github.com/AdLf0208/yungs_better_desert_temples) | 0.2.4 | AdLf0208 | LGPL-3.0-only | [package](packages/betterdeserttemples-0.2.4.smod) | [original](https://github.com/horizon-rust/horizon-mods/releases/download/betterdeserttemples-0.2.4/betterdeserttemples.hmod) |
| [YUNG's Better End Island](https://github.com/AdLf0208/yungs_better_end_island) | 0.2.2 | YUNGNICKYOUNG, Acarii, AdLf0208 | LGPL-3.0-only | [package](packages/betterendisland-0.2.2.smod) | [original](https://github.com/horizon-rust/horizon-mods/releases/download/betterendisland-0.2.2/betterendisland.hmod) |
| [YUNG's Better Jungle Temples](https://github.com/AdLf0208/yungs_better_jungle_temples) | 0.2.0 | AdLf0208 | LGPL-3.0-only | [package](packages/betterjungletemples-0.2.0.smod) | [original](https://github.com/horizon-rust/horizon-mods/releases/download/betterjungletemples-0.2.0/betterjungletemples.hmod) |
| [YUNG's Better Ocean Monuments](https://github.com/AdLf0208/yungs_better_ocean_monuments) | 0.2.2 | AdLf0208 | LGPL-3.0-only | [package](packages/betteroceanmonuments-0.2.2.smod) | [original](https://github.com/horizon-rust/horizon-mods/releases/download/betteroceanmonuments-0.2.2/betteroceanmonuments.hmod) |
| [YUNG's Better Strongholds](https://github.com/AdLf0208/betterstrongholds) | 0.2.5 | YUNGNICKYOUNG, Acarii, AdLf0208 | LGPL-3.0-only | [package](packages/betterstrongholds-0.2.5.smod) | [original](https://github.com/horizon-rust/horizon-mods/releases/download/betterstrongholds-0.2.5/betterstrongholds.hmod) |
| [YUNG's Better Witch Huts](https://github.com/AdLf0208/yungs_better_witch_huts) | 0.2.0 | YUNGNICKYOUNG, Acarii, AdLf0208 | LGPL-3.0-only | [package](packages/betterwitchhuts-0.2.0.smod) | [original](https://github.com/horizon-rust/horizon-mods/releases/download/betterwitchhuts-0.2.0/betterwitchhuts.hmod) |
| [Crystalix](https://github.com/AdLf0208/crystalix) | 0.2.3 | Satherov, AdLf0208 | LGPL-3.0-or-later | [package](packages/crystalix-0.2.3.smod) | [original](https://github.com/horizon-rust/horizon-mods/releases/download/crystalix-0.2.3/crystalix.hmod) |
| [Kotost Gems](https://github.com/Leks2000/kotost-skilltree) | 0.2.0 | Kotost Games | GPL-3.0-or-later | [package](packages/kotost_gems-0.2.0.smod) | [original](https://github.com/horizon-rust/horizon-mods/releases/download/kotost_gems-0.2.0/kotost_gems-0.2.0.hmod) |
| [MoStructures](https://github.com/AdLf0208/mostructures) | 0.1.1 | AdLf0208 | LGPL-3.0-only | [package](packages/mostructures-0.1.1.smod) | [original](https://github.com/horizon-rust/horizon-mods/releases/download/mostructures-0.1.1/mostructures.hmod) |
| [MVS - Moog's Voyager Structures](https://github.com/AdLf0208/mvs) | 0.1.0 | FinnDog, AdLf0208 | LGPL-3.0-only | [package](packages/mvs-0.1.0.smod) | [original](https://github.com/horizon-rust/horizon-mods/releases/download/mvs-0.1.0/mvs-0.1.0.hmod) |
| [Nether's Delight Refabricated](https://github.com/lavoide/horizon-ports/tree/main/nethersdelight) | 4.1.1-horizon.3 | lavoide, RaymondBlaze, Umpaz, SoyTutta, Sammy | LGPL-2.1-only | [package](packages/nethersdelight-4.1.1-horizon.3.smod) | [original](https://github.com/horizon-rust/horizon-mods/releases/download/nethersdelight-4.1.1-horizon.3/nethersdelight.hmod) |
| [Repurposed Structures](https://github.com/AdLf0208/repurposed_structures) | 0.1.11 | AdLf0208 | LGPL-3.0-only | [package](packages/repurposed_structures-0.1.11.smod) | [original](https://github.com/horizon-rust/horizon-mods/releases/download/repurposed_structures-0.1.11/repurposed_structures.hmod) |

## Adding a mod

Put its file (`.smod`, or a `.hmod` made for Horizon) in [packages](packages). A few minutes later it is in Doge Client's
catalog, without a new version of the app. If the file doesn't say where it comes from, add `about/<id>.json` with
`{"source": "https://..."}`. What can't be passed on is left out, and the *Catalog* run on the Actions page says why.

Only content mods work this way. Mods with native code need a library made for each version, so they arrive with the app.

## What we changed

The files come from [Horizon's mod index](https://github.com/horizon-rust/horizon-mods). On 30 December 2026 we changed names in
them so that Doge Client can read them. The mods' own content is as their authors made it:

- `horizon-mod.toml` becomes `sunrise-mod.toml`, and `side = "server"` in it becomes `side = "both"`
- `data/<mod>/horizon/` becomes `data/<mod>/sunrise/`, and `horizon:name` becomes `sunrise:name` in `.json` and `.toml` files
- a `ported_from` table becomes a line of credits
- an item without a model definition gets one that names its model

## Licences

The full texts are in [licenses](licenses): [GPL 3.0](licenses/GPL-3.0.txt), [LGPL 3.0](licenses/LGPL-3.0.txt),
[LGPL 2.1](licenses/LGPL-2.1.txt). The table says which one each mod uses. The notices inside each package stay as their
authors wrote them.

Are you an author and something here is wrong, or do you want your mod removed? Open an issue, or write to us on
[Discord](https://discord.gg/Zc86ftzMrz).

Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft.
