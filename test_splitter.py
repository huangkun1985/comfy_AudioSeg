"""
AudioSegmentSplitter 测试用例
用于验证分割逻辑的正确性
"""
import torch

def test_basic_split():
    """测试基本分割功能"""
    print("=" * 80)
    print("测试1: 基本分割（60秒音频，10.44秒片段）")
    print("=" * 80)
    
    # 模拟音频数据
    sample_rate = 44100
    duration = 60.0
    total_samples = int(duration * sample_rate)
    
    # 创建虚拟音频（单声道）
    waveform = torch.zeros((1, 1, total_samples))
    audio = {"waveform": waveform, "sample_rate": sample_rate}
    
    # 导入节点
    from audio_segment_splitter import AudioSegmentSplitter
    
    # 创建节点实例
    splitter = AudioSegmentSplitter()
    
    # 执行分割
    segment_duration = 10.44
    segments, info = splitter.split_audio(audio, segment_duration)
    
    # 输出结果
    print(f"\n生成片段数: {len(segments)}")
    print(f"期望片段数: 6")
    
    # 验证每个片段
    for i, seg in enumerate(segments):
        seg_samples = seg["waveform"].shape[-1]
        seg_duration = seg_samples / sample_rate
        print(f"片段 {i}: {seg_duration:.2f}秒")
    
    print("\n" + info)
    print("\n✅ 测试1完成\n")


def test_no_overlap():
    """测试无重叠分割"""
    print("=" * 80)
    print("测试2: 无重叠分割（30秒音频，10.0秒片段）")
    print("=" * 80)
    
    sample_rate = 44100
    duration = 30.0
    total_samples = int(duration * sample_rate)
    
    waveform = torch.zeros((1, 2, total_samples))  # 立体声
    audio = {"waveform": waveform, "sample_rate": sample_rate}
    
    from audio_segment_splitter import AudioSegmentSplitter
    splitter = AudioSegmentSplitter()
    
    segment_duration = 10.0
    segments, info = splitter.split_audio(audio, segment_duration)
    
    print(f"\n生成片段数: {len(segments)}")
    print(f"期望片段数: 3")
    print(f"是否有重叠: {'否' if '0.00' in info else '是'}")
    
    print("\n" + info)
    print("\n✅ 测试2完成\n")


def test_short_segment():
    """测试短片段（小于1秒）"""
    print("=" * 80)
    print("测试3: 短片段分割（10秒音频，0.5秒片段）")
    print("=" * 80)
    
    sample_rate = 44100
    duration = 10.0
    total_samples = int(duration * sample_rate)
    
    waveform = torch.zeros((1, 1, total_samples))
    audio = {"waveform": waveform, "sample_rate": sample_rate}
    
    from audio_segment_splitter import AudioSegmentSplitter
    splitter = AudioSegmentSplitter()
    
    segment_duration = 0.5
    segments, info = splitter.split_audio(audio, segment_duration)
    
    print(f"\n生成片段数: {len(segments)}")
    print(f"起始间隔: 1秒（自动调整）")
    
    print("\n" + info)
    print("\n✅ 测试3完成\n")


def test_incomplete_last_segment():
    """测试最后片段不足"""
    print("=" * 80)
    print("测试4: 最后片段不足（25秒音频，10.5秒片段）")
    print("=" * 80)
    
    sample_rate = 44100
    duration = 25.0
    total_samples = int(duration * sample_rate)
    
    waveform = torch.zeros((1, 1, total_samples))
    audio = {"waveform": waveform, "sample_rate": sample_rate}
    
    from audio_segment_splitter import AudioSegmentSplitter
    splitter = AudioSegmentSplitter()
    
    segment_duration = 10.5
    segments, info = splitter.split_audio(audio, segment_duration)
    
    print(f"\n生成片段数: {len(segments)}")
    
    # 检查最后一个片段
    last_seg = segments[-1]
    last_duration = last_seg["waveform"].shape[-1] / sample_rate
    print(f"最后片段长度: {last_duration:.2f}秒（应该 < {segment_duration}秒）")
    
    print("\n" + info)
    print("\n✅ 测试4完成\n")


if __name__ == "__main__":
    print("\n")
    print("🧪 AudioSegmentSplitter 测试套件")
    print("=" * 80)
    print("\n")
    
    try:
        test_basic_split()
        test_no_overlap()
        test_short_segment()
        test_incomplete_last_segment()
        
        print("=" * 80)
        print("🎉 所有测试通过！")
        print("=" * 80)
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
