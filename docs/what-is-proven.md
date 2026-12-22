# What is proven

Each claim this project makes, with its proof. The tests are in [`tests/`](https://github.com/ataturhan21/Vita/tree/main/tests), and [GitHub Actions](https://github.com/ataturhan21/Vita/actions/workflows/regression.yml) runs them. "Start check" is `./start.sh --check`, whose output is on the [demo page](index.md).

| Claim | Proof | State |
| --- | --- | --- |
| A fresh clone runs with 1 command | Start check; the `start` job in GitHub Actions repeats it | proven |
| All 5 pages open without an error | Start check | proven |
| Spelling correction fixes a misspelled sentence | Start check: 3 wrong words in 1 sentence, all corrected | proven |
| The video editor changes the speed and returns an MP4 | Start check: 4.0 seconds become 2.0 seconds | proven |
| Inverting colours keeps transparency | Start check; `test_image_ops.py`: `test_rgba_inversion_preserves_alpha` | proven |
| The edited image is a real PNG | `test_image_ops.py`: `test_export_is_a_real_png`, `test_cmyk_export_is_converted_to_rgb` | proven |
| Unusual image types are converted before editing | `test_image_editing.py`: `test_modes_rejected_by_enhancers_are_converted` | proven |
| Background removal cleans its temporary files, also after a failure | `test_image_ops.py`: `test_background_removal_uses_unique_cleaned_directories`, `test_failed_service_cleans_workspace`, with a fake client | proven |
| Only YouTube watch and shorts links are accepted | `test_youtube_downloader.py`: `test_watch_and_shorts_links_are_accepted`, `test_other_links_are_rejected` | proven |

## Not proven yet

| Claim | What is missing | State |
| --- | --- | --- |
| The YouTube page downloads a video today | A recorded download. It depends on YouTube and on pytube 15.0.0 | not proven |
| Background removal gives a good picture | A run with a real remove.bg key | not proven |
| The other image sliders and filters give the right picture | A test per slider and filter; they call Pillow functions | not proven |
| Spelling correction is right for most text | A measurement on a public list of misspelled sentences | not proven |
| Videos with sound, and MOV or AVI files | The start check uses 1 silent MP4 clip | not proven |
| The Poetry install works with current package releases | `./start.sh` uses its own pinned packages, not `poetry.lock` | not proven |
