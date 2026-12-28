# sethkor.github.io

[![CI](https://github.com/sethkor/sethkor.github.io/actions/workflows/ci.yml/badge.svg)](https://github.com/sethkor/sethkor.github.io/actions/workflows/ci.yml)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/sethkor/sethkor.github.io/badge)](https://scorecard.dev/viewer/?uri=github.com/sethkor/sethkor.github.io)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)

The website for my open source tools: [labgate](https://github.com/sethkor/labgate),
[pvebakery](https://github.com/sethkor/pvebakery), [pvebreakglass](https://github.com/sethkor/pvebreakglass),
[s3kor](https://github.com/sethkor/s3kor) and a few more. It's served by GitHub Pages at <https://sethkor.github.io>.

## How it works

One plain HTML file, `index.html`, with its styles and a small script for the Copy buttons inside it. There's no build
step: GitHub Pages publishes `main` as it is, so a merge is live within a few minutes. Nothing on the page is loaded
from another site.

| File | What |
|---|---|
| `index.html` | The page |
| `labgate-page.svg` | labgate's icon, with its background in the page's colour |
| `s3kor-demo.gif` | A copy of s3kor's [output demo](https://github.com/sethkor/s3kor/blob/master/docs/output-demo.gif): copy it again when that one is re-recorded |
| `s3kor-demo-still.png` | One frame of it, for visitors who ask for less motion |
| `tests/check.py` | The check CI runs |

## Changing it

Open `index.html` in a browser to see it, and run the check, which needs only Python 3:

```sh
python3 tests/check.py
```

The commands and claims on the page come from each project's README. If one changes there, change it here too.

## AI assistance

AI tools have helped write this site. Every change is reviewed before it's merged.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Found a security problem? See [SECURITY.md](SECURITY.md).

## Sponsoring

If the tools are useful to you, you can [sponsor me on GitHub](https://github.com/sponsors/sethkor). Thank you.
Sponsoring buys no priority or support.
