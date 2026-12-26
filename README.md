# RecSystem

This team project explored video recommendations for viewers on the NeuroFlow platform. The central question was whether viewers with similar watch histories could help each other find videos they had missed.

## Try the offline demo

[demo.py](demo.py) uses only the Python 3 standard library. Its fictional catalog and viewing histories are built into the script. It reads no datasets and makes no network requests.

Run these commands from the repository root.

```sh
python3 demo.py sketch ink
python3 demo.py camera portrait
python3 -m unittest -v test_demo
```

For `sketch ink`, **Mixing colors** ranks first. Two similar viewers watched it, so their cosine similarities add up to a score of `1.524`. Each viewer contributes at most once per unseen title. Scores are sums of similarity weights and can exceed one.

The [five tests](test_demo.py) cover cosine similarity, empty or unrelated histories, repeated views, tie breaking and exclusion of watched titles. With no overlap, the demo returns no recommendations.

## Original research code

[samplerec.py](samplerec.py) uses pandas and scikit-learn to compare viewer records. It assumes rows are grouped by viewer and limits the analysis to the first 50 rows. The offline demo illustrates the similarity calculation with video IDs and adds a ranking step.

The historical scripts use the same filename for different data. [youtube_transcription.py](youtube_transcription.py) writes a video catalog to `final.csv`. The similarity script expects `final.csv` to contain viewing histories with a `patient_id` column, which the catalog lacks. The original records are excluded from this archive.
