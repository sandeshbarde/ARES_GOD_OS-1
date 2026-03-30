async function sendCommand(command){

addMessage("You: " + command)

let res = await fetch(
"http://localhost:5000/chat",

{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({
message:command
})

})

let data = await res.json()

addMessage(
"ARES: " + data.reply
)

}


function chat(){

let text =
document.getElementById("message").value

sendCommand(text)

document.getElementById("message").value=""

}


function addMessage(text){

let div =
document.createElement("div")

div.innerText = text

document
.getElementById("messages")
.appendChild(div)

}