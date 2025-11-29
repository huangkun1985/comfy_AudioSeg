"""
ComfyUI Audio Segment Splitter
按整数秒起始点分割音频，支持小数秒片段长度（产生重叠片段）
"""
from .audio_segment_splitter import AudioSegmentSplitter

NODE_CLASS_MAPPINGS = {
    "AudioSegmentSplitter": AudioSegmentSplitter
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "AudioSegmentSplitter": "Audio Segment Splitter"
}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']
