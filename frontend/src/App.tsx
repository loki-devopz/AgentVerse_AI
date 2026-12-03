import { useEffect, useState } from 'react'
import { NavLink, Routes, Route, useLocation } from 'react-router-dom'
import { Activity, Bot, BrainCircuit, ChartNoAxesCombined, ChevronRight, CircleHelp, FlaskConical, GitBranch, LayoutDashboard, Menu, Network, Plus, Settings, ShieldCheck, Wrench, X } from 'lucide-react'
import Dashboard from './pages/Dashboard'
import Agents from './pages/Agents'
import Playground from './pages/Playground'
import Learn from './pages/Learn'
import Labs from './pages/Labs'
import Monitoring from './pages/Monitoring'
import './style.css'

const nav = [
  {to:'/',label:'Dashboard',icon:LayoutDashboard},
  {to:'/agents',label:'My Agents',icon:Bot},
  {to:'/playground',label:'Agent Playground',icon:FlaskConical},
  {to:'/learn',label:'Learn Agentic AI',icon:BrainCircuit},
  {to:'/planning',label:'Planning Lab',icon:GitBranch},
  {to:'/tools',label:'Tool Integration',icon:Wrench},
  {to:'/memory',label:'Memory Lab',icon:Network},
  {to:'/multi-agent',label:'Multi-Agent Lab',icon:GitBranch},
  {to:'/monitoring',label:'Monitoring',icon:Activity},
]
export default function App(){
  const [open,setOpen]=useState(false)
  const location=useLocation()
  useEffect(()=>setOpen(false),[location.pathname])
  const titles:Record<string,string>={'/':'Workspace overview','/agents':'Agent management','/playground':'Build and run an agent','/learn':'Understand agentic systems','/planning':'Reasoning and planning','/tools':'Registered tools','/memory':'Persistent memory','/multi-agent':'Collaborative agents','/monitoring':'Execution observability'}
  return <div className="shell">
    {open&&<div className="scrim" onClick={()=>setOpen(false)} />}
    <aside className={`sidebar ${open?'sidebar-open':''}`}>
      <div className="brand"><div className="brand-mark"><BrainCircuit size={22}/></div><div><b>AgentVerse</b><small>AI WORKSPACE</small></div><button className="mobile-close" onClick={()=>setOpen(false)}><X size={18}/></button></div>
      <div className="workspace"><span className="online-dot"/> Personal workspace <ChevronRight size={14}/></div>
      <div className="nav-label">PLATFORM</div>
      <nav>{nav.map(n=><NavLink key={n.to} to={n.to} end={n.to==='/'} className={({isActive})=>`nav-item ${isActive?'active':''}`}><n.icon size={17}/><span>{n.label}</span></NavLink>)}</nav>
      <div className="sidebar-bottom"><div className="plan-card"><div className="plan-icon"><ShieldCheck size={17}/></div><b>Local environment</b><p>Your data is stored locally in SQLite.</p><span className="plan-status">● API connected via local host</span></div><div className="profile"><div className="avatar">AV</div><div><b>AgentVerse User</b><small>Developer workspace</small></div><Settings size={17}/></div></div>
    </aside>
    <main className="main"><header className="topbar"><button className="menu-btn" onClick={()=>setOpen(true)}><Menu size={20}/></button><div className="crumb">Workspace <span>/</span> <b>{titles[location.pathname]||'AgentVerse'}</b></div><div className="top-actions"><span className="api-pill"><i/> API local</span><button className="icon-btn" title="Help"><CircleHelp size={18}/></button><div className="avatar small">AV</div></div></header>
      <div className="page-wrap"><Routes><Route path="/" element={<Dashboard/>}/><Route path="/agents" element={<Agents/>}/><Route path="/playground" element={<Playground/>}/><Route path="/learn" element={<Learn/>}/><Route path="/planning" element={<Labs mode="planning"/>}/><Route path="/tools" element={<Labs mode="tools"/>}/><Route path="/memory" element={<Labs mode="memory"/>}/><Route path="/multi-agent" element={<Labs mode="multi"/>}/><Route path="/monitoring" element={<Monitoring/>}/></Routes></div>
      <footer>AgentVerse AI <span>•</span> Built for learning agentic AI <span className="footer-right">Local-first development environment</span></footer>
    </main>
  </div>
}
