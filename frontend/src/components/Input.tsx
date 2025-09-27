import React from 'react'
 type Props=React.InputHTMLAttributes<HTMLInputElement>&{label?:string}
 export const Input:React.FC<Props>=({label,className='',...rest})=> (
  <label className="block">{label&&<span className="mb-1 block text-sm text-slate-700">{label}</span>}<input className={['w-full rounded-xl2 border border-slate-200 bg-white px-3 py-2 outline-none','focus:border-brand focus:ring-2 focus:ring-brand/20',className].join(' ')} {...rest} /></label>)
