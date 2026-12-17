"""Generate voiceover clips. Usage: python3 gen.py [model] [ids...]   model: eleven_v3 | eleven_multilingual_v2"""
import json,subprocess,sys
V='iP95p4xoKVk53GoZ742B'   # Chris, casual male (was Clementine sBYwotm75akIFTqdVCPT)
LINES=[
('a1',"Somebody needs a dentist tonight. They're in pain, and they're searching on their phone."),
('a2',"First, they have to find you. So we run your ads, your Google profile, your SEO, and your AI search."),
('a3',"Now you show up higher, and more of those searches turn into clicks."),
('a4',"Then somebody has to answer. At nine twenty-one, we do, and it's all in your system before they hang up."),
('a5',"Most of them aren't ready today, so we follow up, quietly, until they are. Nobody falls through the cracks."),
('a6',"Then it goes into the calendar. Not a lead inbox. The actual schedule."),
('a7',"Booked isn't the same as arrived, so we remind them twice, and the chair doesn't sit empty."),
('a8',"They leave happy, and we ask for the review that pushes you back up the results. That's the loop, starting again."),
('a9',"Six months later, when they're due for a cleaning and nobody's called, we call them. Those patients already trust you."),
('a10',"Seven stages. One loop. You pay once to find a patient, and the system earns from them for years."),
('a11',"NorthAI. Book a free audit at get north A I dot C A."),
('b1',"Somebody needs a dentist tonight. They're in pain, and they're searching on their phone."),
('b2',"So we run your ads, your Google profile, your SEO and AI search, and they find you."),
('b3',"Then we answer, follow up, book, remind, and ask for the review. All automatically."),
('b4',"And six months later, when they're due and nobody's called, we call them. Patients you already have."),
('b5',"One loop. Found once, booked for years."),
('b6',"NorthAI. Book a free audit."),
]
model=sys.argv[1] if len(sys.argv)>1 else 'eleven_v3'
only=sys.argv[2:]
for n,(k,t) in enumerate(LINES):
    if only and k not in only: continue
    vs={"stability":.5,"similarity_boost":.75,"style":.0,"use_speaker_boost":True} if model=='eleven_v3' else {"stability":.35,"similarity_boost":.75,"style":.35,"use_speaker_boost":True}
    body={"text":t,"model_id":model,"voice_settings":vs}
    if model!='eleven_v3':
        grp=[x for x in LINES if x[0][0]==k[0]]; i=grp.index((k,t))
        if i>0: body["previous_text"]=grp[i-1][1]
        if i<len(grp)-1: body["next_text"]=grp[i+1][1]
    r=subprocess.run(['curl','-sS','-o',k+'.mp3','-w','%{http_code}','-X','POST',f'https://api.elevenlabs.io/v1/text-to-speech/{V}?output_format=mp3_44100_128','-H','Content-Type: application/json','-d',json.dumps(body)],capture_output=True,text=True)
    d=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',k+'.mp3'],capture_output=True,text=True).stdout.strip()
    print(k,r.stdout,d,flush=True)
