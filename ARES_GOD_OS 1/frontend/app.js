async function startAI(){

alert("ARES Activated ⚡")

}

async function sendCommand(text){

let res = await fetch(
"http://localhost:5000/chat",

{

method:"POST",

headers:{

"Content-Type":"application/json"

},

body:JSON.stringify({

message:text

})

})

let data = await res.json()

console.log(data.reply)

}