import {useEffect, useState} from 'react'
export default function Home(){
  const [signals, setSignals] = useState(null)
  useEffect(()=>{
    const api = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8080'
    fetch(`${api}/v1/signals/latest`).then(r=>r.json()).then(js=>setSignals(js)).catch(err=>setSignals({error:err.message}))
  },[])
  return (
    <div style={{fontFamily:'system-ui, sans-serif', direction:'rtl', padding:24}}>
      <h1>دیدگر — داشبورد MVP</h1>
      <p>این نسخه یک MVP است. برای تجربه نهایی از UI لاکچری صبر کن.</p>
      <pre>{JSON.stringify(signals, null, 2)}</pre>
    </div>
  )
}
