# Chinese instrument tuning reference

Four modern orchestral instrument profiles with common open-string tunings, conservative two-octave reference spans and 14 string frequencies. Each JSON entry identifies the instrument variant and a background reference. Scientific pitch uses sounding pitch, C4 is middle C and MIDI note 69 is A4.

The HKCO columns transcribe the open-note endpoints of the Hong Kong Chinese Orchestra's orchestration chart. All four are sounding ranges. Zhongruan sounds an octave below the written treble staff; the pipa staff changes from bass to treble. An extreme upper note is supplied separately when transcribed. An empty extreme field means this dataset does not specify it. The chart groups xiaoruan and liuqin. [HKCO instrumentation and range table](https://www.hkco.org/uploads/docs/682542ced6d771.pdf)

The reference span picks a two-octave window above the lowest open string for testing tuner displays and transcriptions. An instrument's full playable range depends on construction, technique and fingering. Treat the upper endpoint as a fixture choice. The frequency formula uses twelve-tone equal temperament. Players may adjust tuning by ear in an ensemble.

```sh
python reference.py --a4 442
python reference.py --check
```

The committed CSV uses A4 = 440 Hz. Strings are numbered low to high for this file. The numbering convention may differ from an instrument teacher's convention. To check whether a tuner can actually detect the note, read [Chinese Instrument Guide’s tuner range comparison](https://chineseinstrumentguide.com/resources/practical-guides/chinese-orchestra-note-tuner-detection-reference-ranges.html). MIT licensed.

To interpret a stable tuner reading, run `python reference.py --measured-hz 442 --a4 440`. The output is A4 at about +7.85 cents. Set A4 to your ensemble's reference. The nearest note uses equal temperament and sounding pitch.
