# Changelog

All notable changes to this project are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-11

First public release.

### Added

**Reading**

- Multi-page ODEMIS OME-TIFF parsing; the wavelength axis is recovered from the
  `EmissionWavelength` entries of each `Channel` in the page-0 OME-XML, including
  non-uniform bin spacing
- Recognition of all four image kinds: composited preview, SEM survey, concurrent
  and the spectral stack
- Angle-resolved data detected and labelled with a channel index instead of an
  invented wavelength axis
- Fallback for simplified TIFFs that carry no `PageName` tag

**Analysis**

- Seven per-pixel mappings: intensity, peak wavelength, peak intensity, centroid,
  band ratio, full-band integral and R²
- Three FWHM methods: half-maximum crossings, Gaussian fit, Lorentzian fit
- Physical rejection of impossible fits: a width above half the spectral window or
  an R² below 0.4 is reported as invalid
- Multi-peak decomposition by separable least squares, peak count chosen by BIC,
  near-coincident peaks merged
- Hann smoothing, Savitzky-Golay and PCA denoising, with the raw trace kept
  alongside for comparison
- Varshni, Arrhenius, linear, quadratic and power-law trend fits
- Colour bars on every scalar map showing the live minimum and maximum

**Export**

- Full four-image ODEMIS OME-TIFF that the instrument software reopens directly
- Lightweight cropped cube containing only the spectral pages
- PNG, CSV, MAT and PDF figures

**Interface**

- Four panels: main map, point spectrum, ROI map, ROI spectrum, with independent
  selections
- Click-to-fit multi-peak mode that follows the selected pixel
- Line scan accepted on either map, path drawn on both
- Per-row progress with an estimate of the remaining time for the slow per-pixel
  fits, cancellable
- Dark theme, application icon across all seven icon sizes

**Distribution**

- `install.bat` one-click installer: detects Python 3.11+, creates a local
  virtual environment, installs the dependencies, adds a desktop shortcut
- `run.bat` and `uninstall.bat`
- Portable build for machines without Python, published as a release asset

### Verified

On a real 1027-page acquisition: 1024 bands across 283.04-714.67 nm, peak
wavelength 362.6-607.9 nm, worst half-maximum FWHM 63.06 nm, Gaussian 60.88 nm,
Lorentzian 107.52 nm. Exported OME-TIFF compared field by field against an
instrument file: page count, series layout, page names and pixel data identical.
