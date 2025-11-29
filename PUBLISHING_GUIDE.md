# 📦 Publishing Guide - comfy_AudioSeg

Complete guide for publishing to GitHub and ComfyUI Manager.

---

## 📋 Pre-Publishing Checklist

### ✅ Files Included

Your project now contains:

```
comfy_AudioSeg/
├── __init__.py                    ✅ Node registration
├── audio_segment_splitter.py      ✅ Core implementation
├── README.md                      ✅ Full documentation (GitHub optimized)
├── QUICKSTART.md                  ✅ Quick start guide
├── CHANGELOG.md                   ✅ Version history
├── LICENSE                        ✅ MIT License
├── .gitignore                     ✅ Git ignore rules
├── pyproject.toml                 ✅ Project metadata
├── RELEASE_NOTES.md               ✅ GitHub release template
├── PUBLISHING_GUIDE.md            ✅ This file
├── test_splitter.py               ✅ Test suite
└── workflow/                      ✅ Example workflows
    ├── AudioSeg_example.json      ✅ Workflow file
    └── AudioSeg_example.png       ✅ Screenshot
```

---

## 🚀 Step 1: Publish to GitHub

### 1.1 Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `comfy_AudioSeg`
3. Description: "ComfyUI custom node for intelligent audio segmentation with overlap support"
4. Visibility: **Public** (required for ComfyUI Manager)
5. **DO NOT** initialize with README, .gitignore, or license (we already have them)
6. Click **Create repository**

### 1.2 Update Repository URLs

Before pushing, update all `huangkun1985` placeholders in:
- `README.md`
- `CHANGELOG.md`
- `RELEASE_NOTES.md`
- `pyproject.toml`

**Find and Replace**:
```
huangkun1985 → your_actual_github_username
```

### 1.3 Initialize Git and Push

Open terminal in the project directory:

```bash
cd f:\ComfyUI_windows_portable_nvidia_cu128\ComfyUI\custom_nodes\comfy_AudioSeg

# Initialize git
git init

# Add all files
git add .

# Commit
git commit -m "Initial release v1.0.0"

# Add remote (replace huangkun1985)
git remote add origin https://github.com/huangkun1985/comfy_AudioSeg.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### 1.4 Create GitHub Release

1. Go to your repository on GitHub
2. Click **Releases** → **Create a new release**
3. Click **Choose a tag** → Type `v1.0.0` → Click **Create new tag**
4. Release title: `v1.0.0 - Initial Release`
5. Copy content from `RELEASE_NOTES.md` into the description
6. Attach assets (optional):
   - Upload `workflow/AudioSeg_example.json`
   - Upload `workflow/AudioSeg_example.png`
7. Click **Publish release**

---

## 🎯 Step 2: Add to ComfyUI Manager

### 2.1 Create custom-node-list Entry

Fork the ComfyUI Manager repository:
https://github.com/ltdrdata/ComfyUI-Manager

Add your node to `custom-node-list.json`:

```json
{
    "author": "Your Name",
    "title": "ComfyUI Audio Segment Splitter",
    "reference": "https://github.com/huangkun1985/comfy_AudioSeg",
    "files": [
        "https://github.com/huangkun1985/comfy_AudioSeg"
    ],
    "install_type": "git-clone",
    "description": "Intelligent audio segmentation with overlap support. Split audio at integer-second start points with decimal-duration segments, perfect for speech recognition, music analysis, and audio transcription.",
    "nodename_pattern": "AudioSegmentSplitter",
    "tags": ["audio", "segmentation", "processing", "audio-processing"],
    "category": "audio"
}
```

### 2.2 Submit Pull Request

1. Commit your changes to the forked repository
2. Create Pull Request to ltdrdata/ComfyUI-Manager
3. Title: "Add ComfyUI Audio Segment Splitter (comfy_AudioSeg)"
4. Description:
   ```
   Adding comfy_AudioSeg - an audio segmentation node with overlap support.
   
   Features:
   - Integer-second start points
   - Decimal segment duration
   - Overlap support for context-aware processing
   - Visual timeline preview
   - Zero external dependencies
   
   Repository: https://github.com/huangkun1985/comfy_AudioSeg
   License: MIT
   ```

5. Wait for review and approval

---

## 📢 Step 3: Promote Your Node

### 3.1 ComfyUI Community

Post in:
- ComfyUI Discord: #showcase or #custom-nodes
- ComfyUI Reddit: r/comfyui
- Share your workflow examples

### 3.2 Social Media

Tweet/Post template:
```
🎵 New ComfyUI Node: Audio Segment Splitter

Split audio intelligently with overlap support!
✅ Integer-second start points
✅ Decimal segment duration
✅ Visual timeline preview
✅ Perfect for speech/music processing

GitHub: https://github.com/huangkun1985/comfy_AudioSeg
#ComfyUI #AudioProcessing #OpenSource
```

---

## 🔄 Step 4: Maintain Your Node

### For Future Updates

1. **Update version** in:
   - `pyproject.toml`
   - `CHANGELOG.md` (add new entry)
   - `README.md` (bottom version number)

2. **Commit and tag**:
   ```bash
   git add .
   git commit -m "Release v1.1.0: Add new features"
   git tag v1.1.0
   git push origin main --tags
   ```

3. **Create GitHub Release** for the new tag

4. **Update ComfyUI Manager** (if needed for breaking changes)

---

## 🐛 Support & Issues

### Responding to Issues

- Be responsive to user issues on GitHub
- Label issues appropriately (bug, enhancement, question)
- Close issues when resolved
- Thank contributors!

### Common First Issues

1. **Installation problems**: Point to QUICKSTART.md
2. **Feature requests**: Consider adding to CHANGELOG.md [Unreleased]
3. **Bug reports**: Ask for reproduction steps

---

## 📊 Tracking Success

### GitHub Insights

Monitor:
- ⭐ Stars: Indicates popularity
- 👁️ Watchers: Active users
- 🍴 Forks: Developer interest
- 📈 Traffic: Page views

### ComfyUI Manager Stats

After acceptance:
- Downloads via Manager
- User feedback in Discord/Reddit

---

## ✅ Final Checklist

Before publishing:

- [ ] All `huangkun1985` placeholders replaced
- [ ] All `your.email@example.com` updated
- [ ] Tests passing (`python test_splitter.py`)
- [ ] README reviewed and formatted
- [ ] CHANGELOG.md accurate
- [ ] LICENSE file correct
- [ ] Workflow examples tested in ComfyUI
- [ ] Git repository clean (no temp files)

---

## 🎉 You're Ready!

Your project is **publication-ready**! Follow the steps above to share your node with the ComfyUI community.

### Quick Launch Sequence

```bash
# 1. Update huangkun1985 in all files
# 2. Initialize and push to GitHub
git init && git add . && git commit -m "Initial release v1.0.0"
git remote add origin https://github.com/huangkun1985/comfy_AudioSeg.git
git push -u origin main

# 3. Create release on GitHub
# 4. Submit to ComfyUI Manager
# 5. Promote in community
```

---

## 📞 Questions?

- GitHub Issues: Report problems
- Discord: Ask in #help or #custom-nodes
- Reddit: r/comfyui

---

**Good luck with your release! 🚀**

Made with ❤️ using best-auto-work framework
