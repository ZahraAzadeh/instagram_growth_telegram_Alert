def interest_score(p):
    return p.get("saved",0)*3 + p.get("comments",0)*2 + p.get("likes",0)

def analyze(posts):
    scores = [interest_score(p) for p in posts]
    avg = sum(scores)/len(scores)
    return [p for p,s in zip(posts,scores) if s>avg*1.2]
