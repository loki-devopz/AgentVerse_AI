from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import desc
from ..database import get_db
from ..models import Agent, Execution, MemoryRecord
from ..schemas import AgentCreate, AgentOut, RunRequest, ToolRequest, MemoryCreate, MemorySearch
from ..agents.engine import run_agent
from ..agents.multi_agent import run_team
from ..tools.registry import execute_tool, TOOL_DESCRIPTIONS

router = APIRouter(prefix="/api")

@router.get("/health")
def health(): return {"status":"ok","service":"AgentVerse AI API"}

@router.get("/agents", response_model=list[AgentOut])
def list_agents(db: Session = Depends(get_db)):
    return db.query(Agent).order_by(desc(Agent.id)).all()

@router.post("/agents", response_model=AgentOut, status_code=201)
def create_agent(payload: AgentCreate, db: Session = Depends(get_db)):
    agent = Agent(**payload.model_dump())
    db.add(agent); db.commit(); db.refresh(agent)
    return agent

@router.get("/agents/{agent_id}", response_model=AgentOut)
def get_agent(agent_id: int, db: Session = Depends(get_db)):
    agent = db.get(Agent, agent_id)
    if not agent: raise HTTPException(404, "Agent not found")
    return agent

@router.put("/agents/{agent_id}", response_model=AgentOut)
def update_agent(agent_id: int, payload: AgentCreate, db: Session = Depends(get_db)):
    agent = db.get(Agent, agent_id)
    if not agent: raise HTTPException(404, "Agent not found")
    for key, value in payload.model_dump().items(): setattr(agent, key, value)
    db.commit(); db.refresh(agent); return agent

@router.delete("/agents/{agent_id}")
def delete_agent(agent_id: int, db: Session = Depends(get_db)):
    agent = db.get(Agent, agent_id)
    if not agent: raise HTTPException(404, "Agent not found")
    db.delete(agent); db.commit(); return {"deleted":True}

@router.post("/agents/{agent_id}/run")
def run_saved_agent(agent_id: int, payload: RunRequest, db: Session = Depends(get_db)):
    agent = db.get(Agent, agent_id)
    if not agent: raise HTTPException(404, "Agent not found")
    result = run_agent(payload.goal, agent.system_prompt)
    record = Execution(agent_id=agent.id, task=payload.goal, status="completed",
        summary=result["answer"], plan=result["plan"], duration_seconds=result["duration_seconds"],
        completed_at=result["completed_at"], tool_calls=[])
    db.add(record); db.commit(); db.refresh(record)
    return {"execution_id":record.id, **{k:v for k,v in result.items() if k != "completed_at"}}

@router.post("/agents/run")
def run_quick_agent(payload: RunRequest, db: Session = Depends(get_db)):
    result = run_agent(payload.goal)
    record = Execution(task=payload.goal, status="completed", summary=result["answer"],
        plan=result["plan"], duration_seconds=result["duration_seconds"], completed_at=result["completed_at"])
    db.add(record); db.commit(); db.refresh(record)
    return {"execution_id":record.id, **{k:v for k,v in result.items() if k != "completed_at"}}

@router.post("/tools/execute")
def run_tool(payload: ToolRequest):
    try: return {"tool":payload.tool_name,"result":execute_tool(payload.tool_name,payload.input)}
    except (ValueError, TypeError) as exc: raise HTTPException(400, str(exc))

@router.get("/tools")
def tools_list(): return TOOL_DESCRIPTIONS

@router.post("/memory/save", status_code=201)
def save_memory(payload: MemoryCreate, db: Session = Depends(get_db)):
    item = MemoryRecord(content=payload.content, metadata_json=payload.metadata)
    db.add(item); db.commit(); db.refresh(item)
    return {"id":item.id,"content":item.content,"metadata":item.metadata_json}

@router.get("/memory")
def list_memory(db: Session = Depends(get_db)):
    return [{"id":m.id,"content":m.content,"metadata":m.metadata_json,"created_at":m.created_at} for m in db.query(MemoryRecord).order_by(desc(MemoryRecord.id)).limit(100).all()]

@router.post("/memory/search")
def search_memory(payload: MemorySearch, db: Session = Depends(get_db)):
    terms = [t for t in payload.query.split() if len(t)>1][:8]
    query = db.query(MemoryRecord)
    for term in terms: query = query.filter(MemoryRecord.content.ilike(f"%{term}%"))
    rows = query.order_by(desc(MemoryRecord.id)).limit(30).all()
    return [{"id":m.id,"content":m.content,"metadata":m.metadata_json} for m in rows]

@router.delete("/memory")
def clear_memory(db: Session = Depends(get_db)):
    db.query(MemoryRecord).delete(); db.commit(); return {"cleared":True}

@router.post("/workflows/run")
def run_workflow(payload: RunRequest, db: Session = Depends(get_db)):
    result = run_team(payload.goal)
    record = Execution(task=payload.goal, status="completed", summary=result["result"],
        plan=[{"step":i+1,"title":a["name"],"detail":a["output"],"status":a["status"]} for i,a in enumerate(result["agents"])],
        completed_at=datetime.now(timezone.utc))
    db.add(record); db.commit(); db.refresh(record)
    return {"execution_id":record.id, **result}

@router.get("/executions")
def executions(db: Session = Depends(get_db)):
    rows = db.query(Execution).order_by(desc(Execution.id)).limit(100).all()
    return [{"id":e.id,"agent_id":e.agent_id,"task":e.task,"status":e.status,"summary":e.summary,
             "plan":e.plan,"duration_seconds":e.duration_seconds,"created_at":e.created_at} for e in rows]

@router.get("/analytics/dashboard")
def dashboard(db: Session = Depends(get_db)):
    agents = db.query(Agent).count()
    executions = db.query(Execution).all()
    completed = sum(e.status == "completed" for e in executions)
    failed = sum(e.status == "failed" for e in executions)
    return {"total_agents":agents,"active_agents":agents,"total_executions":len(executions),
            "completed_tasks":completed,"failed_tasks":failed,
            "success_rate":round((completed/len(executions))*100,1) if executions else 0,
            "recent": [{"id":e.id,"task":e.task,"status":e.status} for e in executions[-5:][::-1]]}
