import React,{useEffect} from 'react'
import {BrowserRouter,Route,Routes} from 'react-router-dom'
import HomePage from './pages/HomePage'
import SignInPage from './pages/SignInPage'
import PrivateRoute from './routes/PrivateRoute'
import {initTelegramIntegration} from './lib/telegram'
export default function App(){useEffect(()=>{initTelegramIntegration()},[]);const base=import.meta.env.VITE_APP_BASE||'/';return(<BrowserRouter basename={base}><Routes><Route path="/" element={<PrivateRoute><HomePage/></PrivateRoute>}/><Route path="/signin" element={<SignInPage/>}/></Routes></BrowserRouter>)}
