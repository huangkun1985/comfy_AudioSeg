# Changelog

All notable changes to comfy_AudioSeg will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-11-29

### 🎉 Initial Release

#### Added
- **AudioSegmentSplitter Node**: Core audio segmentation functionality
  - Split audio at integer-second start points (0s, 10s, 20s...)
  - Support decimal segment duration (e.g., 10.44s, 20.28s)
  - Intentional overlap design for context-aware processing
  - Automatic handling of incomplete final segments

- **Dual Output System**:
  - `segments`: Independent audio segment list (AUDIO type)
  - `segment_info`: Detailed timestamp information and visualization (STRING type)

- **Visualization Features**:
  - ASCII timeline visualization
  - Detailed segment statistics (start time, end time, duration)
  - Overlap information display
  - Console logging for processing status

- **Documentation**:
  - Comprehensive README.md with usage examples
  - QUICKSTART.md for quick setup guide
  - Test suite with 4 test scenarios

- **Example Workflows**:
  - workflow/AudioSeg_example.json - ComfyUI workflow example
  - workflow/AudioSeg_example.png - Workflow screenshot

#### Technical Details
- Compatible with ComfyUI audio format: `{"waveform": torch.Tensor, "sample_rate": int}`
- Support for any sample rate
- Tensor shape: `(batch, channels, samples)`
- Zero external dependencies (uses ComfyUI built-in libraries)

#### Use Cases
- 🎤 Speech recognition preprocessing
- 🎵 Music analysis with context
- 🔊 Audio transcription
- 🎬 Video dubbing alignment

---

## [Unreleased]

### Planned Features
- [ ] Fade in/out option for segment boundaries
- [ ] Multiple output formats (batch vs. list)
- [ ] Custom overlap ratio parameter
- [ ] Segment preview widget in UI
- [ ] Multi-audio simultaneous splitting

---

## Release Notes

### v1.0.0 - Initial Public Release
This is the first stable release of comfy_AudioSeg, ready for production use.

**What's New:**
- Complete audio segmentation with overlap support
- Rich visualization and timing information
- Professional documentation
- Example workflows included

**Installation:**
```bash
cd ComfyUI/custom_nodes
git clone https://github.com/huangkun1985/comfy_AudioSeg.git
# Restart ComfyUI
```

**Requirements:**
- ComfyUI (latest version recommended)
- Python 3.8+
- PyTorch (included with ComfyUI)

---

## Contributing

We welcome contributions! Please see CONTRIBUTING.md for guidelines.

## License

MIT License - see LICENSE file for details.

---

**Links:**
- GitHub: https://github.com/huangkun1985/comfy_AudioSeg
- Issues: https://github.com/huangkun1985/comfy_AudioSeg/issues
- Discussions: https://github.com/huangkun1985/comfy_AudioSeg/discussions
