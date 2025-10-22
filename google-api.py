import google.generativeai as genai
import time

# 1. Configure API key
genai.configure(api_key="AIzaSyB8D1_xQL5rul-szPwBdAXoVoK94WyAHxQ")

# 2. File path and prompt
video_path = "res_Camera6.mp4"
prompt ="""You are a neurologist specializing in movement disorders. 
You are reviewing a video of a patient performing a standardized motor task from the MDS-UPDRS Part III assessment. 
Analyze the movements in a clinically precise way. 

Your analysis should include:
1. Objective description of movement characteristics (speed, amplitude, rhythm, initiation, pauses, symmetry).
2. Identification of abnormal features (bradykinesia, rigidity indicators, tremor, dystonia, dyskinesia, freezing, festination, involuntary movements).
3. Possible severity grading (mild, moderate, severe) for each abnormal finding, using MDS-UPDRS terminology.
4. Functional implications of the observed deficits.
5. If possible, suggest whether findings are consistent with Parkinson’s disease or other movement disorders, noting any red flags.

Use precise clinical terms (e.g., “reduced stride length,” “decrement in amplitude,” “hypokinesia,” “pronounced postural instability”). 
Keep your tone formal and suitable for inclusion in a patient’s neurological examination record.
"""

# 3. Upload file
print(f"Uploading video: {video_path}")
uploaded_file = genai.upload_file(path=video_path)
print(f"Uploaded video: {uploaded_file.uri}")

# 4. Wait until file is ACTIVE
print("Waiting for file to become ACTIVE...")
while True:
    file_status = genai.get_file(uploaded_file.name)
    if file_status.state.name == "ACTIVE":
        print("File is ACTIVE. Proceeding...")
        break
    elif file_status.state.name == "FAILED":
        raise RuntimeError("File processing failed.")
    else:
        print(f"Current state: {file_status.state.name}... retrying in 3s")
        time.sleep(3)

# 5. Call Gemini 2.5 Flash
model = genai.GenerativeModel("gemini-2.5-flash")
response = model.generate_content([file_status, prompt])

# 6. Output
print("Response:")
print(response.text)
