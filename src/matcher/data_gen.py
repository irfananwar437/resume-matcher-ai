import json, random
from datetime import datetime, timedelta, timezone
from pathlib import Path

CITIES=["Lahore","Karachi","Islamabad","Faisalabad","Rawalpindi","Multan"]
SKILLS=["Python","python ","SQL","Node.js","NodeJS","FastAPI","scikit-learn","React","Docker","PostgreSQL","Machine Learning","Data Analysis","Git","REST API","Pandas"]
TITLES=["AI Engineer","Data Scientist","Backend Developer","ML Intern","Data Analyst","Software Engineer"]

def generate(seed=42):
    rng=random.Random(seed)
    candidates=[]
    for i in range(1,301):
        years=0 if i%10==0 else rng.randint(0,10)
        skills=rng.sample(SKILLS, rng.randint(1,6))
        candidates.append({"candidate_id":f"C{i:04d}","city":rng.choice(CITIES),"years_exp":years,"raw_skills":skills,"resume_text":f"Candidate with {years} years experience in {', '.join(skills)}."})
    jobs=[]
    start=datetime(2026,7,1,tzinfo=timezone.utc)
    for i in range(1,61):
        jobs.append({"job_id":f"J{i:03d}","title":rng.choice(TITLES),"required_skills":rng.sample(SKILLS,3),"preferred_skills":rng.sample(SKILLS,2),"created_at":(start+timedelta(days=rng.randint(0,180))).isoformat()})
    outcomes=[]
    for _ in range(1200):
        c=rng.choice(candidates); j=rng.choice(jobs)
        overlap=len(set(s.strip().lower() for s in c["raw_skills"]) & set(s.strip().lower() for s in j["required_skills"]))
        outcomes.append({"candidate_id":c["candidate_id"],"job_id":j["job_id"],"applied_at":(start+timedelta(days=rng.randint(0,180),hours=rng.randint(0,23))).isoformat(),"shortlisted":1 if overlap>=2 else rng.choice([0,0,0,1])})
    return candidates,jobs,outcomes

def write_outputs(outdir="data/synthetic",seed=42):
    out=Path(outdir); out.mkdir(parents=True,exist_ok=True)
    data=generate(seed)
    for name,rows in zip(["candidates.jsonl","jobs.jsonl","outcomes.jsonl"],data):
        (out/name).write_text("\n".join(json.dumps(r,sort_keys=True) for r in rows)+"\n",encoding="utf-8")
    return data

if __name__=="__main__":
    write_outputs()
    print("Generated 300 candidates, 60 jobs, 1200 outcomes")
