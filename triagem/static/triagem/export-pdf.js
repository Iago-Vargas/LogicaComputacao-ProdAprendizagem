(function () {
    const PAGE_WIDTH = 210;
    const PAGE_HEIGHT = 297;
    const MARGIN = 10;

    function getPdfConstructor() {
        if (window.jspdf && window.jspdf.jsPDF) {
            return window.jspdf.jsPDF;
        }

        if (window.jsPDF) {
            return window.jsPDF;
        }

        return null;
    }

    function addCanvasToPdf(pdf, canvas) {
        const imageData = canvas.toDataURL("image/png");
        const maxWidth = PAGE_WIDTH - MARGIN * 2;
        const maxHeight = PAGE_HEIGHT - MARGIN * 2;
        const canvasRatio = canvas.width / canvas.height;
        const pageRatio = maxWidth / maxHeight;
        // Aqui eu reduzo proporcionalmente a imagem capturada para caber em uma
        // unica pagina A4, sem cortar nomes nem criar uma segunda pagina vazia.
        const imageWidth = canvasRatio > pageRatio ? maxWidth : maxHeight * canvasRatio;
        const imageHeight = canvasRatio > pageRatio ? maxWidth / canvasRatio : maxHeight;
        const x = (PAGE_WIDTH - imageWidth) / 2;
        const y = (PAGE_HEIGHT - imageHeight) / 2;

        pdf.addImage(imageData, "PNG", x, y, imageWidth, imageHeight);
    }

    function exportSection(button) {
        const PdfConstructor = getPdfConstructor();

        if (!window.html2canvas || !PdfConstructor) {
            alert("Biblioteca de PDF não carregada. Verifique sua conexão e tente novamente.");
            return;
        }

        const targetId = button.dataset.target;
        const section = document.getElementById(targetId);

        if (!section) {
            alert("Área de exportação não encontrada.");
            return;
        }

        const originalText = button.textContent;
        const filename = button.dataset.filename || targetId + ".pdf";

        button.disabled = true;
        button.textContent = "Exportando...";
        document.body.classList.add("pdf-exporting");

        // O html2canvas funciona como um print da area do desafio. Depois o jsPDF
        // transforma esse print em arquivo PDF para baixar.
        window.html2canvas(section, {
            scale: 2,
            backgroundColor: "#ffffff",
            useCORS: true,
            scrollX: 0,
            scrollY: -window.scrollY,
            windowWidth: document.documentElement.offsetWidth,
        })
            .then(function (canvas) {
                if (!canvas.width || !canvas.height) {
                    throw new Error("Canvas vazio.");
                }

                const pdf = new PdfConstructor("p", "mm", "a4");
                addCanvasToPdf(pdf, canvas);
                pdf.save(filename);
            })
            .catch(function () {
                alert("Não foi possível gerar o PDF agora.");
            })
            .finally(function () {
                document.body.classList.remove("pdf-exporting");
                button.disabled = false;
                button.textContent = originalText;
            });
    }

    document.addEventListener("DOMContentLoaded", function () {
        document.querySelectorAll("[data-export-pdf]").forEach(function (button) {
            button.addEventListener("click", function () {
                exportSection(button);
            });
        });
    });
})();
