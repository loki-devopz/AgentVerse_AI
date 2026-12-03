import axios from 'axios'
export const api = axios.create({ baseURL: import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000/api', timeout: 30000 })
export const getDashboard = () => api.get('/analytics/dashboard').then(r=>r.data)
export const getAgents = () => api.get('/agents').then(r=>r.data)
export const createAgent = (data:any) => api.post('/agents',data).then(r=>r.data)
export const runAgent = (goal:string) => api.post('/agents/run',{goal}).then(r=>r.data)
export const runSavedAgent = (id:number,goal:string) => api.post(`/agents/${id}/run`,{goal}).then(r=>r.data)
export const getExecutions = () => api.get('/executions').then(r=>r.data)
