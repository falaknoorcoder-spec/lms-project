import subprocess
from celery import shared_task
from .models import Lesson


@shared_task
def transcode_video_to_hls(lesson_id):
    lesson = Lesson.objects.get(id=lesson_id)
    input_path = lesson.video.url  # Path to the S3 or local file
    output_path = input_path.replace('.mp4', '_hls.m3u8')

    command = [
        'ffmpeg', '-i', input_path,
        '-profile:v', 'baseline', '-level', '3.0', '-s', '640x360',
        '-start_number', '0', '-hls_time', '10', '-hls_list_size', '0',
        '-f', 'hls', output_path
    ]

    subprocess.run(command)
    # Update lesson record with the HLS path if needed
    # lesson.hls_url = ...
    # lesson.save()
