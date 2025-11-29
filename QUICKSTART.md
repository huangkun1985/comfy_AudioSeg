#  快速开始指南

## 1. 重启 ComfyUI

安装完成后，重启 ComfyUI 使新节点生效。

## 2. 查找节点

在 ComfyUI 界面中：
- 右键点击空白处
- 搜索 **Audio Segment Splitter**
- 在 **audio** 分类下找到该节点

## 3. 连接节点

`
LoadAudio  AudioSegmentSplitter  PreviewAudio/SaveAudio
`

## 4. 设置参数

- **segment_duration**: 设置片段长度（例如：10.44）
- 起始点将自动在整数秒位置（0s, 10s, 20s...）

## 5. 查看结果

- **segments**: 输出的音频片段列表
- **segment_info**: 包含详细的分割信息和可视化预览

## 6. 运行测试（可选）

`powershell
cd f:\ComfyUI_windows_portable_nvidia_cu128\ComfyUI\custom_nodes\comfy_AudioSeg
python test_splitter.py
`

## 示例参数

| 场景 | segment_duration | 效果 |
|------|------------------|------|
| 10秒重叠片段 | 10.44 | 0.44秒重叠 |
| 无重叠 | 10.0 | 精确分割 |
| 短片段 | 5.5 | 0.5秒重叠 |

##  提示

- 重叠部分适合需要上下文的处理（语音识别、音乐分析）
- 查看 segment_info 输出可了解详细分割信息
- 支持任意采样率的音频

---

**安装位置**: ComfyUI/custom_nodes/comfy_AudioSeg/  
**详细文档**: 查看 README.md
