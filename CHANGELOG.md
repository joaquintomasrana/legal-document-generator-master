# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-07-23

### Added
- Graphical desktop application (Tkinter) to fill Word templates.
- Automatic detection of `{{ placeholder }}` fields in document paragraphs.
- Document generation via `docxtpl`, preserving the original formatting.
- Confirmation dialog showing a summary of the values before saving.
- Output files saved next to the template with the `_filled` suffix.
- Automated test suite (`pytest`) covering the placeholder logic.
- Project documentation: README, license, changelog, and packaging metadata.
