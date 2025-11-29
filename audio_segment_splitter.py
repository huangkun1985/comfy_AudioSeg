"""
AudioSegmentSplitter - ComfyUI音频分割节点
功能：按整数秒起始点分割音频，支持小数秒片段长度
特点：故意产生重叠片段,用于需要上下文的音频处理场景
"""
import torch
import math
import logging

class AudioSegmentSplitter:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "audio": ("AUDIO", {}),
                "segment_duration": ("FLOAT", {
                    "default": 10.0,
                    "min": 0.1,
                    "max": 3600.0,
                    "step": 0.01,
                    "tooltip": "每个片段的长度（秒），支持小数。起始位置将在整数秒，可能产生重叠"
                }),
            }
        }
    
    RETURN_TYPES = ("AUDIO", "STRING")
    RETURN_NAMES = ("segments", "segment_info")
    OUTPUT_IS_LIST = (True, False)
    FUNCTION = "split_audio"
    CATEGORY = "audio"
    DESCRIPTION = "将音频按整数秒起始点分割为固定长度片段（支持重叠）"
    
    def split_audio(self, audio, segment_duration):
        """
        核心分割函数
        
        Args:
            audio: 音频字典 {"waveform": Tensor, "sample_rate": int}
            segment_duration: 片段长度（秒），支持小数
            
        Returns:
            segments: 音频片段列表
            segment_info: 分割信息文本（用于可视化预览）
        """
        # 提取音频数据
        waveform = audio["waveform"]  # shape: (batch, channels, samples)
        sample_rate = audio["sample_rate"]
        
        # 获取音频总长度
        total_samples = waveform.shape[-1]
        total_duration = total_samples / sample_rate
        
        # 计算分割参数
        segment_duration_samples = int(segment_duration * sample_rate)
        split_interval_seconds = int(segment_duration)  # 向下取整，得到整数秒间隔
        
        # 如果interval为0（小于1秒的segment_duration），设为1
        if split_interval_seconds == 0:
            split_interval_seconds = 1
        
        segments = []
        segment_timestamps = []
        start_second = 0
        segment_index = 0
        
        # 循环分割
        while start_second * sample_rate < total_samples:
            start_sample = int(start_second * sample_rate)
            end_sample = min(start_sample + segment_duration_samples, total_samples)
            
            # 计算实际时长
            actual_duration = (end_sample - start_sample) / sample_rate
            
            # 提取片段
            segment_waveform = waveform[..., start_sample:end_sample]
            
            segments.append({
                "waveform": segment_waveform,
                "sample_rate": sample_rate
            })
            
            # 记录时间信息
            start_time = start_sample / sample_rate
            end_time = end_sample / sample_rate
            segment_timestamps.append({
                "index": segment_index,
                "start": start_time,
                "end": end_time,
                "duration": actual_duration
            })
            
            segment_index += 1
            
            # 下一个起始点（整数秒）
            start_second += split_interval_seconds
            
            # 如果已经到达或超过音频末尾，退出
            if end_sample >= total_samples:
                break
        
        # 生成可视化信息
        info_text = self._generate_visualization(
            total_duration, 
            segment_duration, 
            split_interval_seconds,
            segment_timestamps
        )
        
        # 输出日志
        logging.info(f"AudioSegmentSplitter: 分割完成")
        logging.info(f"  总时长: {total_duration:.2f}秒")
        logging.info(f"  片段长度: {segment_duration:.2f}秒")
        logging.info(f"  起始间隔: {split_interval_seconds}秒")
        logging.info(f"  生成片段数: {len(segments)}")
        if segment_duration > split_interval_seconds:
            overlap = segment_duration - split_interval_seconds
            logging.info(f"  片段重叠: {overlap:.2f}秒")
        
        return (segments, info_text)
    
    def _generate_visualization(self, total_duration, segment_duration, split_interval, timestamps):
        """生成分割预览的可视化文本"""
        lines = []
        lines.append("=" * 80)
        lines.append("音频分割预览".center(80))
        lines.append("=" * 80)
        lines.append(f"总时长: {total_duration:.2f} 秒")
        lines.append(f"片段长度: {segment_duration:.2f} 秒")
        lines.append(f"起始间隔: {split_interval} 秒 (整数)")
        
        if segment_duration > split_interval:
            overlap = segment_duration - split_interval
            lines.append(f"片段重叠: {overlap:.2f} 秒")
        else:
            lines.append("片段重叠: 无")
        
        lines.append(f"生成片段数: {len(timestamps)}")
        lines.append("-" * 80)
        lines.append("")
        lines.append("片段详情:")
        lines.append("")
        
        # 表头
        lines.append(f"{'序号':<6} {'起始时间':<12} {'结束时间':<12} {'时长':<10} {'说明':<30}")
        lines.append("-" * 80)
        
        # 每个片段的详细信息
        for ts in timestamps:
            idx = ts["index"]
            start = ts["start"]
            end = ts["end"]
            duration = ts["duration"]
            
            note = ""
            if idx == len(timestamps) - 1 and duration < segment_duration:
                note = "(最后片段，不足设定长度)"
            elif segment_duration > split_interval and idx > 0:
                overlap = segment_duration - split_interval
                note = f"(与前一片段重叠{overlap:.2f}秒)"
            
            lines.append(
                f"{idx:<6} {start:<12.2f} {end:<12.2f} {duration:<10.2f} {note:<30}"
            )
        
        lines.append("=" * 80)
        
        # 时间轴可视化
        lines.append("")
        lines.append("时间轴可视化:")
        lines.append(self._generate_timeline(total_duration, timestamps, segment_duration))
        lines.append("=" * 80)
        
        return "\n".join(lines)
    
    def _generate_timeline(self, total_duration, timestamps, segment_duration):
        """生成ASCII时间轴"""
        timeline_width = 70
        lines = []
        
        # 时间刻度
        scale_line = ""
        tick_line = ""
        for i in range(11):
            time_point = (total_duration / 10) * i
            scale_line += f"{time_point:>6.1f}" + " " * (timeline_width // 10 - 6)
        lines.append("时间: " + scale_line[:timeline_width])
        
        # 刻度线
        tick_line = "      " + "|".join(["-" * (timeline_width // 10 - 1) for _ in range(10)]) + "|"
        lines.append("      " + tick_line[:timeline_width])
        
        # 每个片段的可视化
        for ts in timestamps:
            idx = ts["index"]
            start = ts["start"]
            end = ts["end"]
            
            start_pos = int((start / total_duration) * timeline_width)
            end_pos = int((end / total_duration) * timeline_width)
            
            seg_line = " " * timeline_width
            seg_line_list = list(seg_line)
            
            for pos in range(start_pos, min(end_pos + 1, timeline_width)):
                if pos == start_pos:
                    seg_line_list[pos] = "["
                elif pos == end_pos:
                    seg_line_list[pos] = "]"
                else:
                    seg_line_list[pos] = "="
            
            seg_line = "".join(seg_line_list)
            lines.append(f"  #{idx:>2}: {seg_line[:timeline_width]}")
        
        return "\n".join(lines)
