# strings@iiserb

Website of the string theory group at IISER Bhopal: https://aiassitantforarnabrudra.github.io/strings-iiserb

Each tab is its own page:

| Tab | File |
| --- | --- |
| Home | `index.html` |
| Talks | `talks.html` |
| Research | `research.html` |
| People | `people.html` |
| Past events | `events.html` |
| Join us | `join.html` |

`style.css` holds the shared styles.

## Editing

The pages are generated from `tools/build.py`, which holds the shared header, tabs and footer and every page's content. Edit it, then run:

```
python3 tools/build.py .
```

and commit the regenerated `.html` files. GitHub Pages serves `main` / root, so the site updates about a minute after a push.

The calendars are embedded from Google Calendar, so they update themselves without any change to the site.
