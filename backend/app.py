from flask import Flask, request, jsonify
from moviepy.editor import VideoFileClip, vfx

app = Flask(__name__)

@app.route('/apply_vfx', methods=['POST'])
def apply_vfx():
    data = request.json
    video_path = data.get('video_path')
    effect = data.get('effect', 'mirror_x')
    output_path = 'output_video.mp4'

    clip = VideoFileClip(video_path)

    if effect == 'mirror_x':
        clip = clip.fx(vfx.mirror_x)
    elif effect == 'blackwhite':
        clip = clip.fx(vfx.blackwhite)
    elif effect == 'fadein':
        clip = clip.fx(vfx.fadein, 2)
    elif effect == 'fadeout':
        clip = clip.fx(vfx.fadeout, 2)

    clip.write_videofile(output_path)
    return jsonify({"status": "success", "output": output_path})

if __name__ == '__main__':
    app.run(debug=True)
