function handle(formId, url) {
    document.getElementById(formId).addEventListener("submit", async e => {
        e.preventDefault();
        const formData = new FormData(e.target);

        const res = await fetch(url, { method: "POST", body: formData });
        const blob = await res.blob();

        const a = document.createElement("a");
        a.href = URL.createObjectURL(blob);
        a.download = "output";
        a.click();
    });
}

handle("extractForm", "http://127.0.0.1:5000/extract");
handle("mergeForm", "http://127.0.0.1:5000/merge");
handle("convertForm", "http://127.0.0.1:5000/convert");
