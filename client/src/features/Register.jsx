import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom'

const Register = () => {
  const [user, setUser] = useState({
      name: "",
      email: "",
      password: ""
  })
  const navigate = useNavigate()

  const registerHandler = async (e) => {
      e.preventDefault()
      const res = await fetch("http://127.0.0.1:8000/api/register/", {
        method: "POST",
        headers: { "Content-type": "application/json" },
        body: JSON.stringify(user),
      })
      const data = await res.json();
      // console.log(data);
      localStorage.setItem("user", JSON.stringify(data))
      navigate("/")
  }

  return (
    <form onSubmit={registerHandler}>
        <input placeholder='Enter username' type="text" value={user.name} onChange={(e) => setUser({...user, name: e.target.value})} />
        <input placeholder='Enter email' type="text" value={user.email} onChange={(e) => setUser({...user, email: e.target.value})} />
        <input placeholder='Enter password' type="password" value={user.password} onChange={(e) => setUser({...user, password: e.target.value})} />
        <button>Sign Up</button>
    </form>
  )
}

export default Register