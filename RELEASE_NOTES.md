# 🎉 comfy_AudioSeg v1.0.0 - Initial Release

## What's New

**comfy_AudioSeg** is a ComfyUI custom node that intelligently splits audio at integer-second start points with decimal-duration segments, perfect for context-aware audio processing!

---

## ✨ Key Features

### 🎯 Core Functionality
- **Integer-Second Start Points**: Clean splits at 0s, 10s, 20s, 30s...
- **Decimal Segment Duration**: Support for precise durations like 10.44s, 20.28s
- **Intentional Overlap Design**: Preserves context between segments for better processing
- **Dual Output System**:
  - `segments`: Independent audio segment list
  - `segment_info`: Detailed timestamp info with ASCII visualization

### 📊 Visualization & Info
- ASCII timeline showing segment positions
- Detailed statistics (start/end times, durations, overlaps)
- Console logging for processing status
- Clear indication of final segment adjustments

### 🚀 Professional Quality
- Zero external dependencies (uses ComfyUI built-in libraries)
- Comprehensive documentation (README, QUICKSTART, tests)
- Example workflows included with screenshots
- Full test suite with 4 test scenarios

---

## 🎯 Use Cases

Perfect for:
- 🎤 **Speech Recognition**: Prevent sentence truncation
- 🎵 **Music Analysis**: Maintain musical context
- 🔊 **Audio Transcription**: Ensure sufficient context
- 🎬 **Video Post-Production**: Align audio segments
- 🧪 **ML/AI Research**: Consistent windowing

---

## 📦 Installation

### Via ComfyUI Manager (Recommended)
Search for "Audio Segment Splitter" or "comfy_AudioSeg" and install directly.

### Manual Installation
```bash
cd ComfyUI/custom_nodes
git clone https://github.com/huangkun1985/comfy_AudioSeg.git
# Restart ComfyUI
```

### Direct Download
Download this release and extract to `ComfyUI/custom_nodes/comfy_AudioSeg/`

---

## 📖 Quick Example

**Input**: 60-second audio with `segment_duration = 10.44s`

**Output**: 6 segments
- Segment 0: [0.00 - 10.44s]
- Segment 1: [10.00 - 20.44s] ← 0.44s overlap
- Segment 2: [20.00 - 30.44s] ← 0.44s overlap
- ...
- Segment 5: [50.00 - 60.00s] ← final segment (shorter)

---

## 📸 Screenshots

Check out the `workflow/` folder for:
- `AudioSeg_example.json` - Ready-to-use workflow
- `AudioSeg_example.png` - Workflow screenshot

---

## 🧪 What's Included

```
comfy_AudioSeg/
├── __init__.py                    # Node registration
├── audio_segment_splitter.py      # Core implementation
├── README.md                      # Full documentation
├── QUICKSTART.md                  # Quick start guide
├── CHANGELOG.md                   # Version history
├── LICENSE                        # MIT License
├── .gitignore                     # Git ignore rules
├── test_splitter.py               # Test suite
└── workflow/                      # Example workflows
    ├── AudioSeg_example.json
    └── AudioSeg_example.png
```

---

## 📊 Technical Highlights

- **Audio Format**: ComfyUI native `{"waveform": torch.Tensor, "sample_rate": int}`
- **Performance**: Optimized with PyTorch native operations
- **Compatibility**: Works with any sample rate, mono/stereo
- **Smart Handling**: Automatic edge case processing

---

## 🧪 Testing

Run the included test suite:
```bash
cd ComfyUI/custom_nodes/comfy_AudioSeg
python test_splitter.py
```

All tests passing ✅

---

## 📝 Documentation

- 📖 **README.md**: Complete usage guide
- 🚀 **QUICKSTART.md**: Get started in 5 minutes
- 📋 **CHANGELOG.md**: Version history
- 🧪 **test_splitter.py**: Test examples

---

## 🤝 Contributing

We welcome contributions! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- ComfyUI Team for the amazing framework
- Community for testing and feedback

---

## 📞 Support

- 🐛 **Issues**: Report bugs or request features
- 💬 **Discussions**: Ask questions or share ideas
- ⭐ **Star**: Show your support!

---

## 🚀 What's Next?

Planned features for future releases:
- Fade in/out options
- Custom overlap ratio parameter
- UI segment preview widget
- Batch processing mode

---

**Ready to try it?** Install now and start splitting audio intelligently! 🎵

---

## 📌 Release Assets

- **Source Code** (zip/tar.gz): Full repository
- **Installation**: See above for methods

---

**Version**: 1.0.0  
**Release Date**: 2025-11-29  
**Compatibility**: ComfyUI (latest), Python 3.8+

---

Made with ❤️ for the ComfyUI Community
