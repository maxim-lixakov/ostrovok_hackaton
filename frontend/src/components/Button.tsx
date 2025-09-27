import React from 'react'
 type Props=React.ButtonHTMLAttributes<HTMLButtonElement>&{full?:boolean}
 export const Button:React.FC<Props>=({full,className='',...rest})=> (
  <button className={['inline-flex items-center justify-center rounded-xl2 px-4 py-3 font-medium','bg-brand text-white hover:bg-brand-dark active:opacity-90 transition',full?'w-full':'',className].join(' ')} {...rest} />)
