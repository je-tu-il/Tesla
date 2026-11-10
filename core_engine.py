# -*- coding: utf-8 -*-
"""Tesla Video Streamer Engine - HLS & Dash Manifest Router"""
def generate_hls_stream_profile(video_bitrate_kbps=3500, audio_bitrate_kbps=192, resolution="1080p"):
    segment_duration_sec = 4
    bandwidth = (video_bitrate_kbps + audio_bitrate_kbps) * 1000
    return {
        "resolution": resolution,
        "bandwidth_bps": bandwidth,
        "segment_duration_sec": segment_duration_sec,
        "mime_type": "application/x-mpegURL",
        "ffmpeg_cmd": f"-vf scale=-2:1080 -b:v {video_bitrate_kbps}k -b:a {audio_bitrate_kbps}k -hls_time {segment_duration_sec} -hls_list_size 5"
    }
