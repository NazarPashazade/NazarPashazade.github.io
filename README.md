# NazarPashazade.github.io

The public pages for Atropia Studio's games: privacy policies, terms and links. GitHub Pages serves this repo at
[nazarpashazade.github.io](https://nazarpashazade.github.io/).

## Pages

| Game         | Page                                                              | What it holds                                       |
| ------------ | ----------------------------------------------------------------- | --------------------------------------------------- |
| All          | [Atropia Studio links](links/index.html)                          | Google Play, social accounts, e-mail, privacy links |
| Oak Puzzle   | [Privacy policy](oak-puzzle-privacy/index.html)                   | the game's privacy policy, linked from the app      |
| Oak Puzzle   | [Delete your account](oak-puzzle-privacy/delete-account.html)     | how to delete the cloud profile and its data        |
| IRON WARRANT | [Privacy policy](iron-warrant-privacy/index.html)                 | the game's privacy policy                           |
| IRON WARRANT | [Terms of use](iron-warrant-terms/index.html)                     | the online terms                                    |
| IRON WARRANT | [Delete your online ID](iron-warrant-delete-online-id/index.html) | how to delete the online ID                         |
| IRON WARRANT | [Join a match](join/index.html)                                   | the target of shared match links; opens the game    |

## Other files

| File                          | Why it is there                                                      |
| ----------------------------- | -------------------------------------------------------------------- |
| `app-ads.txt`                 | the AdMob seller record. Google checks it at the site's root.        |
| `.well-known/assetlinks.json` | lets IRON WARRANT on Android open `join/` links. Never edit by hand. |
| `.nojekyll`                   | serves the files as they are, without Jekyll.                        |
| `links/logo.png`              | the studio logo on the links page.                                   |

## Changing a page

1. Edit the page's `index.html`. Each page is plain HTML with its styles inline.
2. Open it in a browser to check it.
3. Commit and push to `main`. GitHub Pages publishes it in a minute or two.

## Important

- **Never rename this repo or move a page.** Google Play and App Store Connect link to these URLs. A broken privacy link can get an app removed.
- **The repo name must stay** `<username>.github.io`. Any other name moves the site to a sub-folder.
- **Keep each privacy page in step with its game.** Change it with the game's own policy (`docs/privacy-policy.md` in Oak Puzzle).
- **Keep `app-ads.txt` at the root.** Without it, AdMob limits the ads.
- **This repo is public.** Never put keys, private notes or system files such as `.DS_Store` here.
