function sendMessage(){

    let question=document.getElementById("question").value.trim();

    if(question=="") return;

    let chat=document.getElementById("chatBox");

    chat.innerHTML += `
        <div style="text-align:right;margin-bottom:15px;">
            <span style="
                background:#0d6efd;
                color:white;
                padding:10px 15px;
                border-radius:12px;
                display:inline-block;
                max-width:70%;">
                ${question}
            </span>
        </div>
    `;

    chat.innerHTML += `
        <div style="margin-bottom:15px;">
            <span style="
                background:#e9ecef;
                padding:10px 15px;
                border-radius:12px;
                display:inline-block;
                max-width:70%;">
                🤖 Coming Soon...
            </span>
        </div>
    `;

    chat.scrollTop = chat.scrollHeight;

    document.getElementById("question").value="";
}