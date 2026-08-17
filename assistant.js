// ==========================================
// Rice Mill ERP AI Assistant
// ==========================================

console.log("Rice Mill AI Assistant Loaded Successfully");

let recognition = null;
let conversationMode = false;
let userLanguage = "en";
let isSpeaking = false;

// ==========================================
// TEXT TO SPEECH
// ==========================================

async function speak(text, lang = "en") {

    if (!text) return;

    try {

        isSpeaking = true;

        const formData = new FormData();
        formData.append("text", text);
        formData.append("language", lang);

        const response = await fetch("/assistant/speak", {
            method: "POST",
            body: formData
        });

        if (!response.ok) {
            throw new Error("Speech API Error");
        }

        const blob = await response.blob();

        const url = URL.createObjectURL(blob);

        const audio = new Audio(url);

        audio.onended = function () {

            URL.revokeObjectURL(url);

            isSpeaking = false;

            if (conversationMode) {

                startVoice();

            }

        };

        audio.play();

    }
    catch (err) {

        console.error("Speech Error :", err);

        isSpeaking = false;

        if (conversationMode) {

            startVoice();

        }

    }

}

// ==========================================
// STOP VOICE
// ==========================================

function stopConversation() {

    conversationMode = false;

    if (recognition) {

        recognition.stop();

    }

    const mic = document.getElementById("micBtn");

    if (mic) {

        mic.innerHTML = "🎤";

    }

}

// ==========================================
// START VOICE
// ==========================================

function startVoice() {

    const SpeechRecognition =
        window.SpeechRecognition ||
        window.webkitSpeechRecognition;

    if (!SpeechRecognition) {

        alert("Speech Recognition not supported.");

        return;

    }

    recognition = new SpeechRecognition();

    recognition.lang = "ta-IN";
    recognition.interimResults = false;
    recognition.continuous = false;
    recognition.maxAlternatives = 1;

    recognition.onstart = function () {

        document.getElementById("micBtn").innerHTML = "🔴";

    };

    recognition.onresult = function (event) {

        const text = event.results[0][0].transcript.trim();

        console.log("User :", text);

        document.getElementById("question").value = text;

        sendMessage();

    };

    recognition.onend = function () {

        document.getElementById("micBtn").innerHTML = "🎤";

    };

    recognition.onerror = function (event) {

        console.log(event.error);

        document.getElementById("micBtn").innerHTML = "🎤";

    };

    recognition.start();

}

// ==========================================
// SEND MESSAGE
// ==========================================

async function sendMessage() {

    const questionBox = document.getElementById("question");

    const question = questionBox.value.trim();

    if (question === "") {
        return;
    }

    questionBox.value = "";

    const chatBox = document.getElementById("chatBox");

    // User Message
   chatBox.innerHTML += `
    <div class="user-message">

    <span>${question}</span>

    <div class="avatar user-avatar">
        👤
    </div>

</div>
`;

    // AI Placeholder
    const thinkingId = "thinking_" + Date.now();

   chatBox.innerHTML += `
<div class="ai-message">

    <div class="avatar ai-avatar">
        🤖
    </div>

    <span id="${thinkingId}">

        <div style="display:flex;align-items:center;gap:10px;">

            Thinking

            <div class="typing">

                <span></span>
                <span></span>
                <span></span>

            </div>

        </div>

    </span>

</div>
`;

    chatBox.scrollTop = chatBox.scrollHeight;

    try {

        const formData = new FormData();

        formData.append("question", question);

        const response = await fetch("/assistant/chat", {
            method: "POST",
            body: formData
        });

        if (!response.ok) {
            throw new Error("Server Error");
        }

        const data = await response.json();

        console.log("Backend Response:", data);

        userLanguage = data.language || "en";

        let html = "";

        console.log("Full Response:", data);
        console.log("Type:", data.type);

        switch (data.type) {

                        case "stock":

                html = `
                    <div class="ai-card">
                        <div class="card-title">📦 Rice Stock</div>

                        <div class="card-row">
                            <span>Available Stock</span>
                            <strong>${data.stock ?? 0} KG</strong>
                        </div>
                    </div>
                `;

                break;


            case "customer_count":

                html = `
                    <div class="ai-card">
                        <div class="card-title">👥 Customer Count</div>

                        <div class="card-row">
                            <span>Total Customers</span>
                            <strong>${data.total_customers ?? 0}</strong>
                        </div>
                    </div>
                `;

                break;


            case "customer_purchase":

                html = `
                    <div class="ai-card">

                        <div class="card-title">
                            📋 Customer Purchase Summary
                        </div>

                        <div class="card-row">
                            <span>Customer</span>
                            <strong>${data.customer ?? "-"}</strong>
                        </div>

                        <div class="card-row">
                            <span>Purchases</span>
                            <strong>${data.purchases ?? 0}</strong>
                        </div>

                        <div class="card-row">
                            <span>Total Bags</span>
                            <strong>${data.bags ?? 0}</strong>
                        </div>

                        <div class="card-row">
                            <span>Total Weight</span>
                            <strong>${data.weight ?? 0} KG</strong>
                        </div>

                        <div class="card-row">
                            <span>Total Amount</span>
                            <strong>₹${Number(data.amount ?? 0).toLocaleString()}</strong>
                        </div>

                    </div>
                `;

                break;


            case "today_purchase":

                html = `
                    <div class="ai-card">

                        <div class="card-title">
                            🌾 Today's Purchase
                        </div>

                        <div class="card-row">
                            <span>Purchase Entries</span>
                            <strong>${data.purchases ?? 0}</strong>
                        </div>

                        <div class="card-row">
                            <span>Total Bags</span>
                            <strong>${data.bags ?? 0}</strong>
                        </div>

                        <div class="card-row">
                            <span>Total Weight</span>
                            <strong>${data.weight ?? 0} KG</strong>
                        </div>

                        <div class="card-row">
                            <span>Total Amount</span>
                            <strong>₹${Number(data.amount ?? 0).toLocaleString()}</strong>
                        </div>

                    </div>
                `;

                break;


            case "today_payment":

                html = `
                    <div class="ai-card">

                        <div class="card-title">
                            💰 Today's Payment
                        </div>

                        <div class="card-row">
                            <span>Payment Entries</span>
                            <strong>${data.payments ?? 0}</strong>
                        </div>

                        <div class="card-row">
                            <span>Total Amount</span>
                            <strong>₹${Number(data.amount ?? 0).toLocaleString()}</strong>
                        </div>

                    </div>
                `;

                break;


            case "today_deposit":

    html = `
        <div class="ai-card">

            <div class="card-title">
                🌾 Today's Rice Deposit
            </div>

            <div class="card-row">
                <span>Deposit Entries</span>
                <strong>${data.deposits}</strong>
            </div>

            <div class="card-row">
                <span>Total Bags</span>
                <strong>${data.bags}</strong>
            </div>

            <div class="card-row">
                <span>Total Weight</span>
                <strong>${data.weight} KG</strong>
            </div>

        </div>
    `;

    break; 


    case "customer_ledger":

    html = `
        <div class="ai-card">

            <div class="card-title">
                📒 Customer Ledger
            </div>

            <div class="card-row">
                <span>👤 Customer</span>
                <strong>${data.customer}</strong>
            </div>

            <div class="card-row">
                <span>🌾 Total Purchase</span>
                <strong>₹${Number(data.purchase).toLocaleString()}</strong>
            </div>

            <div class="card-row">
                <span>💰 Total Payment</span>
                <strong>₹${Number(data.payment).toLocaleString()}</strong>
            </div>

            <div class="card-row">
                <span>📌 Pending Balance</span>
                <strong>₹${Number(data.balance).toLocaleString()}</strong>
            </div>

        </div>
    `;

    break;

    case "customer_search":

    html = `
        <div class="ai-card">

            <div class="card-title">
                👤 Customer Details
            </div>

            <div class="card-row">
                <span>👤 Name</span>
                <strong>${data.customer}</strong>
            </div>

            <div class="card-row">
                <span>📞 Mobile</span>
                <strong>${data.mobile || "-"}</strong>
            </div>

            <div class="card-row">
                <span>🏠 Village</span>
                <strong>${data.village || "-"}</strong>
            </div>

            <div class="card-row">
                <span>📍 Address</span>
                <strong>${data.address || "-"}</strong>
            </div>

            <div class="card-row">
                <span>📅 Created</span>
                <strong>${data.created_at || "-"}</strong>
            </div>

        </div>
    `;

    break;



    case "purchase_history":

    let rows = "";

    data.history.forEach(item => {

        rows += `
            <tr>
                <td>${item.date}</td>
                <td>${item.variety}</td>
                <td>${item.bags}</td>
                <td>${item.weight}</td>
                <td>₹${Number(item.rate).toLocaleString()}</td>
                <td>₹${Number(item.amount).toLocaleString()}</td>
            </tr>
        `;

    });

    html = `
        <div class="ai-card">

            <div class="card-title">
                🌾 Purchase History - ${data.customer}
            </div>

            <table class="history-table">

                <thead>

                    <tr>
                        <th>Date</th>
                        <th>Variety</th>
                        <th>Bags</th>
                        <th>Weight</th>
                        <th>Rate</th>
                        <th>Amount</th>
                    </tr>

                </thead>

                <tbody>

                    ${rows}

                </tbody>

            </table>

            <hr>

            <div class="card-row">
                <span>Total Purchases</span>
                <strong>${data.total_purchase}</strong>
            </div>

            <div class="card-row">
                <span>Total Bags</span>
                <strong>${data.total_bags}</strong>
            </div>

            <div class="card-row">
                <span>Total Weight</span>
                <strong>${Number(data.total_weight).toLocaleString()} Kg</strong>
            </div>

            <div class="card-row">
                <span>Total Amount</span>
                <strong>₹${Number(data.total_amount ).toLocaleString()} Rs</strong>
            </div>

        </div>
    `;

    break;


            case "text":    

                html = `
                    <span>
                        🤖 ${data.answer ?? "No response"}
                    </span>
                `;

                break;

            case "today_dispatch":

    html = `
        <div class="ai-card">

            <div class="card-title">
                🚚 Today's Dispatch
            </div>

            <div class="card-row">
                <span>Dispatch Entries</span>
                <strong>${data.dispatches}</strong>
            </div>

            <div class="card-row">
                <span>Total Bags</span>
                <strong>${data.bags}</strong>
            </div>

            <div class="card-row">
                <span>Total Weight</span>
                <strong>${data.weight} KG</strong>
            </div>

        </div>
    `;

    break;
    
    case "dashboard":

    html = `
        <div class="ai-card">

            <div class="card-title">
                📊 Today's Business Summary
            </div>

            <div class="card-row">
                <span>🌾 Purchase Entries</span>
                <strong>${data.purchase_entries}</strong>
            </div>

            <div class="card-row">
                <span>🌾 Purchase Bags</span>
                <strong>${data.purchase_bags}</strong>
            </div>

            <div class="card-row">
                <span>📦 Deposit Bags</span>
                <strong>${data.deposit_bags}</strong>
            </div>

            <div class="card-row">
                <span>🚚 Dispatch Bags</span>
                <strong>${data.dispatch_bags}</strong>
            </div>

            <div class="card-row">
                <span>💰 Payment Amount</span>
                <strong>₹ ${data.payment_amount}</strong>
            </div>

            <div class="card-row">
                <span>👥 Customers</span>
                <strong>${data.customers}</strong>
            </div>

            <hr>

            <div class="card-title">
                💡 AI Insights
            </div>

            <ul>
                ${data.insights.map(i => `<li>${i}</li>`).join("")}
            </ul>

        </div>
    `;

    break;


    case "payment_history":

    let paymentRows = "";

    data.history.forEach(item => {

        paymentRows += `
            <tr>
                <td>${item.date}</td>
                <td>₹${Number(item.amount).toLocaleString("en-IN")}</td>
                <td>${item.type}</td>
                <td>${item.remarks}</td>
            </tr>
        `;

    });

    html = `
        <div class="ai-card">

            <div class="card-title">
                💰 Payment History - ${data.customer}
            </div>

            <table class="history-table">

                <thead>
                    <tr>
                        <th>Date</th>
                        <th>Amount</th>
                        <th>Type</th>
                        <th>Remarks</th>
                    </tr>
                </thead>

                <tbody>
                    ${paymentRows}
                </tbody>

            </table>

            <hr>

            <div class="card-row">
                <span>Total Payments</span>
                <strong>${data.total_payments}</strong>
            </div>

            <div class="card-row">
                <span>Total Amount</span>
                <strong>₹${Number(data.total_amount).toLocaleString("en-IN")}</strong>
            </div>

        </div>
    `;

    break;


    case "deposit_history":

    let depositRows = "";

    data.history.forEach(item => {

        depositRows += `
            <tr>
                <td>${item.date}</td>
                <td>${item.bags}</td>
                <td>${Number(item.weight).toLocaleString("en-IN")} Kg</td>
                <td>${Number(item.broken).toLocaleString("en-IN")} Kg</td>
                <td>${Number(item.husk).toLocaleString("en-IN")} Kg</td>
                <td>${Number(item.bran).toLocaleString("en-IN")} Kg</td>
            </tr>
        `;

    });

    html = `
        <div class="ai-card">

            <div class="card-title">
                🌾 Rice Deposit History
            </div>

            <div class="customer-name">
                👤 ${data.customer}
            </div>

            <table class="history-table">

                <thead>
                    <tr>
                        <th>Date</th>
                        <th>Bags</th>
                        <th>Weight</th>
                        <th>Broken</th>
                        <th>Husk</th>
                        <th>Bran</th>
                    </tr>
                </thead>

                <tbody>
                    ${depositRows}
                </tbody>

            </table>

            <hr>

            <div class="card-row">
                <span>📦 Total Deposits</span>
                <strong>${data.total_deposits}</strong>
            </div>

            <div class="card-row">
                <span>🌾 Total Bags</span>
                <strong>${Number(data.total_bags).toLocaleString("en-IN")}</strong>
            </div>

            <div class="card-row">
                <span>⚖️ Total Weight</span>
                <strong>${Number(data.total_weight).toLocaleString("en-IN")} Kg</strong>
            </div>

            <div class="card-row">
                <span>🌾 Broken Rice</span>
                <strong>${Number(data.total_broken).toLocaleString("en-IN")} Kg</strong>
            </div>

            <div class="card-row">
                <span>🌿 Husk</span>
                <strong>${Number(data.total_husk).toLocaleString("en-IN")} Kg</strong>
            </div>

            <div class="card-row">
                <span>🌾 Bran</span>
                <strong>${Number(data.total_bran).toLocaleString("en-IN")} Kg</strong>
            </div>

        </div>
    `;

    break;

    case "lorry_history":

    let lorryRows = "";

    data.history.forEach(item => {

        lorryRows += `
            <tr>
                <td>${item.date}</td>
                <td>${item.customer}</td>
                <td>${item.variety}</td>
                <td>${item.bags}</td>
                <td>${Number(item.weight).toLocaleString("en-IN")} Kg</td>
            </tr>
        `;

    });

    html = `
        <div class="ai-card">

            <div class="card-title">
                🚛 Lorry History
            </div>

            <div class="customer-name">
                🚚 ${data.lorry}
            </div>

            <table class="history-table">

                <thead>
                    <tr>
                        <th>Date</th>
                        <th>Customer</th>
                        <th>Variety</th>
                        <th>Bags</th>
                        <th>Weight</th>
                    </tr>
                </thead>

                <tbody>
                    ${lorryRows}
                </tbody>

            </table>

            <hr>

            <div class="card-row">
                <span>🚚 Total Trips</span>
                <strong>${data.total_trips}</strong>
            </div>

            <div class="card-row">
                <span>📦 Total Bags</span>
                <strong>${Number(data.total_bags).toLocaleString("en-IN")}</strong>
            </div>

            <div class="card-row">
                <span>⚖️ Total Weight</span>
                <strong>${Number(data.total_weight).toLocaleString("en-IN")} Kg</strong>
            </div>

        </div>
    `;

    break;

    case "variety_history":

    let varietyRows = "";

    data.history.forEach(item => {

        varietyRows += `
            <tr>
                <td>${item.date}</td>
                <td>${item.customer}</td>
                <td>${item.bags}</td>
                <td>${Number(item.weight).toLocaleString("en-IN")} Kg</td>
                <td>₹${Number(item.rate).toLocaleString("en-IN")}</td>
                <td>₹${Number(item.amount).toLocaleString("en-IN")}</td>
            </tr>
        `;

    });

    html = `
        <div class="ai-card">

            <div class="card-title">
                🌾 Variety History
            </div>

            <div class="customer-name">
                🌾 ${data.variety}
            </div>

            <table class="history-table">

                <thead>
                    <tr>
                        <th>Date</th>
                        <th>Customer</th>
                        <th>Bags</th>
                        <th>Weight</th>
                        <th>Rate/Kg</th>
                        <th>Amount</th>
                    </tr>
                </thead>

                <tbody>
                    ${varietyRows}
                </tbody>

            </table>

            <hr>

            <div class="card-row">
                <span>📋 Total Purchases</span>
                <strong>${data.total_purchases}</strong>
            </div>

            <div class="card-row">
                <span>📦 Total Bags</span>
                <strong>${Number(data.total_bags).toLocaleString("en-IN")}</strong>
            </div>

            <div class="card-row">
                <span>⚖️ Total Weight</span>
                <strong>${Number(data.total_weight).toLocaleString("en-IN")} Kg</strong>
            </div>

            <div class="card-row">
                <span>💰 Total Amount</span>
                <strong>₹${Number(data.total_amount).toLocaleString("en-IN")}</strong>
            </div>

        </div>
    `;

    break;

    case "place_history":

    let placeRows = "";

    data.history.forEach(item => {

        placeRows += `
            <tr>
                <td>${item.date}</td>
                <td>${item.customer}</td>
                <td>${item.variety}</td>
                <td>${item.bags}</td>
                <td>${Number(item.weight).toLocaleString("en-IN")} Kg</td>
                <td>₹${Number(item.amount).toLocaleString("en-IN")}</td>
            </tr>
        `;

    });

    html = `
        <div class="ai-card">

            <div class="card-title">
                📍 Place History
            </div>

            <div class="customer-name">
                📍 ${data.place}
            </div>

            <table class="history-table">

                <thead>
                    <tr>
                        <th>Date</th>
                        <th>Customer</th>
                        <th>Variety</th>
                        <th>Bags</th>
                        <th>Weight</th>
                        <th>Amount</th>
                    </tr>
                </thead>

                <tbody>
                    ${placeRows}
                </tbody>

            </table>

            <hr>

            <div class="card-row">
                <span>📋 Total Purchases</span>
                <strong>${data.total_purchases}</strong>
            </div>

            <div class="card-row">
                <span>📦 Total Bags</span>
                <strong>${Number(data.total_bags).toLocaleString("en-IN")}</strong>
            </div>

            <div class="card-row">
                <span>⚖️ Total Weight</span>
                <strong>${Number(data.total_weight).toLocaleString("en-IN")} Kg</strong>
            </div>

            <div class="card-row">
                <span>💰 Total Amount</span>
                <strong>₹${Number(data.total_amount).toLocaleString("en-IN")}</strong>
            </div>

        </div>
    `;

    break;

    case "customer_statement":

    let statementRows = "";

    data.statement.forEach(item => {

        statementRows += `
            <tr>
                <td>${item.date}</td>
                <td>${item.type}</td>
                <td>${item.reference}</td>
                <td>₹${Number(item.amount).toLocaleString("en-IN")}</td>
            </tr>
        `;

    });

    html = `
        <div class="ai-card">

            <div class="card-title">
                📄 Customer Statement
            </div>

            <div class="customer-name">
                👤 ${data.customer}
            </div>

            <table class="history-table">

                <thead>
                    <tr>
                        <th>Date</th>
                        <th>Type</th>
                        <th>Reference</th>
                        <th>Amount</th>
                    </tr>
                </thead>

                <tbody>
                    ${statementRows}
                </tbody>

            </table>

            <hr>

            <div class="card-row">
                <span>🛒 Total Purchase</span>
                <strong>₹${Number(data.total_purchase).toLocaleString("en-IN")}</strong>
            </div>

            <div class="card-row">
                <span>💰 Total Payment</span>
                <strong>₹${Number(data.total_payment).toLocaleString("en-IN")}</strong>
            </div>

            <div class="card-row">
                <span>📌 Balance</span>
                <strong>₹${Number(data.balance).toLocaleString("en-IN")}</strong>
            </div>

        </div>
    `;

    break;

    case "pending_balance":

    let pendingRows = "";

    data.history.forEach(item => {

        pendingRows += `
            <tr>
                <td>${item.customer}</td>
                <td>₹${Number(item.purchase).toLocaleString("en-IN")}</td>
                <td>₹${Number(item.payment).toLocaleString("en-IN")}</td>
                <td><strong style="color:#d32f2f;">₹${Number(item.balance).toLocaleString("en-IN")}</strong></td>
            </tr>
        `;

    });

    html = `
        <div class="ai-card">

            <div class="card-title">
                💰 Pending Balance List
            </div>

            <table class="history-table">

                <thead>
                    <tr>
                        <th>Customer</th>
                        <th>Purchase</th>
                        <th>Payment</th>
                        <th>Balance</th>
                    </tr>
                </thead>

                <tbody>
                    ${pendingRows}
                </tbody>

            </table>

            <hr>

            <div class="card-row">
                <span>👥 Customers</span>
                <strong>${data.total_customers}</strong>
            </div>

            <div class="card-row">
                <span>💰 Total Pending</span>
                <strong style="color:#d32f2f;">
                    ₹${Number(data.total_pending).toLocaleString("en-IN")}
                </strong>
            </div>

        </div>
    `;

    break;

    case "date_transactions":

    html = `
        <div class="ai-card">

            <div class="card-title">
                📅 Date-wise Transactions
            </div>

            <div class="customer-name">
                📅 ${data.date}
            </div>

            <hr>

            <h4>🌾 Purchase</h4>

            <div class="card-row">
                <span>Entries</span>
                <strong>${data.purchase_entries}</strong>
            </div>

            <div class="card-row">
                <span>Bags</span>
                <strong>${Number(data.purchase_bags).toLocaleString("en-IN")}</strong>
            </div>

            <div class="card-row">
                <span>Amount</span>
                <strong>₹${Number(data.purchase_amount).toLocaleString("en-IN")}</strong>
            </div>

            <hr>

            <h4>💰 Payment</h4>

            <div class="card-row">
                <span>Entries</span>
                <strong>${data.payment_entries}</strong>
            </div>

            <div class="card-row">
                <span>Amount</span>
                <strong>₹${Number(data.payment_amount).toLocaleString("en-IN")}</strong>
            </div>

            <hr>

            <h4>🌾 Rice Deposit</h4>

            <div class="card-row">
                <span>Entries</span>
                <strong>${data.deposit_entries}</strong>
            </div>

            <div class="card-row">
                <span>Bags</span>
                <strong>${Number(data.deposit_bags).toLocaleString("en-IN")}</strong>
            </div>

            <div class="card-row">
                <span>Weight</span>
                <strong>${Number(data.deposit_weight).toLocaleString("en-IN")} Kg</strong>
            </div>

            <hr>

            <h4>🚚 Rice Dispatch</h4>

            <div class="card-row">
                <span>Entries</span>
                <strong>${data.dispatch_entries}</strong>
            </div>

            <div class="card-row">
                <span>Bags</span>
                <strong>${Number(data.dispatch_bags).toLocaleString("en-IN")}</strong>
            </div>

            <div class="card-row">
                <span>Weight</span>
                <strong>${Number(data.dispatch_weight).toLocaleString("en-IN")} Kg</strong>
            </div>

            <div class="card-row">
                <span>Amount</span>
                <strong>₹${Number(data.dispatch_amount).toLocaleString("en-IN")}</strong>
            </div>

        </div>
    `;

    break;

    case "monthly_report":

    html = `
        <div class="ai-card">

            <div class="card-title">
                📅 Monthly Business Report
            </div>

            <div class="customer-name">
                📅 ${data.month}
            </div>

            <hr>

            <h4>🌾 Purchase</h4>

            <div class="card-row">
                <span>Entries</span>
                <strong>${data.purchase_entries}</strong>
            </div>

            <div class="card-row">
                <span>Bags</span>
                <strong>${Number(data.purchase_bags).toLocaleString("en-IN")}</strong>
            </div>

            <div class="card-row">
                <span>Amount</span>
                <strong>₹${Number(data.purchase_amount).toLocaleString("en-IN")}</strong>
            </div>

            <hr>

            <h4>💰 Payment</h4>

            <div class="card-row">
                <span>Entries</span>
                <strong>${data.payment_entries}</strong>
            </div>

            <div class="card-row">
                <span>Amount</span>
                <strong>₹${Number(data.payment_amount).toLocaleString("en-IN")}</strong>
            </div>

            <hr>

            <h4>🌾 Rice Deposit</h4>

            <div class="card-row">
                <span>Entries</span>
                <strong>${data.deposit_entries}</strong>
            </div>

            <div class="card-row">
                <span>Bags</span>
                <strong>${Number(data.deposit_bags).toLocaleString("en-IN")}</strong>
            </div>

            <div class="card-row">
                <span>Weight</span>
                <strong>${Number(data.deposit_weight).toLocaleString("en-IN")} Kg</strong>
            </div>

            <hr>

            <h4>🚚 Rice Dispatch</h4>

            <div class="card-row">
                <span>Entries</span>
                <strong>${data.dispatch_entries}</strong>
            </div>

            <div class="card-row">
                <span>Bags</span>
                <strong>${Number(data.dispatch_bags).toLocaleString("en-IN")}</strong>
            </div>

            <div class="card-row">
                <span>Weight</span>
                <strong>${Number(data.dispatch_weight).toLocaleString("en-IN")} Kg</strong>
            </div>

            <div class="card-row">
                <span>Amount</span>
                <strong>₹${Number(data.dispatch_amount).toLocaleString("en-IN")}</strong>
            </div>

        </div>
    `;

    break;

    case "stock_report":

    html = `
    <div class="ai-card">

        <div class="card-title">
            📦 Complete Stock Report
        </div>

        <hr>

        <h4>🌾 Paddy Purchase</h4>

        <div class="card-row">
            <span>Total Bags</span>
            <strong>${Number(data.paddy_bags).toLocaleString("en-IN")}</strong>
        </div>

        <div class="card-row">
            <span>Total Weight</span>
            <strong>${Number(data.paddy_weight).toLocaleString("en-IN")} Kg</strong>
        </div>

        <hr>

        <h4>🌾 Rice Production</h4>

        <div class="card-row">
            <span>Rice Bags</span>
            <strong>${Number(data.rice_bags).toLocaleString("en-IN")}</strong>
        </div>

        <div class="card-row">
            <span>Rice Weight</span>
            <strong>${Number(data.rice_weight).toLocaleString("en-IN")} Kg</strong>
        </div>

        <hr>

        <h4>🚚 Rice Dispatch</h4>

        <div class="card-row">
            <span>Dispatch Bags</span>
            <strong>${Number(data.dispatch_bags).toLocaleString("en-IN")}</strong>
        </div>

        <div class="card-row">
            <span>Dispatch Weight</span>
            <strong>${Number(data.dispatch_weight).toLocaleString("en-IN")} Kg</strong>
        </div>

        <hr>

        <h4>📦 Current Stock</h4>

        <div class="card-row">
            <span>Rice Bags</span>
            <strong>${Number(data.current_bags).toLocaleString("en-IN")}</strong>
        </div>

        <div class="card-row">
            <span>Rice Weight</span>
            <strong>${Number(data.current_weight).toLocaleString("en-IN")} Kg</strong>
        </div>

        <hr>

        <h4>🌾 By Products</h4>

        <div class="card-row">
            <span>Broken Rice</span>
            <strong>${Number(data.broken_rice).toLocaleString("en-IN")} Kg</strong>
        </div>

        <div class="card-row">
            <span>Husk</span>
            <strong>${Number(data.husk).toLocaleString("en-IN")} Kg</strong>
        </div>

        <div class="card-row">
            <span>Bran</span>
            <strong>${Number(data.bran).toLocaleString("en-IN")} Kg</strong>
        </div>

    </div>
    `;

    break;

    case "customer_summary":

    html = `
        <div class="ai-card">

            <div class="card-title">
                👥 Customer Summary
            </div>

            <div class="customer-name">
                Total Customers : ${data.total_customers}
            </div>

            <hr>
    `;

    data.customers.forEach(customer => {

        html += `
            <div class="history-card">

                <h4>👤 ${customer.customer}</h4>

                <div class="card-row">
                    <span>Purchase</span>
                    <strong>₹${Number(customer.purchase).toLocaleString("en-IN")}</strong>
                </div>

                <div class="card-row">
                    <span>Payment</span>
                    <strong>₹${Number(customer.payment).toLocaleString("en-IN")}</strong>
                </div>

                <div class="card-row">
                    <span>Pending</span>
                    <strong>₹${Number(customer.balance).toLocaleString("en-IN")}</strong>
                </div>

            </div>

            <br>
        `;
    });

    html += `</div>`;

    break;

    case "variety_summary":

    html = `
        <div class="ai-card">

            <div class="card-title">
                🌾 Variety Summary
            </div>

            <div class="customer-name">
                Total Varieties : ${data.total_varieties}
            </div>

            <hr>
    `;

    data.varieties.forEach(variety => {

        html += `
            <div class="history-card">

                <h4>🌾 ${variety.variety}</h4>

                <div class="card-row">
                    <span>Purchases</span>
                    <strong>${variety.purchase_count}</strong>
                </div>

                <div class="card-row">
                    <span>Bags</span>
                    <strong>${Number(variety.bags).toLocaleString("en-IN")}</strong>
                </div>

                <div class="card-row">
                    <span>Weight</span>
                    <strong>${Number(variety.weight).toLocaleString("en-IN")} Kg</strong>
                </div>

                <div class="card-row">
                    <span>Amount</span>
                    <strong>₹${Number(variety.amount).toLocaleString("en-IN")}</strong>
                </div>

            </div>

            <br>
        `;
    });

    html += `</div>`;

    break;

    case "place_summary":

    html = `
        <div class="ai-card">

            <div class="card-title">
                📍 Place Summary
            </div>

            <div class="customer-name">
                Total Places : ${data.total_places}
            </div>

            <hr>
    `;

    data.places.forEach(place => {

        html += `
            <div class="history-card">

                <h4>📍 ${place.place}</h4>

                <div class="card-row">
                    <span>Purchases</span>
                    <strong>${place.purchase_count}</strong>
                </div>

                <div class="card-row">
                    <span>Bags</span>
                    <strong>${Number(place.bags).toLocaleString("en-IN")}</strong>
                </div>

                <div class="card-row">
                    <span>Weight</span>
                    <strong>${Number(place.weight).toLocaleString("en-IN")} Kg</strong>
                </div>

                <div class="card-row">
                    <span>Amount</span>
                    <strong>₹${Number(place.amount).toLocaleString("en-IN")}</strong>
                </div>

            </div>

            <br>
        `;
    });

    html += `</div>`;

    break;

    case "lorry_summary":

    html = `
        <div class="ai-card">

            <div class="card-title">
                🚛 Lorry Summary
            </div>

            <div class="customer-name">
                Total Lorries : ${data.total_lorries}
            </div>

            <hr>
    `;

    data.lorries.forEach(lorry => {

        html += `
            <div class="history-card">

                <h4>🚛 ${lorry.lorry}</h4>

                <div class="card-row">
                    <span>Trips</span>
                    <strong>${lorry.trip_count}</strong>
                </div>

                <div class="card-row">
                    <span>Bags</span>
                    <strong>${Number(lorry.bags).toLocaleString("en-IN")}</strong>
                </div>

                <div class="card-row">
                    <span>Weight</span>
                    <strong>${Number(lorry.weight).toLocaleString("en-IN")} Kg</strong>
                </div>

                <div class="card-row">
                    <span>Amount</span>
                    <strong>₹${Number(lorry.amount).toLocaleString("en-IN")}</strong>
                </div>

            </div>

            <br>
        `;
    });

    html += `</div>`;

    break;


            default:

                html = `
                    <span style="color:red;">
                        ❌ Unknown response type :
                        ${data.type}
                    </span>
                `;

                break;

                        }

        // Show AI Response
        document.getElementById(thinkingId).innerHTML = html;

        chatBox.scrollTop = chatBox.scrollHeight;

        // Speak Response
        if (userLanguage.startsWith("ta")) {

            if (data.speech_ta) {
                speak(data.speech_ta, "ta");
            }

        } else {

            if (data.speech_en) {
                speak(data.speech_en, "en");
            }

        }

    }
    catch (err) {

        console.error("Chat Error:", err);

        document.getElementById(thinkingId).innerHTML = `
            <span style="color:red;">
                ❌ Unable to connect to server.
            </span>
        `;

    }

}


// ==========================================
// ENTER KEY
// ==========================================

document.getElementById("question").addEventListener("keypress", function(e){

    if(e.key === "Enter"){

        e.preventDefault();

        sendMessage();

    }

});


// ==========================================
// SEND BUTTON
// ==========================================

const sendBtn = document.getElementById("sendBtn");

if(sendBtn){

    sendBtn.addEventListener("click", function(){

        conversationMode = false;

        sendMessage();

    });

}


// ==========================================
// MIC BUTTON
// ==========================================

const micBtn = document.getElementById("micBtn");

if(micBtn){

    micBtn.addEventListener("click", function(){

        if(conversationMode){

            stopConversation();

            return;

        }

        conversationMode = true;

        startVoice();

    });

}


// ==========================================
// PAGE LOAD
// ==========================================

window.onload = function(){

    console.log("Rice Mill AI Assistant Ready");

    const question = document.getElementById("question");

    if(question){

        question.focus();

    }

};



