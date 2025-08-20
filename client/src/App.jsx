import './App.css'
import Login from './features/Login'
import Todo from './features/Todo'
import { BrowserRouter, Routes, Route, useNavigate } from 'react-router-dom'

function App() {
  const user = JSON.parse(localStorage.getItem("user")) || null
  // const navigate = useNavigate()

  // !user && navigate('/login')
  return (
    <BrowserRouter>
      <Routes>
        {user &&
          <Route path='/' element={<Todo />} />
        }
        <Route path='/login' element={<Login />} />
      </Routes>
    </BrowserRouter>
  )
}

export default App
