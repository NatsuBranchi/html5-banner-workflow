# HTML5 Banner Workflow

One advert has to work as a tall column, a wide strip and a small box. Shrinking the same picture makes it unreadable, so I recompose it for each size and check the files before they are delivered.

![The same soda pour in three banners: 300 by 600, 728 by 90 and 300 by 250](media/three-sizes.jpg)

**[Open the live banners](https://natsubranchi.github.io/html5-banner-workflow/demo/)**. They are working HTML files, not a video. ZESTA is an invented soda.

## Why it is useful

A marketing team gets one recognisable campaign in every ad space, with the known problems caught before anyone uploads a file.

- **The product tells the story.** The can pours in all three sizes, even with the words covered.
- **Each size has its own framing and text layout.** Nothing is stretched.
- **The button arrives early.** On another campaign, ORDITO, my first version passed every check while its button appeared only after 3.0 seconds. The corrected version shows it at 1.4. Since then, no banner passes if the button takes longer than 2.

## Check it yourself

Python 3, nothing to install:

```sh
python demo/check.py
```

Six checks on each size: declared dimensions, weight, no outside files, one click area, button timing and a still version for people who turn animations off.

These are my own checks. Approval by an ad platform is a separate step, and these banners have not been submitted to one.

## How it was made

I set the idea, the framing of each size and the rules for the checks, and built it with Claude Code. The scene was made in Blender on my own computer.

Code: [MIT](LICENSE). Pictures and the ZESTA design: all rights reserved. Fonts: Anton and Manrope, SIL Open Font License, with their licences in `demo/fonts`.
