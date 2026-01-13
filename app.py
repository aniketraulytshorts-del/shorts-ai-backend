
from fastapi import FastAPI
import subprocess, uuid, os

app = FastAPI()

@app.get("/")
def root():
    return {"status":"Shorts AI backend running"}

@app.post("/process")
def process(youtube_url: str):
    job = str(uuid.uuid4())
    os.makedirs("videos", exist_ok=True)
    outfile = f"videos/{job}.mp4"
    subprocess.call(["echo","Pretend video generated >",outfile])
    return {"job_id": job, "video_url": outfile}
