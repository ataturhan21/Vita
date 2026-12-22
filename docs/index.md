# Vita Toolbox: recorded run

This is the real output of 1 command, `./start.sh --check`. It starts the app, opens all 5 pages, tries 3 tools on made-up input, and stops the app.

| Tool | Input | Result |
| --- | --- | --- |
| Spelling correction | `I havv goood speling` | `I have good spelling` |
| Image editor, invert colours | Yellow, half transparent | Blue, still half transparent, saved as PNG |
| Video editor, speed 2 | A clip of 4.0 seconds | A clip of 2.0 seconds |

```text
Pages opened without an error: 5 of 5
Spelling: 'I havv goood speling' -> 'I have good spelling'
Image: colour (255, 200, 0, 128) inverted -> (0, 55, 255, 128), saved as PNG
Video: 4.0 seconds at speed 2 -> 2.0 seconds
OK: all pages open, and the 3 tools gave the expected result
OK: the app answered on http://localhost:8501
```

The progress lines of the video tool are left out here.

## Run it yourself

```bash
git clone https://github.com/ataturhan21/Vita.git
cd Vita
./start.sh
```

The app opens at `http://localhost:8501`. It needs [uv](https://docs.astral.sh/uv/getting-started/installation/) and an internet connection for the packages. There is no hosted copy of the app: it runs on your own computer.

[What is proven, and what is not](what-is-proven.md) · [Source code](https://github.com/ataturhan21/Vita)
