# Webcam exercise counter

Run the desktop demo to count curls, push-ups or squats using MediaPipe pose landmarks. Use a clear side view for squats. Keep your hip, knee and ankle in frame.

```mermaid
flowchart LR
  A[Webcam] --> B[MediaPipe Pose]
  B --> C[Joint angles]
  C --> D[Rep counter]
  D --> E[OpenCV overlay]
```

## Windows quick start

Use Python 3.11, a webcam and a local desktop with speech output. Run from the repository root in PowerShell.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe 1_project_ai_gym_tracker/Pushup_cruls.py
```

Focus the preview and press **c** for curls, **p** for push-ups, **s** for squats or **q** to quit. If the camera fails, close other video apps and check access to camera 0.

For a simpler demo without speech, use AITrainer.py for curls or PushUpCounter.py for squats (historical filename). The squat counter arms above 169° and counts once at or below 90°. Camera angle and occlusion can cause missed counts. These thresholds demonstrate motion tracking and do not assess exercise safety.

Run `python -m unittest discover -s tests -v` without a camera to check the counter.

## License

The original source code and documentation are available under the [MIT License](LICENSE). This grant excludes media, presentations and third-party materials. Third-party components retain their own licenses.
