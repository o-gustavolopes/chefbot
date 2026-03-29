function enviar() {
    const msg = document.getElementById("msg").value;

    fetch('/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ mensagem: msg})
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("resposta").innerText = data.resposta;
    });
}