import React, { useState } from "react";

function Demo() {
    cosnt [state, setState] = useState([])
    const [todo, setTodo] = useState({ title: "", desc: "" })

    async function fetchData() {
        const response = await fetch("url")
        const data = await response.json()
        setState(data)
    }

    async function submitHandler(e) {
        e.preventDefault()
        // send data to backend
        const response = await fetch("url", { 
            method: 'POST',
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(todo)
        })
    }
    // interpreted - line by line - synchronous
    // async fetch data - wait for data to come
    //  wait for data to come and then print data
    // show other details
    return(
        <>
            <h1>Content</h1>
            <form onSubmit={(e) => submitHandler(e)}>
                <input type="text" placeholder="title" value={todo.title} onChange={(e) => setTodo({...todo, title: e.target.value})} />
                <input type="text" placeholder="desc" value={todo.desc} onChange={(e) => setTodo({...todo, desc: e.target.value})} />
                <button>Add</button>
            </form>
            {state.map(element => (
                <div key={element.id}>
                    <>content</>
                </div>
            ))}
        </>
    )
}

export default Demo