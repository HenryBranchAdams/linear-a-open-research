# Source work and conditional checks

Read [the findings](FINDINGS.md) and [source ledger](SOURCES.json). The ledger records source URLs, exact inspected pages and PDF checksums for re-acquisition. It distinguishes examination of printed images, article text and inherited records. Copies of the same ancient object were not treated as independent. No published inscribed sign has been silently altered in the discovery snapshot.

Run the following in this directory using Python 3.9 or later. Each script writes its corresponding result JSON beside the script.

```sh
python check_kn.py
python check_spacing.py
python check_za.py
```

The Knossos protocol is a research note with a local digest. The checksum detects changes to the note and does not attest the time of freezing. The precalculation uses only the listed restricted C045 values. It neither reproduces Corazza's optimization nor establishes them as true. The observations entered for Zakros were developed retrospectively after seeing the readings and the profile.

## Optional inspection of source pixels

Acquire the files named G4.pdf, Stronk.pdf and Best.pdf at the URLs in SOURCES.json and verify the hashes. With PyMuPDF 1.26.6 installed, run the commands below from a temporary directory, supplying the actual script and PDF directories. The first reads the original scan. The second writes six page viewports there to inspect the coordinate picks.

```sh
python /path/to/extract_profile.py /path/to/Stronk.pdf --compare
python /path/to/inspect_za.py /path/to/pdf_directory
```

The Stronk profile on p. 85 was decoded at its source grid of 761 × 1085 pixels. Coordinates begin in the upper left, with x increasing rightward and y downward. The black cutaway is on the right. Its axis leans from about x = 387.5 at y = 224 to 384.5 at y = 446. The nominal height scale is 230 pixels from near the top of the rim to the bottom of the base. The traced open section uses rows 224 through 445 inclusive. The profile is assumed circular at each slice. Use of a horizontal cross-section neglects the approximately 0.8° lean of the axis. In each row, thresholding the right wall inside x = 410–469 gives the first dark pixel. Its inside edge is half a pixel toward the axis. Integrate the disks with each row one pixel thick. For the graphic sensitivity, cross three darkness thresholds (90, 128, 165), three total height spans (228, 230, 232), three upper and lower bounds (first row 224–226 and exclusive end 444–446) and three radius corrections (−1, 0, +1 pixel). This tests localization assumptions. No frequency is attached to any branch. The drawing lacks independent physical calibration. The left exterior could include applied decoration or handles. Its countermodel tests the danger of treating that side as if it supplied the same profile as the cutaway.

The ZA spacing coordinates use the smaller viewports photoZA, facZA and briceZA. Their counterparts ending in 2 display the following material, including the later stop near the upright of A. The endpoints were picked by hand, with two neighboring DI shafts as local slope guides. This is a descriptive test of the literal midpoint geometry. It cannot discriminate every possible punctuation habit.
