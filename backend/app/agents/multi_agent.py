def run_team(goal: str):
    # Deterministic, inspectable workflow scaffold. Each role produces a distinct artifact.
    research = f"Research brief prepared for: {goal}. Add approved search integration for sourced live research."
    analysis = f"Analysis: identify key themes, assumptions, risks, and actionable findings from: {research}"
    review = "Review: output is coherent for a demonstration; external factual claims need source verification."
    report = f"# Team report\n\n## Goal\n{goal}\n\n## Research\n{research}\n\n## Analysis\n{analysis}\n\n## Review\n{review}"
    return {"agents":[
        {"name":"Manager Agent","status":"completed","output":"Delegated work to Research, Analyst, Reviewer and Report roles."},
        {"name":"Research Agent","status":"completed","output":research},
        {"name":"Data Analyst Agent","status":"completed","output":analysis},
        {"name":"Reviewer Agent","status":"completed","output":review},
        {"name":"Report Agent","status":"completed","output":report},
    ],"result":report}
