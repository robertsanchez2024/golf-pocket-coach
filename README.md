# Golf Pocket Coach

I picked up golf not too long ago and quickly realized how hard it is to know if you're even standing correctly before you swing. Lessons are expensive and you can't always have someone watching your form. So I decided to build something that could do that for me.

Golf Pocket Coach uses pose estimation to analyze your body position from a video and tell you if your setup is correct — things like whether your knees are bent enough, if your hips are hinged properly, and if your shoulders are tilted the right way. The goal is to give beginners like me real feedback without needing a coach standing next to them.

## How it works

You record yourself setting up to hit a ball, run it through the program, and it pulls out your setup frame and runs it through a pose detection model. It maps 33 points on your body and uses the coordinates to calculate joint angles, then compares them against ranges used by PGA Tour pros.

Right now it checks three things at address:

- **Knee flex** — should be 15-25 degrees. Too straight and you lose stability, too bent and you restrict your hip turn
- **Spine tilt** — your trail shoulder should sit slightly lower than your lead shoulder (3-10 degrees). This is a natural result of gripping down the club
- **Hip hinge** — how much you're bending forward from the hips (30-45 degrees). This is best measured from a down-the-line camera angle

## Tech stack

- **OpenCV** — reads the video and handles image processing
- **MediaPipe** — Google's pose estimation model, detects the 33 body landmarks
- **NumPy** — does the angle math (dot products, arctan2, etc.)

## Project structure

```
videoanalysis.py      — video input, frame extraction, skeleton overlay
pose_landmarks.py     — landmark mapping, joint angle math, stance checks
```

## What's next

- Full swing analysis, not just the setup frame
- Swing-specific checks (hip rotation, arm plane, follow through)
- Eventually a simple UI so you don't have to run it from the terminal

## Setup

```bash
pip install -r requirements.txt
python videoanalysis.py
```

Drop a video named `swing.mp4` in the project folder and run it. Output images will be saved locally.
