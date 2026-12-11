# AI Transcription Model


Code used to prepare and sort data, generate spectrograms, and train and evaluate
the transcription model is in this repository.

## Dataset

Our dataset can be seen [here](https://drive.google.com/drive/folders/105-sAFerRxdAvhmCPd_420MuU25ZKkxa?usp=drive_link).

The repository expects the generated files to use this layout:

```text
scores/                 MuseScore files (.mscz)
LiveMp3s/               Source audio files
spectrograms/           Generated .npy spectrogram files
ScoreAbc_ConcertC/      Generated ABC notation files
ScoreWav/               Generated WAV files
SnippetAbc_ConcertC/    ABC files generated from whole-score snippets
data/training-data.csv  Pairs of ABC and spectrogram files
```

## Requirements

- Python 3.14 (the repository virtual environments are currently configured for Python 3.14)
- Jupyter or JupyterLab
- MuseScore 4
- The following Python packages:
  - `tensorflow`
  - `numpy`
  - `pandas`
  - `librosa`
  - `music21`
  - `matplotlib`
  - `scikit-learn`
  - `abc_xml_converter`
  - `jupyter` and `ipykernel` (for notebook execution)

On macOS, MuseScore must be installed at
`/Applications/MuseScore 4.app/Contents/MacOS/mscore`. On Linux, make sure the
`musescore` executable is available on `PATH`.

## Setup

From the repository root, create a virtual environment and install the
dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install tensorflow numpy pandas librosa music21 matplotlib scikit-learn abc_xml_converter jupyter ipykernel
python -m ipykernel install --user --name ai-transcription-model --display-name "AI Transcription Model"
```

Python package availability can vary by operating system and Python version.
TensorFlow-compatible CPU or GPU builds should be selected for your system.

## Running the workflow

### 1. Generate ABC notation and WAV files from MuseScore data

Place `.mscz` files in `scores/`, then run:

```bash
python convert.py musicxml
```

To process one score directly:

```bash
python process_score.py <score-file>
```

For example:

```bash
python process_score.py scores/example.mscz
```

To convert a whole MuseScore score into a single snippet file, use:

```bash
python process_snippet.py <score-file>
```

### 2. Generate spectrograms

Place a WAV file in the repository root, then pass its filename to the
spectrogram script:

```bash
python spectrogram.py example.wav
```

The generated `.npy` file is written to `spectrograms/`.

To inspect a saved spectrogram, update the file path in `visualize_spec.py` and
run:

```bash
python visualize_spec.py
```

### 3. Create the training manifest

If the generated ABC and spectrogram filenames have matching index order, run:

```bash
python link.py
```

This writes `data/training-data.csv` with the ABC and NumPy file pairs.

### 4. Train and evaluate the model

The training notebook is in
[`Transcribe Model Training/Main.ipynb`](<Transcribe Model Training/Main.ipynb>).
Launch Jupyter from the repository root:

```bash
jupyter notebook "Transcribe Model Training/Main.ipynb"
```

Run the notebook cells in order. The notebook filters the dataset, trains a
CTC-based TensorFlow model, evaluates character accuracy and error rate, and
produces example predictions and confusion matrices.
