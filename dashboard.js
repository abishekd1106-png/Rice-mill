// Purchase Chart

new Chart(
    document.getElementById("purchaseChart"),
    {
        type:"bar",
        data:{
            labels:["Jan","Feb","Mar","Apr","May","Jun"],
            datasets:[{
                label:"Purchases",
                data:[20,35,28,45,40,60]
            }]
        }
    }
);

// Payment Chart

new Chart(
    document.getElementById("paymentChart"),
    {
        type:"line",
        data:{
            labels:["Jan","Feb","Mar","Apr","May","Jun"],
            datasets:[{
                label:"Payments",
                data:[10,20,30,25,50,70],
                fill:false
            }]
        }
    }
);

// Stock Chart

new Chart(
    document.getElementById("stockChart"),
    {
        type:"pie",
        data:{
            labels:["Ponni","IR64","BPT","Others"],
            datasets:[{
                data:[40,30,20,10]
            }]
        }
    }
);