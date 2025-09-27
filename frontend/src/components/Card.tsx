import React from 'react'
export const Card:React.FC<React.PropsWithChildren<{className?:string}>>=({className='',children})=>(<div className={['rounded-2xl shadow-sm bg-white p-4',className].join(' ')}>{children}</div>)
